from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestCabinetRevision(KitchenCabinetCommon):
    """A change after signature is a revision that supersedes, never an edit.

    The original keeps its panels and the rates it was priced at, so what
    the customer signed and what the shop cut stay readable for ever.
    """

    def test_a_confirmed_cabinet_cannot_be_reconfigured(self):
        cab = self._confirmed_cabinet()
        with self.assertRaises(UserError):
            cab.action_configure()

    def test_revising_supersedes_the_original_and_keeps_it(self):
        cab = self._confirmed_cabinet(width=600)
        new = cab.action_revise()
        self.assertEqual(cab.state, 'superseded')
        self.assertEqual(cab.superseded_by_id, new)
        self.assertEqual(new.supersedes_id, cab)
        self.assertEqual(new.revision, 2)
        self.assertEqual(new.state, 'draft')

    def test_the_superseded_cabinet_keeps_its_parts_and_its_rates(self):
        cab = self._confirmed_cabinet(width=600)
        before = cab.part_ids.filtered(lambda p: p.role == 'bottom').length_mm
        new = cab.action_revise()
        new.width = 550
        new.action_configure()
        self.assertEqual(cab.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm, before)
        self.assertEqual(new.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm, 514)

    def test_a_superseded_cabinet_cannot_be_revised_twice(self):
        cab = self._confirmed_cabinet()
        cab.action_revise()
        with self.assertRaises(UserError):
            cab.action_revise()

    def test_a_draft_cabinet_cannot_be_revised(self):
        with self.assertRaises(UserError):
            self._cabinet(self.base_1door).action_revise()
