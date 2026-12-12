from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class KitchenCabinetCommon(TransactionCase):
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
                        # An 8 mm HDF back has no grain, so it may be turned
                        # to fit the sheet. Without this it is 'length' by
                        # default and a 2.1 m tall unit's back is refused.
                        'grain': 'none',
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

    def _cabinet(self, cab_type=None, run=None, width=None, height=None,
                 depth=None, options=None, sequence=10, carcass_board=True):
        cab_type = cab_type or self.base_1door
        # A dimension left out takes the type's own default, so a wall unit
        # is not built 560 mm deep because a base unit is.
        width = cab_type.default_width if width is None else width
        height = cab_type.default_height if height is None else height
        depth = cab_type.default_depth if depth is None else depth
        if run is None:
            run = self.env['kitchen.run'].create({
                'name': "Flat 3, kitchen",
                'standard_id': self.standard.id,
            })
        values = dict(cab_type._option_defaults(), **(options or {}))
        codes = {option.code: option for option in cab_type.option_ids}
        return self.env['kitchen.cabinet'].create({
            'run_id': run.id,
            'sequence': sequence,
            'type_id': cab_type.id,
            'width': width, 'height': height, 'depth': depth,
            'carcass_board_id': self.carcass.id if carcass_board else False,
            'front_board_id': self.front.id,
            'back_board_id': self.back.id,
            'edge_band_id': self.band.id,
            'option_value_ids': [
                (0, 0, {'option_id': codes[code].id, 'value': value})
                for code, value in values.items() if code in codes
            ],
        })

    def _confirmed_cabinet(self, **kwargs):
        """A cabinet whose run has been confirmed - what a revision starts from."""
        cabinet = self._cabinet(**kwargs)
        cabinet.action_configure()
        cabinet.run_id.action_confirm()
        return cabinet

    def _type(self, code, grain='none', length_expr='H', width_expr='D',
              board_role='carcass', **overrides):
        """A one-panel type, for pinning a single rule down.

        The real twelve are seeded in Task 8; a test that wants to see one
        rule fire builds the smallest type that fires it, so the assertion
        and the arithmetic behind it sit in the same screen.
        """
        values = {
            'name': f"Test type {code}",
            'code': f'test_{code}',
            'category': 'tall',
            'standard_id': self.standard.id,
            'labour_minutes_expr': '30',
            'default_width': 600.0, 'min_width': 300.0, 'max_width': 1400.0,
            'default_height': 720.0, 'min_height': 600.0,
            'max_height': 2200.0,
            'default_depth': 560.0, 'min_depth': 300.0, 'max_depth': 650.0,
            'part_template_ids': [
                (0, 0, {'name': "Panel", 'role': 'side', 'sequence': 10,
                        'board_role': board_role, 'qty_expr': '1',
                        'length_expr': length_expr, 'width_expr': width_expr,
                        'grain': grain}),
            ],
        }
        values.update(overrides)
        return self.env['kitchen.cabinet.type'].create(values)

    def _configured(self, cab_type=None, **kwargs):
        cabinet = self._cabinet(cab_type, **kwargs)
        cabinet.action_configure()
        return cabinet

    def _configured_run(self, cabinets=1):
        run = self._run(cabinets=cabinets)
        run.action_configure_all()
        return run
