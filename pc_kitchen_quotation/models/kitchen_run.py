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

    def action_push_to_order(self):
        """Write one order line per cabinet that still counts.

        Matched on the cabinet, so pressing it again after a change updates
        the line rather than adding a second one, and the line of a cabinet
        that has since been superseded is taken away.
        """
        Line = self.env['sale.order.line']
        for run in self:
            if not run.order_id:
                raise UserError(_(
                    "%(run)s is not on a quotation yet. Choose one in the "
                    "Quotation field first.", run=run.display_name))
            existing = Line.search([
                ('order_id', '=', run.order_id.id),
                ('kitchen_cabinet_id', 'in', run.cabinet_ids.ids),
            ])
            by_cabinet = {line.kitchen_cabinet_id: line for line in existing}
            stale = existing.filtered(
                lambda line: line.kitchen_cabinet_id.state == 'superseded')
            stale.unlink()
            for cabinet in run.cabinet_ids:
                if cabinet.state == 'superseded':
                    continue
                values = run._order_line_values(cabinet)
                line = by_cabinet.get(cabinet)
                if line and line not in stale:
                    line.write(values)
                else:
                    Line.create(dict(values, order_id=run.order_id.id,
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
