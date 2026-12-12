"""The expression layer, on its own.

A cabinet type's panel rows are arithmetic, not geometry, so the whole engine
rests on these two functions. They are module-level and take no recordset of
their own, which is what makes this file able to test them directly.
"""

from odoo.addons.pc_kitchen_cabinet.models.expression import (
    build_namespace, evaluate)
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestExpression(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.std = cls.env.ref('pc_kitchen_catalog.standard_house_18mm')

    def test_arithmetic_over_the_cabinet_dimensions(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'shelves': 1})
        self.assertEqual(evaluate('W - 2*T', ns, 'Bottom'), 564.0)
        self.assertEqual(evaluate('H', ns, 'Side'), 720.0)
        self.assertEqual(evaluate('opt.shelves', ns, 'Shelf'), 1.0)

    def test_the_standard_is_readable_by_name(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
        self.assertEqual(evaluate('H - std.toe_kick_height', ns, 'Side'), 620.0)

    def test_division_by_a_zero_option_is_a_sentence_not_a_traceback(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'doors': 0})
        with self.assertRaises(ValidationError) as caught:
            evaluate('W / opt.doors', ns, 'Door')
        self.assertIn('Door', str(caught.exception))

    def test_an_option_the_type_does_not_define_is_a_sentence_naming_it(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'shelves': 1})
        with self.assertRaises(ValidationError) as caught:
            evaluate('opt.drawers', ns, 'Drawer front')
        self.assertIn('drawers', str(caught.exception))

    def test_a_non_numeric_result_is_refused(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
        with self.assertRaises(ValidationError):
            evaluate('"600"', ns, 'Side')

    def test_the_namespace_hides_everything_else(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
        for forbidden in ('__import__("os")', 'self', 'env',
                          'open("/etc/passwd")'):
            with self.subTest(expression=forbidden):
                with self.assertRaises(ValidationError):
                    evaluate(forbidden, ns, 'Side')

    def test_conditional_and_rounding_expressions(self):
        ns = build_namespace(self.std, 900.0, 2100.0, 560.0, {'doors': 2})
        self.assertEqual(evaluate('2 if H <= 900 else 3', ns, 'Hinge'), 3.0)
        self.assertEqual(
            evaluate('round((W - 3*std.door_reveal) / opt.doors)', ns, 'Door'),
            446.0)

    def test_the_message_carries_the_expression_and_the_reason(self):
        ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'doors': 0})
        with self.assertRaises(ValidationError) as caught:
            evaluate('W / opt.doors', ns, 'Door')
        message = str(caught.exception)
        self.assertIn('W / opt.doors', message)
        self.assertIn('Door', message)
