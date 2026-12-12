from odoo import _, fields, models
from odoo.exceptions import UserError


class KitchenRun(models.Model):
    """The run learns about the sale order here, not in the cabinet module.

    `pc_kitchen_cabinet` has to install on a database with no sales app -
    the kitchens company bills some work through a construction contract
    BoQ instead - so every sales-aware field and method lives in this
    module.
    """

    _inherit = 'kitchen.run'

    order_id = fields.Many2one(
        'sale.order', string="Quotation", copy=False, index='btree_not_null',
        help="The quotation this kitchen is priced on.")

    def _push_blockers(self):
        """Why this run may not be written onto its quotation.

        A confirmed order is a posted document and is never re-valued: the
        BoQ side already refuses a certified item, and without this the
        sale side either repriced a confirmed order silently or died on
        Odoo's own refusal about deleting an order line, which says
        nothing about this kitchen.
        """
        self.ensure_one()
        if not self.order_id:
            return [_(
                "%(run)s is not on a quotation yet. Choose one in the "
                "Quotation field first.", run=self.display_name)]
        blockers = []
        if self.order_id.state not in ('draft', 'sent'):
            blockers.append(_(
                "%(order)s has been confirmed, so its lines are what the "
                "customer agreed to and cannot be rewritten. Raise the "
                "change on the order itself; revising a cabinet keeps the "
                "panels straight but does not reprice a signed order.",
                order=self.order_id.display_name))
        return blockers

    def _blocker_sentences(self):
        """The banner carries the push refusals too, but only once a
        quotation has been chosen: "not on a quotation yet" is the normal
        state of a run being designed, not a problem to warn about.
        """
        sentences = super()._blocker_sentences()
        if self.order_id:
            sentences = sentences + self._push_blockers()
        return sentences

    def action_push_to_order(self):
        """Write one order line per cabinet that still counts.

        Matched on the cabinet, so pressing it again after a change updates
        the line rather than adding a second one, and the line of a cabinet
        that has since been superseded is taken away.
        """
        Line = self.env['sale.order.line']
        for run in self:
            blockers = run._push_blockers()
            if blockers:
                raise UserError('\n'.join(blockers))
            # Scoped by the run, not by its surviving cabinets: a line
            # whose cabinet was deleted has a null `kitchen_cabinet_id`
            # and would otherwise stay on the order, priced, invisible to
            # every later push and indistinguishable from a line that was
            # never ours.
            existing = Line.search([
                ('order_id', '=', run.order_id.id),
                ('kitchen_run_id', '=', run.id),
            ])
            by_cabinet = {line.kitchen_cabinet_id: line
                          for line in existing if line.kitchen_cabinet_id}
            stale = existing.filtered(
                lambda line: not line.kitchen_cabinet_id
                or line.kitchen_cabinet_id.state == 'superseded'
                or line.kitchen_cabinet_id.run_id != run)
            stale.unlink()
            for cabinet in run.cabinet_ids:
                if cabinet.state == 'superseded':
                    continue
                values = run._order_line_values(cabinet)
                line = by_cabinet.get(cabinet)
                if line:
                    line.write(values)
                else:
                    Line.create(dict(values, order_id=run.order_id.id,
                                     kitchen_run_id=run.id,
                                     kitchen_cabinet_id=cabinet.id))
        return True

    def _order_line_values(self, cabinet):
        """What one cabinet looks like as a line on the quotation.

        The product is the cabinet type's (spec §9.5), so the catalogue a
        salesperson sees is the twelve types and not one product per size.
        """
        self.ensure_one()
        product = cabinet.type_id.product_tmpl_id.product_variant_id
        name = cabinet.display_name
        if cabinet.position_label:
            name = f"{cabinet.position_label} — {name}"
        return {
            'product_id': product.id,
            'name': name,
            'product_uom_qty': cabinet.quantity,
            'price_unit': cabinet.price_unit,
        }
