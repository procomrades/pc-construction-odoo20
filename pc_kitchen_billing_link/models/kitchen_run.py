from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_compare


class KitchenRun(models.Model):
    """A kitchen run priced as a construction contract BoQ item.

    The kitchens company sells some work on a quotation and some as part of
    a main contract, so the run - which is the thing the shop builds - has
    to be able to hang off either document. This module adds the BoQ half
    and the guard that stops it hanging off both.
    """

    _inherit = 'kitchen.run'

    boq_line_id = fields.Many2one(
        'construction.contract.boq', string="BoQ item", copy=False,
        index='btree_not_null',
        help="The contract item this kitchen is priced against.")
    contract_id = fields.Many2one(
        related='boq_line_id.contract_id', string="Contract", store=True)

    _one_run_per_boq_line = models.UniqueIndex(
        "(boq_line_id) WHERE boq_line_id IS NOT NULL",
        "A bill of quantities item prices one kitchen. Two runs on one "
        "item means the second push overwrites the first's rate and the "
        "contract under-bills by a whole kitchen. Give the second kitchen "
        "its own item.")

    @api.constrains('order_id', 'boq_line_id')
    def _check_one_commercial_document(self):
        """A run is quoted once, on one document.

        Attached to a quotation and to a BoQ item at the same time, the same
        kitchen is invoiced twice - once by the sale order and once by the
        payment certificate - and nothing downstream notices, because each
        document is correct on its own terms.
        """
        for run in self:
            if run.order_id and run.boq_line_id:
                raise ValidationError(_(
                    "%(run)s is priced on quotation %(order)s and on BoQ "
                    "item %(item)s. A kitchen is quoted once, on one "
                    "document: a run on both is invoiced twice, once by "
                    "the order and once by the payment certificate, and "
                    "each document is correct on its own terms so nothing "
                    "downstream notices. Clear one of them first.",
                    run=run.display_name,
                    order=run.order_id.display_name,
                    item=run.boq_line_id.name))

    def action_push_to_boq(self):
        """Write this run's price onto its BoQ item.

        One item for the whole kitchen, not one per cabinet: a BoQ is the
        contract's own breakdown, agreed with the consultant, and a kitchen
        is one line of it. The cabinet detail is on the run and on its spec
        sheet.
        """
        for run in self:
            if not run.boq_line_id:
                raise UserError(_(
                    "%(run)s is not on a BoQ item yet. Choose one in the "
                    "BoQ item field first.", run=run.display_name))
            line = run.boq_line_id
            # sudo: whether this item was certified is a fact about the
            # company, not about who is looking, and a guard that answers
            # "not certified" because the reader lacks access is worse than
            # no guard.
            certified = line.sudo().certified_qty
            if float_compare(certified, 0.0, precision_digits=3) > 0:
                raise UserError(_(
                    "%(item)s already has %(certified)s certified to the "
                    "customer, so its rate is fixed. Raise a variation for "
                    "the change instead of repricing the item the customer "
                    "has already been billed at.",
                    item=line.name, certified=certified))
            # Not `_confirm_blockers()`: that refuses an already-confirmed
            # run, and pricing a BoQ item for a kitchen the shop has
            # already committed to build is normal. What must not be priced
            # is a kitchen whose panels have not been worked out yet.
            drafts = run.cabinet_ids.filtered(
                lambda cabinet: cabinet.state == 'draft')
            if not run.cabinet_ids or drafts:
                raise UserError(_(
                    "%(run)s has %(count)s cabinet(s) that are still "
                    "drafts, so it has no price yet. Press Configure All "
                    "first.",
                    run=run.display_name,
                    count=len(drafts) or len(run.cabinet_ids)))
            line.write({
                'quantity': 1.0,
                'rate': run.price_total,
            })
        return True


class ConstructionContract(models.Model):
    _inherit = 'construction.contract'

    kitchen_run_ids = fields.One2many(
        'kitchen.run', 'contract_id', string="Kitchen runs")
    kitchen_run_count = fields.Integer(
        string="Kitchens", compute='_compute_kitchen_run_count')

    @api.depends('kitchen_run_ids')
    def _compute_kitchen_run_count(self):
        for contract in self:
            contract.kitchen_run_count = len(contract.kitchen_run_ids)

    def action_view_kitchen_runs(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Kitchen Runs',
            'res_model': 'kitchen.run',
            'view_mode': 'list,form',
            'domain': [('contract_id', '=', self.id)],
        }
