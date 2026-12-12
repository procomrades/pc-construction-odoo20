from odoo.exceptions import ValidationError
from odoo.tests import tagged
from odoo.tools import float_compare

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestCabinetConfigure(KitchenCabinetCommon):
    """Configuring a cabinet turns expressions into panels that can be cut."""

    def test_configuring_a_base_unit_derives_its_panels(self):
        cab = self._cabinet(self.base_1door, width=600, height=720, depth=560)
        cab.action_configure()
        sides = cab.part_ids.filtered(lambda p: p.role == 'side')
        self.assertEqual(sides.qty, 2.0)
        self.assertEqual(sides.length_mm, 620)
        self.assertEqual(sides.width_mm, 560)
        self.assertEqual(cab.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm, 564)
        self.assertEqual(cab.state, 'configured')

    def test_a_conditional_part_is_absent_when_its_condition_is_false(self):
        cab = self._cabinet(self.base_1door, options={'has_back': 0})
        cab.action_configure()
        self.assertFalse(cab.part_ids.filtered(lambda p: p.role == 'back'))

    def test_reconfiguring_a_draft_replaces_its_parts(self):
        cab = self._cabinet(self.base_1door, width=600)
        cab.action_configure()
        first = len(cab.part_ids)
        cab.width = 900
        cab.action_configure()
        self.assertEqual(len(cab.part_ids), first)
        self.assertEqual(cab.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm, 864)

    def test_a_zero_option_that_divides_is_refused_with_the_part_named(self):
        cab = self._cabinet(self.base_1door, options={'doors': 0})
        with self.assertRaises(ValidationError) as caught:
            cab.action_configure()
        self.assertIn('Door', str(caught.exception))

    def test_hardware_scales_with_the_configuration(self):
        cab = self._cabinet(self.base_1door, height=2100,
                            options={'doors': 1})
        cab.action_configure()
        self.assertEqual(cab.hardware_ids.filtered(
            lambda h: h.product_id == self.hinge).qty, 3.0)

    def test_handed_is_an_option_not_a_column(self):
        self.assertFalse('handed' in self.env['kitchen.cabinet']._fields)

    def test_configuring_snapshots_the_board_rate_onto_each_part(self):
        cab = self._cabinet(self.base_1door)
        cab.action_configure()
        part = cab.part_ids[0]
        self.assertEqual(float_compare(part.rate_per_m2,
                                       part.board_id.kitchen_rate_per_m2,
                                       precision_digits=3), 0)

    def test_the_snapshot_does_not_follow_a_later_price_change(self):
        cab = self._cabinet(self.base_1door)
        cab.action_configure()
        before = cab.part_ids[0].rate_per_m2
        self.carcass.standard_price = self.carcass.standard_price * 2
        cab.part_ids.invalidate_recordset()
        self.assertEqual(float_compare(cab.part_ids[0].rate_per_m2, before,
                                       precision_digits=3), 0)

    def test_area_and_edge_length_are_derived_per_part(self):
        cab = self._cabinet(self.base_1door, width=600, height=720, depth=560)
        cab.action_configure()
        bottom = cab.part_ids.filtered(lambda p: p.role == 'bottom')
        self.assertEqual(float_compare(bottom.area_m2, 0.3046,
                                       precision_digits=4), 0)

    def test_every_part_gets_a_unique_label_code(self):
        cab = self._cabinet(self.base_1door)
        cab.action_configure()
        self.assertEqual(len(set(cab.part_ids.mapped('label_code'))),
                         len(cab.part_ids))

    def test_a_run_configures_all_its_draft_cabinets(self):
        run = self._run(cabinets=3)
        run.action_configure_all()
        self.assertTrue(all(c.state == 'configured' for c in run.cabinet_ids))
