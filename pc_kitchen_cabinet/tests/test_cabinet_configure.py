from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools import float_compare


@tagged('post_install', '-at_install')
class TestCabinetConfigure(TransactionCase):
    """Configuring a cabinet turns expressions into panels that can be cut.

    The fixture is a one-door base unit written the way the shop writes one:
    carcass sides to the worktop, a bottom set back for the groove, a back
    panel that can be left off, a door per door, and shelves. Task 8 seeds
    the twelve real types; here the type is built in the test so the
    arithmetic the assertions check is visible in one place.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.standard = cls.env.ref('pc_kitchen_catalog.standard_house_18mm')
        cls.carcass = cls.env.ref('pc_kitchen_catalog.board_mfc_18_white')
        cls.front = cls.env.ref('pc_kitchen_catalog.board_mfc_18_oak')
        cls.back = cls.env.ref('pc_kitchen_catalog.board_hdf_8_white')
        cls.band = cls.env.ref('pc_kitchen_catalog.edge_abs_08_white')
        cls.hinge = cls.env.ref('pc_kitchen_catalog.hw_hinge')
        cls.handle = cls.env.ref('pc_kitchen_catalog.hw_handle')
        cls.carcass.standard_price = 12.500
        cls.front.standard_price = 18.000
        cls.base_1door = cls._base_1door_type()

    @classmethod
    def _base_1door_type(cls):
        cab_type = cls.env['kitchen.cabinet.type'].create({
            'name': "Base unit, one door",
            'code': 'test_base_1door',
            'category': 'base',
            'standard_id': cls.standard.id,
            'labour_minutes_expr': '40 + opt.doors * 10',
            'default_width': 600.0, 'min_width': 300.0, 'max_width': 1200.0,
            'default_height': 720.0, 'min_height': 600.0, 'max_height': 2100.0,
            'default_depth': 560.0, 'min_depth': 300.0, 'max_depth': 650.0,
            'option_ids': [
                (0, 0, {'name': "Doors", 'code': 'doors',
                        'default_value': 1, 'min_value': 0, 'max_value': 2}),
                (0, 0, {'name': "Shelves", 'code': 'shelves',
                        'default_value': 1, 'min_value': 0, 'max_value': 4}),
                (0, 0, {'name': "Has a back", 'code': 'has_back',
                        'value_type': 'boolean',
                        'default_value': 1, 'min_value': 0, 'max_value': 1}),
            ],
            'part_template_ids': [
                (0, 0, {'name': "Side", 'role': 'side', 'sequence': 10,
                        'board_role': 'carcass', 'qty_expr': '2',
                        'length_expr': 'H - std.toe_kick_height',
                        'width_expr': 'D',
                        'grain': 'length',
                        'edge_l1_id': cls.band.id}),
                (0, 0, {'name': "Bottom", 'role': 'bottom', 'sequence': 20,
                        'board_role': 'carcass', 'qty_expr': '1',
                        'length_expr': 'W - 2 * T',
                        'width_expr': 'D - std.back_groove_setback'
                                      ' - std.back_thickness',
                        'edge_l1_id': cls.band.id}),
                (0, 0, {'name': "Back", 'role': 'back', 'sequence': 30,
                        'board_role': 'back', 'qty_expr': '1',
                        'condition_expr': 'opt.has_back',
                        'length_expr': 'W - 2 * T'
                                       ' + 2 * std.back_groove_depth',
                        'width_expr': 'H - std.toe_kick_height - 2 * T'
                                      ' + 2 * std.back_groove_depth'}),
                (0, 0, {'name': "Door", 'role': 'door', 'sequence': 40,
                        'board_role': 'front',
                        'qty_expr': 'opt.doors',
                        'length_expr': 'H - std.toe_kick_height'
                                       ' - 2 * std.door_reveal',
                        'width_expr': '(W - (opt.doors + 1)'
                                      ' * std.door_reveal) / opt.doors',
                        'grain': 'length',
                        'edge_l1_id': cls.band.id,
                        'edge_l2_id': cls.band.id,
                        'edge_w1_id': cls.band.id,
                        'edge_w2_id': cls.band.id}),
                (0, 0, {'name': "Shelf", 'role': 'shelf', 'sequence': 50,
                        'board_role': 'carcass',
                        'qty_expr': 'opt.shelves',
                        'length_expr': 'W - 2 * T - 2 * std.shelf_clearance',
                        'width_expr': 'D - std.shelf_depth_setback',
                        'edge_l1_id': cls.band.id}),
            ],
            'hardware_template_ids': [
                (0, 0, {'product_id': cls.hinge.id, 'sequence': 10,
                        'qty_expr': '(2 if H <= 900 else 3) * opt.doors'}),
                (0, 0, {'product_id': cls.handle.id, 'sequence': 20,
                        'qty_expr': 'opt.doors'}),
            ],
        })
        return cab_type

    def _run(self, cabinets=1):
        run = self.env['kitchen.run'].create({
            'name': "Flat 3, kitchen",
            'standard_id': self.standard.id,
        })
        for index in range(cabinets):
            self._cabinet(self.base_1door, run=run, sequence=(index + 1) * 10)
        return run

    def _cabinet(self, cab_type, run=None, width=600, height=720, depth=560,
                 options=None, sequence=10):
        if run is None:
            run = self.env['kitchen.run'].create({
                'name': "Flat 3, kitchen",
                'standard_id': self.standard.id,
            })
        values = dict(self.base_1door._option_defaults(), **(options or {}))
        codes = {option.code: option for option in cab_type.option_ids}
        return self.env['kitchen.cabinet'].create({
            'run_id': run.id,
            'sequence': sequence,
            'type_id': cab_type.id,
            'width': width, 'height': height, 'depth': depth,
            'carcass_board_id': self.carcass.id,
            'front_board_id': self.front.id,
            'back_board_id': self.back.id,
            'edge_band_id': self.band.id,
            'option_value_ids': [
                (0, 0, {'option_id': codes[code].id, 'value': value})
                for code, value in values.items() if code in codes
            ],
        })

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
