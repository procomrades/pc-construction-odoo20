from odoo.exceptions import UserError
from odoo.tests import tagged

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestCabinetBlockers(KitchenCabinetCommon):
    """The screen and the refusal read one helper.

    A rule that lives only on the screen is one an import, a server action
    or another module writes straight past, so every refusal here is a
    sentence returned by a `_*_blockers()` method, raised by the action and
    rendered in a banner above the sheet.
    """

    def test_configuring_without_an_active_standard_is_refused(self):
        self.env.ref('pc_kitchen_catalog.standard_house_18mm').active = False
        cabinet = self._cabinet(self.base_1door)
        with self.assertRaises(UserError) as caught:
            # In English on purpose: this system runs in ar_001, and once the
            # catalogues are built the refusal comes out in Arabic. A test
            # that reads the displayed sentence has to say which language it
            # is reading, or it passes only until the translation lands.
            cabinet.with_context(lang='en_US').action_configure()
        self.assertIn('construction standard', str(caught.exception).lower())

    def test_a_width_outside_the_types_bounds_is_refused(self):
        cab = self._cabinet(self.base_1door, width=2000)
        blockers = cab.with_context(lang='en_US')._configure_blockers()
        self.assertTrue(any('width' in s.lower() for s in blockers))

    def test_a_missing_carcass_board_is_refused(self):
        self.assertTrue(self._cabinet(
            self.base_1door, carcass_board=False)._configure_blockers())

    def test_an_option_outside_its_own_bounds_is_refused(self):
        cab = self._cabinet(self.base_1door, options={'shelves': 99})
        self.assertTrue(
            any('shelves' in s.lower() for s in cab._configure_blockers()))

    def test_the_banner_says_what_the_button_would_say(self):
        cab = self._cabinet(self.base_1door, width=2000)
        for sentence in cab._configure_blockers():
            self.assertIn(sentence, cab.blocker_html or '')

    def test_confirming_a_run_creates_its_project(self):
        run = self._run(cabinets=2)
        run.action_configure_all()
        run.action_confirm()
        self.assertTrue(run.project_id)

    def test_a_confirmed_cabinet_keeps_its_parts_when_the_standard_changes(
            self):
        cab = self._cabinet(self.base_1door, width=600, height=720)
        cab.action_configure()
        cab.run_id.action_confirm()
        before = cab.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm
        self.env.ref(
            'pc_kitchen_catalog.standard_house_18mm').board_thickness = 16.0
        cab.invalidate_recordset()
        self.assertEqual(cab.part_ids.filtered(
            lambda p: p.role == 'bottom').length_mm, before)
