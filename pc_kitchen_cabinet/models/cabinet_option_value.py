from odoo import _, fields, models
from odoo.exceptions import UserError


class KitchenCabinetOptionValue(models.Model):
    """What one option is set to on one cabinet.

    Every option lives here, handedness included. A dedicated `handed`
    column would privilege one option over the rest, and the next one the
    shop invents would need a migration instead of a row.
    """

    _name = 'kitchen.cabinet.option.value'
    _description = "Cabinet option value"
    _order = 'cabinet_id, sequence, id'

    cabinet_id = fields.Many2one(
        'kitchen.cabinet', required=True, ondelete='cascade', index=True)
    option_id = fields.Many2one(
        'kitchen.cabinet.type.option', string="Option", required=True,
        ondelete='restrict')
    sequence = fields.Integer(related='option_id.sequence', store=True)
    code = fields.Char(related='option_id.code', store=True)
    value_type = fields.Selection(related='option_id.value_type')
    value = fields.Integer(default=0)

    _one_value_per_option = models.UniqueIndex(
        "(cabinet_id, option_id)",
        "An option can only be set once on a cabinet.")

    def write(self, vals):
        """An option on a committed cabinet is part of what was priced."""
        if 'value' in vals or 'option_id' in vals:
            for row in self:
                if row.cabinet_id.state in ('draft', 'configured'):
                    continue
                raise UserError(_(
                    "%(cabinet)s has been confirmed, so %(option)s cannot "
                    "be changed. Press Revise on the cabinet instead.",
                    cabinet=row.cabinet_id.display_name,
                    option=row.option_id.name))
        return super().write(vals)
