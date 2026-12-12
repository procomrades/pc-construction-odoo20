"""The house construction standard: one record, one company, one answer.

An expression on a cabinet type resolves `std` without qualification, so
there has to be exactly one active standard to resolve it to.
"""

from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged('post_install', '-at_install')
class TestConstructionStandard(TransactionCase):

    def test_seeded_standard_is_the_house_standard(self):
        std = self.env.ref('pc_kitchen_catalog.standard_house_18mm')
        self.assertEqual(std.board_thickness, 18.0)
        self.assertEqual(std.back_thickness, 8.0)
        self.assertEqual(std.system_hole_pitch, 32.0)
        self.assertEqual(std.system_hole_offset, 37.0)
        self.assertEqual(std.toe_kick_height, 100.0)
        self.assertEqual(std.door_reveal, 3.0)
        self.assertEqual(std.carcass_method, 'dowel')

    def test_only_one_active_standard_per_company(self):
        # Resolve the model outside assertRaises: inside it, a missing model
        # would satisfy the assertion and the test would pass for the wrong
        # reason - which is exactly what it did before the model existed.
        Standard = self.env['kitchen.construction.standard']
        with self.assertRaises(Exception), mute_logger('odoo.sql_db'):
            Standard.create({
                'name': 'Second', 'company_id': self.env.company.id,
            }).flush_recordset()

    def test_a_second_standard_may_exist_when_archived(self):
        second = self.env['kitchen.construction.standard'].create({
            'name': 'Old 16mm', 'active': False,
            'company_id': self.env.company.id,
        })
        second.flush_recordset()
        self.assertFalse(second.active)

    def test_active_standard_finds_the_seeded_one(self):
        Standard = self.env['kitchen.construction.standard']
        self.assertEqual(Standard._active_standard(),
                         self.env.ref('pc_kitchen_catalog.standard_house_18mm'))

    def test_active_standard_is_empty_when_none_is_active(self):
        self.env.ref('pc_kitchen_catalog.standard_house_18mm').active = False
        self.assertFalse(
            self.env['kitchen.construction.standard']._active_standard())
