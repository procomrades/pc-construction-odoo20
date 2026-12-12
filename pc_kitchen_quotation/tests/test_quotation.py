from odoo.exceptions import UserError
from odoo.tests import tagged
from odoo.tools import float_compare

from odoo.addons.pc_kitchen_cabinet.tests.common import KitchenCabinetCommon


@tagged('post_install', '-at_install')
class TestKitchenQuotation(KitchenCabinetCommon):
    """A configured run becomes lines on a quotation.

    The run is the document; the order is one of the two commercial papers
    that can point at it (spec §9.1). Everything sales-aware lives in this
    module, so `pc_kitchen_cabinet` still installs on a database with no
    sales app.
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

    def _configured_run(self, cabinets=1, order=None):
        run = super()._configured_run(cabinets=cabinets)
        run.partner_id = self.customer
        if order is not None:
            run.order_id = order
        return run

    def _plain_line(self, price):
        """A line on the same order that has nothing to do with a kitchen."""
        return self.env['sale.order.line'].create({
            'order_id': self.order.id,
            'product_id': self.hinge.id,
            'product_uom_qty': 1.0,
            'price_unit': price,
        })

    def test_pushing_a_run_writes_one_line_per_cabinet(self):
        run = self._configured_run(cabinets=3, order=self.order)
        run.action_push_to_order()
        self.assertEqual(len(self.order.order_line), 3)

    def test_the_line_carries_the_types_product_and_the_cabinets_price(self):
        run = self._configured_run(cabinets=1, order=self.order)
        run.action_push_to_order()
        line, cab = self.order.order_line, run.cabinet_ids
        self.assertEqual(
            line.product_id,
            cab.type_id.product_tmpl_id.product_variant_id)
        self.assertEqual(float_compare(line.price_unit, cab.price_unit,
                                       precision_digits=3), 0)
        self.assertEqual(line.product_uom_qty, cab.quantity)

    def test_pushing_twice_updates_rather_than_duplicates(self):
        run = self._configured_run(cabinets=2, order=self.order)
        run.action_push_to_order()
        run.cabinet_ids[0].quantity = 4
        run.action_push_to_order()
        self.assertEqual(len(self.order.order_line), 2)
        self.assertEqual(self.order.order_line.filtered(
            lambda line: line.kitchen_cabinet_id == run.cabinet_ids[0]
        ).product_uom_qty, 4.0)

    def test_a_superseded_cabinet_gets_no_line(self):
        run = self._configured_run(cabinets=2, order=self.order)
        run.action_push_to_order()
        run.action_confirm()
        run.cabinet_ids[0].action_revise()
        run.action_push_to_order()
        self.assertFalse(self.order.order_line.filtered(
            lambda line: line.kitchen_cabinet_id.state == 'superseded'))

    def test_confirming_the_order_confirms_its_runs(self):
        run = self._configured_run(cabinets=1, order=self.order)
        run.action_push_to_order()
        self.order.action_confirm()
        self.assertEqual(run.state, 'confirmed')

    def test_a_line_without_a_cabinet_is_untouched(self):
        line = self._plain_line(price=5.500)
        self.assertEqual(float_compare(line.price_unit, 5.500,
                                       precision_digits=3), 0)

    def test_pushing_to_a_confirmed_order_is_refused(self):
        """A posted document is never re-valued.

        Without this, the normal revision flow - order confirmed, kitchen
        in the shop, one cabinet revised - reached `unlink()` on a line of
        a confirmed order and came back with Odoo's own refusal about
        order lines, which says nothing about this kitchen.
        """
        run = self._configured_run(cabinets=2, order=self.order)
        run.action_push_to_order()
        self.order.action_confirm()
        with self.assertRaises(UserError):
            run.action_push_to_order()

    def test_the_run_says_why_before_the_button_is_pressed(self):
        run = self._configured_run(cabinets=1, order=self.order)
        run.action_push_to_order()
        self.order.action_confirm()
        self.assertTrue(run._push_blockers())
        for sentence in run._push_blockers():
            self.assertIn(sentence, run.blocker_html or '')

    def test_a_deleted_cabinets_line_is_taken_off_the_order(self):
        """A line whose cabinet is gone is a priced phantom.

        `ondelete='set null'` leaves it on the order, priced, and
        invisible to every later push because the search is scoped to the
        run's surviving cabinets.
        """
        run = self._configured_run(cabinets=2, order=self.order)
        run.action_push_to_order()
        self.assertEqual(len(self.order.order_line), 2)
        run.cabinet_ids[0].unlink()
        run.action_push_to_order()
        self.assertEqual(len(self.order.order_line), 1)

    def test_a_line_that_is_not_ours_survives_the_cleanup(self):
        plain = self._plain_line(price=5.500)
        run = self._configured_run(cabinets=1, order=self.order)
        run.action_push_to_order()
        run.cabinet_ids[0].unlink()
        run.action_push_to_order()
        self.assertIn(plain, self.order.order_line)
