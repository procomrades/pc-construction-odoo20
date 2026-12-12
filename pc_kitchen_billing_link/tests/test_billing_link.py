from odoo.exceptions import UserError, ValidationError
from odoo.tests import tagged
from odoo.tools import float_compare

from odoo.addons.pc_kitchen_cabinet.tests.common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestKitchenBillingLink(KitchenCabinetCommon):
    """The other commercial path: a kitchen priced as a BoQ item.

    The kitchens company bills some work through a construction contract
    rather than a sale order (spec §9.1), so a run can be attached to
    either. What it may never be attached to is both: that is how a
    kitchen gets invoiced twice.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.customer = cls.env['res.partner'].create({
            'name': "Noura Kareem",
        })
        cls.order = cls.env['sale.order'].create({
            'partner_id': cls.customer.id,
        })
        cls.contract_project = cls.env['project.project'].create({
            'name': "Villa fit-out",
        })
        cls.contract = cls.env['construction.contract'].create({
            'name': "Villa fit-out",
            'project_id': cls.contract_project.id,
            'partner_id': cls.customer.id,
            'contract_value': 100000.000,
        })
        cls.boq_line = cls.env['construction.contract.boq'].create({
            'contract_id': cls.contract.id,
            'code': 'K-01',
            'name': "Kitchen, supply and install",
            'quantity': 1.0,
            'rate': 0.0,
        })

    def _certify(self, boq_line):
        """Post a certificate measuring work against this BoQ item."""
        certificate = self.env['construction.payment.certificate'].create({
            'name': "PC-01",
            'contract_id': boq_line.contract_id.id,
            'line_ids': [(0, 0, {
                'boq_line_id': boq_line.id,
                'cumulative_qty': 1.0,
            })],
        })
        certificate.state = 'posted'
        return certificate

    def _configured_run(self, cabinets=1, boq_line=None):
        run = super()._configured_run(cabinets=cabinets)
        run.partner_id = self.customer
        if boq_line is not None:
            run.boq_line_id = boq_line
        return run

    def test_pushing_a_run_writes_the_boq_line_quantity_and_rate(self):
        run = self._configured_run(cabinets=3, boq_line=self.boq_line)
        run.action_push_to_boq()
        self.assertEqual(float_compare(self.boq_line.rate, run.price_total,
                                       precision_digits=3), 0)

    def test_a_run_may_not_be_on_an_order_and_a_boq_at_once(self):
        run = self._configured_run(cabinets=1, boq_line=self.boq_line)
        with self.assertRaises(ValidationError):
            run.order_id = self.order

    def test_a_boq_line_with_certified_work_refuses_the_push(self):
        self._certify(self.boq_line)
        run = self._configured_run(cabinets=1, boq_line=self.boq_line)
        with self.assertRaises(UserError):
            run.action_push_to_boq()

    def test_the_contract_shows_its_runs(self):
        run = self._configured_run(cabinets=1, boq_line=self.boq_line)
        self.assertIn(run, self.boq_line.contract_id.kitchen_run_ids)

    def test_two_runs_cannot_share_one_boq_item(self):
        """A BoQ item prices one kitchen.

        Both attached, the second push overwrites the first's rate and the
        contract under-bills by a whole kitchen, with the contract's own
        smart button cheerfully showing both runs.
        """
        self._configured_run(cabinets=1, boq_line=self.boq_line)
        second = self._configured_run(cabinets=1)
        with self.assertRaises(Exception):
            second.boq_line_id = self.boq_line
            second.flush_recordset()

    def test_a_second_run_may_use_a_second_item(self):
        self._configured_run(cabinets=1, boq_line=self.boq_line)
        other = self.env['construction.contract.boq'].create({
            'contract_id': self.contract.id,
            'code': 'K-02',
            'name': "Second kitchen",
            'quantity': 1.0,
            'rate': 0.0,
        })
        second = self._configured_run(cabinets=1, boq_line=other)
        self.assertEqual(second.boq_line_id, other)
