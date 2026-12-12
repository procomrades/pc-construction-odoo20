from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    kitchen_run_ids = fields.One2many(
        'kitchen.run', 'order_id', string="Kitchen runs")
    kitchen_run_count = fields.Integer(
        string="Kitchens", compute='_compute_kitchen_run_count')

    @api.depends('kitchen_run_ids')
    def _compute_kitchen_run_count(self):
        for order in self:
            order.kitchen_run_count = len(order.kitchen_run_ids)

    def action_confirm(self):
        """Confirming the quotation confirms the kitchens it sold.

        A run already past configured is left alone: its own
        `_confirm_blockers` would refuse it, and an order confirmed twice
        must not fail because of that.
        """
        result = super().action_confirm()
        for order in self:
            runs = order.kitchen_run_ids.filtered(
                lambda run: run.state in ('draft', 'configured')
                and run.cabinet_ids
                and not run._confirm_blockers())
            runs.action_confirm()
        return result

    def action_view_kitchen_runs(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Kitchen Runs',
            'res_model': 'kitchen.run',
            'view_mode': 'list,form',
            'domain': [('order_id', '=', self.id)],
            'context': {'default_order_id': self.id,
                        'default_partner_id': self.partner_id.id},
        }


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    kitchen_cabinet_id = fields.Many2one(
        'kitchen.cabinet', string="Cabinet", ondelete='set null',
        copy=False, index='btree_not_null',
        help="The configured cabinet this line was priced from.")
    kitchen_run_id = fields.Many2one(
        'kitchen.run', string="Kitchen", ondelete='set null',
        copy=False, index='btree_not_null',
        help="The kitchen this line belongs to. Kept beside the cabinet "
             "so a line whose cabinet was deleted is still recognisably "
             "ours and can be taken off the quotation.")
