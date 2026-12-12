"""A cabinet type is data, and its rows are validated when they are saved.

That is the whole point of the type: a foreman adds one without a developer,
and a typo in an expression is refused the moment it is typed rather than
failing in front of a customer three weeks later.
"""

from odoo import Command
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged('post_install', '-at_install')
class TestCabinetType(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.std = cls.env.ref('pc_kitchen_catalog.standard_house_18mm')
        cls.base_type = cls._type('base', options=['shelves', 'doors'])

    @classmethod
    def _type(cls, category, code=None, options=(), **values):
        data = {
            'name': f'Test {category}',
            'code': code or f'test_{category}_{len(options)}',
            'category': category,
            'standard_id': cls.std.id,
            'default_width': 600.0, 'min_width': 300.0, 'max_width': 1200.0,
            'default_height': 720.0, 'min_height': 600.0, 'max_height': 900.0,
            'default_depth': 560.0, 'min_depth': 300.0, 'max_depth': 650.0,
            'option_ids': [Command.create({
                'name': code_.title(), 'code': code_,
                'value_type': 'integer', 'default_value': 1,
                'min_value': 0, 'max_value': 6,
            }) for code_ in options],
        }
        data.update(values)
        return cls.env['kitchen.cabinet.type'].create(data)

    def _part(self, cab_type, name='Side', qty_expr='2',
              length_expr='H', width_expr='D', **values):
        data = {
            'type_id': cab_type.id, 'name': name, 'role': 'side',
            'board_role': 'carcass', 'qty_expr': qty_expr,
            'length_expr': length_expr, 'width_expr': width_expr,
            'grain': 'length',
        }
        data.update(values)
        return self.env['kitchen.cabinet.type.part'].create(data)

    def _hardware(self, cab_type, qty_expr='2'):
        return self.env['kitchen.cabinet.type.hardware'].create({
            'type_id': cab_type.id,
            'product_id': self.env.ref('pc_kitchen_catalog.hw_hinge').id,
            'qty_expr': qty_expr,
        })

    # --- validation -----------------------------------------------------

    def test_a_part_row_is_validated_against_min_default_and_max(self):
        # positive at the default height of 720, negative at the minimum of 600
        with self.assertRaises(ValidationError) as caught:
            self._part(self.base_type, name='Side', length_expr='H - 700')
        self.assertIn('Side', str(caught.exception))

    def test_an_expression_naming_an_undefined_option_is_refused(self):
        wall = self._type('wall', code='wall_shelves', options=['shelves'])
        with self.assertRaises(ValidationError) as caught:
            self._part(wall, qty_expr='opt.drawers')
        self.assertIn('drawers', str(caught.exception))

    def test_a_zero_quantity_expression_is_allowed(self):
        # a part that simply does not occur at this configuration is not an error
        part = self._part(self.base_type, name='Rail', qty_expr='0',
                          length_expr='W', width_expr='D')
        self.assertTrue(part.id)

    def test_a_zero_length_expression_is_refused(self):
        with self.assertRaises(ValidationError):
            self._part(self.base_type, length_expr='W - W')

    def test_a_negative_width_expression_is_refused(self):
        with self.assertRaises(ValidationError):
            self._part(self.base_type, width_expr='D - 1000')

    def test_a_hardware_row_is_validated_too(self):
        with self.assertRaises(ValidationError):
            self._hardware(self.base_type, qty_expr='opt.nonexistent')

    def test_a_valid_row_saves(self):
        part = self._part(self.base_type, length_expr='H - std.toe_kick_height')
        self.assertTrue(part.id)

    # --- the type's own product -----------------------------------------

    def test_a_type_gets_its_own_product_on_create(self):
        self.assertTrue(self.base_type.product_tmpl_id)
        self.assertEqual(self.base_type.product_tmpl_id.name,
                         self.base_type.name)
        self.assertTrue(self.base_type.product_tmpl_id.is_storable)

    def test_renaming_a_type_renames_its_product(self):
        cab_type = self._type('tall', code='tall_rename')
        cab_type.name = 'Base Unit, One Door'
        self.assertEqual(cab_type.product_tmpl_id.name, 'Base Unit, One Door')

    # --- identity -------------------------------------------------------

    def test_code_is_unique(self):
        with self.assertRaises(Exception), mute_logger('odoo.sql_db'):
            self._type('base', code=self.base_type.code).flush_recordset()

    def test_option_code_is_unique_within_a_type(self):
        Option = self.env['kitchen.cabinet.type.option']
        with self.assertRaises(Exception), mute_logger('odoo.sql_db'):
            Option.create({
                'type_id': self.base_type.id, 'name': 'Shelves again',
                'code': 'shelves', 'value_type': 'integer',
            }).flush_recordset()

    def test_test_dimension_sets_returns_min_default_max(self):
        self.assertEqual(self.base_type._test_dimension_sets(),
                         [(300.0, 600.0, 300.0),
                          (600.0, 720.0, 560.0),
                          (1200.0, 900.0, 650.0)])

    def test_option_defaults_maps_code_to_value(self):
        self.assertEqual(self.base_type._option_defaults(),
                         {'shelves': 1, 'doors': 1})
