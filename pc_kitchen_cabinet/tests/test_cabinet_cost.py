from odoo.tests import tagged
from odoo.tools import float_compare, float_is_zero

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestCabinetCost(KitchenCabinetCommon):
    """What a cabinet costs, built up from the rates frozen onto its panels.

    Every figure is Kuwaiti dinars at three decimals, so every assertion
    here compares with `float_compare(..., precision_digits=3)` rather than
    with `==`.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.standard.labour_rate = 6.000
        cls.standard.overhead_pct = 0.10

    def test_material_cost_uses_the_snapshotted_rate(self):
        cab = self._configured(width=600, height=720, depth=560)
        expected = sum(p.area_m2 * p.rate_per_m2 for p in cab.part_ids)
        self.assertEqual(float_compare(cab.material_cost, expected,
                                       precision_digits=3), 0)

    def test_cost_does_not_move_when_the_board_price_changes(self):
        cab = self._configured()
        before = cab.material_cost
        # Without this the test passes on a stub field that is always zero,
        # which is exactly how it passed before the build-up existed.
        self.assertFalse(float_is_zero(before, precision_digits=3))
        self.carcass.standard_price = self.carcass.standard_price * 3
        cab.invalidate_recordset()
        self.assertEqual(float_compare(cab.material_cost, before,
                                       precision_digits=3), 0)

    def test_labour_cost_comes_from_the_minute_expression_and_the_snapshot(
            self):
        cab = self._configured()
        self.assertEqual(float_compare(
            cab.labour_cost,
            cab.labour_minutes / 60.0 * cab.labour_rate_snapshot,
            precision_digits=3), 0)

    def test_price_carries_the_margin(self):
        self.base_1door.margin_pct = 0.25
        cab = self._configured()
        self.assertEqual(float_compare(cab.price_unit, cab.cost_total * 1.25,
                                       precision_digits=3), 0)

    def test_the_run_rolls_up_its_cabinets(self):
        run = self._configured_run(cabinets=3)
        self.assertEqual(float_compare(
            run.price_total, sum(run.cabinet_ids.mapped('price_subtotal')),
            precision_digits=3), 0)

    def test_a_panel_taller_than_its_sheet_is_refused(self):
        cab = self._cabinet(self._type('tall', max_height=2600.0),
                            height=2500)
        self.assertTrue(any('2500' in s for s in cab._configure_blockers()))

    def test_a_panel_that_only_fits_rotated_is_allowed_without_grain(self):
        cab = self._cabinet(
            self._type('nogr', grain='none', length_expr='D',
                       width_expr='W'),
            width=1300, depth=600)
        self.assertFalse(cab._configure_blockers())
        # The panel really is a rotation case: 1300 mm across a 1220 mm
        # sheet only yields if the panel may be turned, which the grained
        # oak board refuses.
        self.assertFalse(self.front._kitchen_fits(600, 1300, 'length'))
        cab.action_configure()
        self.assertEqual(cab.part_ids.width_mm, 1300)

    def test_the_same_panel_is_refused_when_its_grain_forbids_rotation(self):
        cab = self._cabinet(
            # Cut from the front board, which is grained oak: a plain white
            # carcass board has no grain to run the wrong way, so turning
            # the panel would spoil nothing and be allowed.
            self._type('grain', grain='length', length_expr='D',
                       width_expr='W', board_role='front'),
            width=1300, depth=600)
        self.assertTrue(cab._configure_blockers())

    def test_a_board_with_no_price_gives_a_zero_cost_not_a_crash(self):
        priced = self._configured()
        self.assertFalse(float_is_zero(priced.material_cost,
                                       precision_digits=3))
        self.carcass.standard_price = 0.0
        self.front.standard_price = 0.0
        cab = self._configured()
        self.assertTrue(float_is_zero(cab.material_cost, precision_digits=3))
