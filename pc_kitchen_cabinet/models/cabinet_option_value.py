from odoo import fields, models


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
