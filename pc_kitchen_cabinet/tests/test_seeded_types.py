from odoo.tests import tagged

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestSeededTypes(KitchenCabinetCommon):
    """The twelve house types, exercised at every extreme they allow.

    This data is the written-down house standard and the fixture everything
    else is measured against, so the first test does not sample: it
    configures every type at its minimum, its default and its maximum, and
    reads every panel that comes out.
    """

    def _seeded_types(self):
        """The twelve types this module ships, by their XML ids.

        Not `search([])`: the shared fixture and the other test classes
        create types of their own, and a plain search would count those too
        - and would break the first time a designer adds a thirteenth type
        on a live database.
        """
        data = self.env['ir.model.data'].search([
            ('module', '=', 'pc_kitchen_cabinet'),
            ('model', '=', 'kitchen.cabinet.type'),
        ])
        return self.env['kitchen.cabinet.type'].browse(data.mapped('res_id'))

    def _configured_type(self, code, **kwargs):
        cab_type = self.env.ref(f'pc_kitchen_cabinet.type_{code}')
        cabinet = self._cabinet(cab_type, **kwargs)
        cabinet.action_configure()
        return cabinet

    def test_every_seeded_type_configures_at_min_default_and_max(self):
        types = self._seeded_types()
        self.assertEqual(len(types), 12)
        for cab_type in types:
            for width, height, depth in cab_type._test_dimension_sets():
                with self.subTest(type=cab_type.code, w=width, h=height,
                                  d=depth):
                    cab = self._cabinet(cab_type, width=width, height=height,
                                        depth=depth)
                    self.assertFalse(cab._configure_blockers())
                    cab.action_configure()
                    self.assertTrue(cab.part_ids)
                    for part in cab.part_ids:
                        self.assertGreater(part.length_mm, 0)
                        self.assertGreater(part.width_mm, 0)

    def test_every_seeded_type_has_a_product(self):
        for cab_type in self._seeded_types():
            self.assertTrue(cab_type.product_tmpl_id)

    def test_a_shelf_is_banded_on_its_front_edge_only(self):
        cab = self._configured_type('base_1door')
        shelf = cab.part_ids.filtered(lambda p: p.role == 'shelf')
        self.assertTrue(shelf.edge_l1_id)
        self.assertFalse(shelf.edge_l2_id)

    def test_a_wall_unit_has_no_toe_kick_in_its_side_height(self):
        cab = self._configured_type('wall_1door', height=720)
        self.assertEqual(cab.part_ids.filtered(
            lambda p: p.role == 'side').length_mm, 720)

    def test_a_two_door_unit_splits_its_door_width(self):
        cab = self._configured_type('base_2door', width=900)
        doors = cab.part_ids.filtered(lambda p: p.role == 'door')
        self.assertEqual(doors.qty, 2.0)
        self.assertEqual(doors.width_mm, 446)

    def test_a_drawer_bank_divides_its_height_not_its_width(self):
        cab = self._configured_type('base_drawer_3', width=600, height=720)
        fronts = cab.part_ids.filtered(
            lambda p: p.role == 'drawer_front')
        self.assertEqual(fronts.qty, 3.0)
        self.assertEqual(fronts.width_mm, 594)
