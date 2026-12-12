from odoo.tests import tagged

from .common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestSpecSheet(KitchenCabinetCommon):
    """The customer's document: what they are buying, not how it is cut.

    Rendered as HTML here rather than PDF: wkhtmltopdf is a separate
    process and this project's runbook records it hanging on IPv6, so the
    suite must not depend on it to prove the template is sound.
    """

    def test_the_spec_sheet_renders_for_a_run(self):
        run = self._configured_run(cabinets=3)
        html = self.env['ir.actions.report']._render_qweb_html(
            'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
        self.assertIn(b'600', html)

    def test_the_spec_sheet_does_not_leak_the_panel_list(self):
        run = self._configured_run(cabinets=1)
        html = self.env['ir.actions.report']._render_qweb_html(
            'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
        self.assertNotIn(b'564', html)

    def test_an_empty_run_renders_without_raising(self):
        run = self._run(cabinets=0)
        self.env['ir.actions.report']._render_qweb_html(
            'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)

    def test_a_superseded_cabinet_is_not_on_the_sheet(self):
        run = self._configured_run(cabinets=2)
        run.action_confirm()
        run.cabinet_ids[0].action_revise()
        html = self.env['ir.actions.report']._render_qweb_html(
            'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
        self.assertNotIn(b'Rev 1', html)
