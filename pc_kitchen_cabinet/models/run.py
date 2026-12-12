from markupsafe import Markup, escape

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class KitchenRun(models.Model):
    """One kitchen, as the shop builds it: a list of cabinets for an address.

    A run is a record rather than a line on a quotation because the shop
    needs it before anything is sold and after everything is invoiced: the
    designer configures it, production cuts from it, and the commercial
    document — a sale order or a contract BoQ item — points at it.
    """

    _name = 'kitchen.run'
    _description = "Kitchen run"
    _order = 'id desc'
    _inherit = ['mail.thread']

    name = fields.Char(
        required=True, tracking=True,
        help="What the shop calls this kitchen, e.g. the flat or the room.")
    reference = fields.Char(
        copy=False, readonly=True, index=True,
        default=lambda self: _("New"),
        help="The code every cut panel's label carries.")
    partner_id = fields.Many2one('res.partner', string="Customer",
                                 tracking=True)
    standard_id = fields.Many2one(
        'kitchen.construction.standard', string="Construction standard",
        required=True, tracking=True,
        default=lambda self: self.env[
            'kitchen.construction.standard']._active_standard(),
        help="The house rules every cabinet in this run is built to.")
    project_id = fields.Many2one(
        'project.project', string="Project", copy=False,
        help="Where this kitchen's hours and costs are collected.")
    cabinet_ids = fields.One2many('kitchen.cabinet', 'run_id',
                                  string="Cabinets")
    margin_pct = fields.Float(
        string="Margin %", digits=(5, 2),
        help="Applied over cost when the run is priced. A cabinet type may "
             "carry its own margin, which wins over this one.")
    state = fields.Selection(
        [('draft', "Draft"), ('configured', "Configured"),
         ('confirmed', "Confirmed"), ('produced', "Produced")],
        default='draft', required=True, tracking=True, copy=False)
    company_id = fields.Many2one(
        'res.company', required=True, default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')

    blocker_html = fields.Html(
        string="Why this run cannot be confirmed yet",
        compute='_compute_blocker_html', sanitize=False)

    # Task 7 computes these from the parts' snapshots. They are plain stored
    # columns here so the run's screens can show them from the first version
    # without a compute that would have to be rewritten.
    material_cost = fields.Monetary(string="Material cost", readonly=True)
    labour_cost = fields.Monetary(string="Labour cost", readonly=True)
    price_total = fields.Monetary(string="Total price", readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('reference') or vals['reference'] == _("New"):
                vals['reference'] = self.env['ir.sequence'].next_by_code(
                    'kitchen.run') or _("New")
        return super().create(vals_list)

    @api.depends('name', 'reference')
    def _compute_display_name(self):
        for run in self:
            run.display_name = (
                f"{run.reference} {run.name}" if run.reference else run.name)

    def _compute_blocker_html(self):
        """The banner above the run's sheet. Non-stored, own method."""
        for run in self:
            blockers = run._confirm_blockers()
            if blockers:
                items = ''.join(f'<li>{escape(sentence)}</li>'
                                for sentence in blockers)
                run.blocker_html = Markup(f'<ul>{items}</ul>')
            else:
                run.blocker_html = False

    def _confirm_blockers(self):
        """Plain sentences saying why this run is not ready to be confirmed."""
        self.ensure_one()
        if self.state not in ('draft', 'configured'):
            return [_(
                "%(run)s has already been confirmed. Revise the cabinet that "
                "has to change; that keeps what was signed.", run=self.name)]
        blockers = []
        if not self.cabinet_ids:
            blockers.append(_(
                "There are no cabinets in this run yet. Add them on the "
                "Cabinets tab first."))
        unconfigured = self.cabinet_ids.filtered(
            lambda cabinet: cabinet.state == 'draft')
        if unconfigured:
            blockers.append(_(
                "%(count)s cabinet(s) are still drafts: %(names)s. Press "
                "Configure All so every panel is sized before the price is "
                "committed.",
                count=len(unconfigured),
                names=", ".join(unconfigured.mapped('display_name'))))
        return blockers

    def action_confirm(self):
        """Commit the run: its cabinets freeze, and it gets its project.

        Spec 9.8 - every kitchen gets a project, because the hours and the
        bought-in material have to land somewhere a manager can read them
        against one kitchen rather than against the whole shop.
        """
        for run in self:
            blockers = run._confirm_blockers()
            if blockers:
                raise UserError('\n'.join(blockers))
            if not run.project_id:
                run.project_id = self.env['project.project'].create({
                    'name': run.display_name,
                    'partner_id': run.partner_id.id,
                    'company_id': run.company_id.id,
                })
            run.cabinet_ids.filtered(
                lambda cabinet: cabinet.state == 'configured'
            ).state = 'confirmed'
            run.state = 'confirmed'
        return True

    def action_configure_all(self):
        """Configure every cabinet in the run that is still a draft.

        The designer works the run's list all day and presses this once, so
        a cabinet already configured is left as it is rather than rebuilt:
        rebuilding would re-snapshot its rates at today's prices.
        """
        for run in self:
            drafts = run.cabinet_ids.filtered(lambda c: c.state == 'draft')
            drafts.action_configure()
            if run.cabinet_ids and all(
                    cabinet.state != 'draft' for cabinet in run.cabinet_ids):
                run.state = 'configured'
        return True
