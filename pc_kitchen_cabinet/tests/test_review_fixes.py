from odoo.exceptions import UserError, ValidationError
from odoo.tests import tagged
from odoo.tools import float_compare, float_is_zero

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestConfirmedCabinetIsFrozen(KitchenCabinetCommon):
    """A confirmed cabinet is never edited - on the model, not on the screen.

    A `readonly` column is a courtesy an import, a server action or the
    run's own editable list writes straight past, and a cabinet whose width
    was changed after confirmation prints one size while its panels were
    cut to another.
    """

    def test_a_confirmed_cabinets_quantity_cannot_be_changed(self):
        cab = self._confirmed_cabinet()
        with self.assertRaises(UserError):
            cab.quantity = 3.0

    def test_a_confirmed_cabinets_width_cannot_be_changed(self):
        cab = self._confirmed_cabinet(width=600)
        with self.assertRaises(UserError):
            cab.width = 550.0

    def test_a_confirmed_cabinets_options_cannot_be_changed(self):
        cab = self._confirmed_cabinet()
        with self.assertRaises(UserError):
            cab.option_value_ids[0].value = 2

    def test_a_draft_cabinet_is_still_editable(self):
        cab = self._cabinet(self.base_1door)
        cab.width = 900.0
        self.assertEqual(cab.width, 900.0)

    def test_the_position_label_may_still_be_corrected(self):
        """A fitter's reference is not a commercial term."""
        cab = self._confirmed_cabinet()
        cab.position_label = 'B2'
        self.assertEqual(cab.position_label, 'B2')


@tagged('post_install', '-at_install')
class TestEdgeBandingIsPriced(KitchenCabinetCommon):
    """Banding is a real cost and must not quote at zero.

    The rate was being read off the cabinet's own `edge_band_id`, which the
    designer's screen never sets, while the banding recorded on each panel
    came from the type's row - so every kitchen was quoted with no banding
    cost at all and nothing on screen said so.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.band.standard_price = 0.350
        cls.band_oak = cls.env.ref('pc_kitchen_catalog.edge_abs_08_oak')
        cls.band_oak.standard_price = 0.600

    def test_banding_is_priced_even_when_no_band_is_chosen(self):
        cab = self._cabinet(self.base_1door)
        cab.edge_band_id = False
        cab.action_configure()
        self.assertFalse(float_is_zero(cab.edge_cost, precision_digits=3))

    def test_the_panel_records_the_band_the_cabinet_chose(self):
        cab = self._cabinet(self.base_1door)
        cab.edge_band_id = self.band_oak
        cab.action_configure()
        banded = cab.part_ids.filtered(lambda p: p.edge_l1_id)
        self.assertTrue(banded)
        for part in banded:
            self.assertEqual(part.edge_l1_id, self.band_oak)

    def test_the_banding_cost_follows_the_band_that_was_chosen(self):
        white = self._configured(self.base_1door)
        oak = self._cabinet(self.base_1door)
        oak.edge_band_id = self.band_oak
        oak.action_configure()
        self.assertEqual(float_compare(oak.edge_cost, white.edge_cost,
                                       precision_digits=3), 1)

    def test_the_banding_cost_does_not_follow_a_later_price_change(self):
        cab = self._configured(self.base_1door)
        before = cab.edge_cost
        self.assertFalse(float_is_zero(before, precision_digits=3))
        self.band.standard_price = 2.000
        cab.invalidate_recordset()
        cab.part_ids.invalidate_recordset()
        self.assertEqual(float_compare(cab.edge_cost, before,
                                       precision_digits=3), 0)


@tagged('post_install', '-at_install')
class TestMarginIsFrozenOnceCommitted(KitchenCabinetCommon):
    """A catalogue margin edit must not reprice a signed kitchen."""

    def test_a_margin_edit_does_not_reprice_a_confirmed_cabinet(self):
        cab = self._confirmed_cabinet()
        before = cab.price_unit
        self.base_1door.margin_pct = self.base_1door.margin_pct + 0.10
        cab.invalidate_recordset()
        self.assertEqual(float_compare(cab.price_unit, before,
                                       precision_digits=3), 0)

    def test_a_margin_edit_does_not_reprice_a_superseded_cabinet(self):
        cab = self._confirmed_cabinet()
        before = cab.price_unit
        cab.action_revise()
        self.base_1door.margin_pct = self.base_1door.margin_pct + 0.10
        cab.invalidate_recordset()
        self.assertEqual(float_compare(cab.price_unit, before,
                                       precision_digits=3), 0)

    def test_a_draft_cabinet_still_follows_the_margin(self):
        """Repricing a quotation before it goes out is deliberate work."""
        cab = self._configured(self.base_1door)
        before = cab.price_unit
        cab.run_id.margin_pct = 0.50
        self.assertEqual(float_compare(cab.price_unit, before,
                                       precision_digits=3), 1)

    def test_a_half_percent_margin_survives_being_stored(self):
        run = self._run(cabinets=1)
        run.margin_pct = 0.125
        run.flush_recordset()
        run.invalidate_recordset()
        self.assertEqual(float_compare(run.margin_pct, 0.125,
                                       precision_digits=4), 0)

    def test_a_zero_margin_on_the_run_falls_back_to_the_type(self):
        """Documented, not accidental: 0 on the run means 'use the type's'."""
        cab = self._configured(self.base_1door)
        cab.run_id.margin_pct = 0.0
        self.assertEqual(float_compare(
            cab.price_unit,
            cab.cost_total * (1.0 + self.base_1door.margin_pct),
            precision_digits=3), 0)


@tagged('post_install', '-at_install')
class TestTheFitRuleReadsBothGrains(KitchenCabinetCommon):
    """Rotation is forbidden only when there is a grain to run the wrong way.

    A panel declared along-the-length but cut from a plain white board has
    no grain to spoil, and a panel whose grain runs across its width is
    checked in the other orientation. Neither case bites the seeded twelve,
    because all of them cap at 1200 mm; both bite the first type the shop
    adds, which is what the engine is for.
    """

    def test_a_panel_on_a_board_with_no_grain_may_be_turned(self):
        self.assertFalse(self.carcass.kitchen_has_grain)
        self.assertTrue(self.carcass._kitchen_fits(600, 1300, 'length'))

    def test_a_panel_on_a_grained_board_may_not_be_turned(self):
        self.assertTrue(self.front.kitchen_has_grain)
        self.assertFalse(self.front._kitchen_fits(600, 1300, 'length'))

    def test_a_width_grained_panel_is_checked_in_its_own_orientation(self):
        """Grain across the width means the width lies along the sheet."""
        self.assertTrue(self.front._kitchen_fits(600, 1300, 'width'))
        self.assertFalse(self.front._kitchen_fits(1300, 600, 'width'))

    def test_a_grainless_panel_still_has_to_fit_one_way_or_the_other(self):
        self.assertFalse(self.carcass._kitchen_fits(2500, 600, 'none'))

    def test_a_wide_plain_panel_configures_without_a_blocker(self):
        cab = self._cabinet(
            self._type('plain', grain='length', length_expr='D',
                       width_expr='W'),
            width=1300, depth=600)
        self.assertFalse(cab._configure_blockers())


@tagged('post_install', '-at_install')
class TestABoardHasToBeABoard(KitchenCabinetCommon):
    """A hinge chosen as the carcass quotes the kitchen with no board cost."""

    def test_a_product_that_is_not_a_board_is_refused(self):
        cab = self._cabinet(self.base_1door)
        cab.carcass_board_id = self.hinge
        blockers = cab.with_context(lang='en_US')._configure_blockers()
        self.assertTrue(any('board' in s.lower() for s in blockers))

    def test_a_product_that_is_not_an_edge_band_is_refused(self):
        cab = self._cabinet(self.base_1door)
        cab.edge_band_id = self.hinge
        self.assertTrue(cab._configure_blockers())

    def test_configuring_is_refused_outright_not_quietly_zero_costed(self):
        cab = self._cabinet(self.base_1door)
        cab.carcass_board_id = self.hinge
        with self.assertRaises(UserError):
            cab.action_configure()


@tagged('post_install', '-at_install')
class TestAnOptionARowNamesCannotVanish(KitchenCabinetCommon):
    """Deleting an option a row names breaks the type for every later run."""

    def test_deleting_an_option_a_row_names_is_refused(self):
        option = self.base_1door.option_ids.filtered(
            lambda o: o.code == 'shelves')
        self.assertTrue(option)
        with self.assertRaises(ValidationError):
            option.unlink()

    def test_deleting_an_option_no_row_names_is_allowed(self):
        option = self.env['kitchen.cabinet.type.option'].create({
            'type_id': self.base_1door.id,
            'name': "Spare",
            'code': 'spare',
            'default_value': 0,
            'min_value': 0,
            'max_value': 1,
        })
        option.unlink()
        self.assertFalse(option.exists())


@tagged('post_install', '-at_install')
class TestCompanyIsolation(KitchenCabinetCommon):
    """A kitchen belongs to one company on this three-company group.

    Every other module in this suite ships a group-less company row beside
    its group ACLs; these models carry a `company_id` and had none, so a
    user in the contracting company read and wrote the kitchens company's
    standards, types, runs and prices.
    """

    def test_a_run_of_another_company_is_not_visible(self):
        other = self.env['res.company'].create({'name': "Other Co"})
        run = self._run(cabinets=0)
        self.assertEqual(run.company_id, self.env.company)
        reader = self.env['res.users'].create({
            'name': "Reader",
            'login': 'kitchen_reader_isolation',
            'company_id': other.id,
            'company_ids': [(6, 0, [other.id])],
            'group_ids': [(6, 0, [
                self.env.ref('base.group_user').id,
                self.env.ref(
                    'pc_kitchen_catalog.group_kitchen_manager').id,
            ])],
        })
        visible = self.env['kitchen.run'].with_user(reader).search(
            [('id', '=', run.id)])
        self.assertFalse(visible)

    def test_a_cabinet_type_of_another_company_is_not_visible(self):
        other = self.env['res.company'].create({'name': "Other Co 2"})
        reader = self.env['res.users'].create({
            'name': "Reader 2",
            'login': 'kitchen_reader_isolation_2',
            'company_id': other.id,
            'company_ids': [(6, 0, [other.id])],
            'group_ids': [(6, 0, [
                self.env.ref('base.group_user').id,
                self.env.ref(
                    'pc_kitchen_catalog.group_kitchen_manager').id,
            ])],
        })
        visible = self.env['kitchen.cabinet.type'].with_user(reader).search(
            [('id', '=', self.base_1door.id)])
        self.assertFalse(visible)
