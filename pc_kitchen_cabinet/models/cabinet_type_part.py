from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from .expression import build_namespace, evaluate


class KitchenCabinetTypePart(models.Model):
    """One panel of a cabinet type, as expressions rather than as numbers.

    Edge banding is specified per **edge**, not per panel: a shelf is banded
    on its front edge only, and a shelf banded on the wrong edge is a visible
    defect that reaches the customer.
    """
    _name = 'kitchen.cabinet.type.part'
    _description = "Kitchen Cabinet Type Panel"
    _order = 'type_id, sequence, id'

    type_id = fields.Many2one(
        'kitchen.cabinet.type', required=True, ondelete='cascade')
    sequence = fields.Integer(default=10)
    name = fields.Char(required=True)
    role = fields.Selection(
        [('side', "Side"), ('top', "Top"), ('bottom', "Bottom"),
         ('shelf', "Shelf"), ('back', "Back"), ('door', "Door"),
         ('drawer_front', "Drawer front"), ('drawer_box', "Drawer box"),
         ('rail', "Rail"), ('toe_kick', "Toe kick"), ('filler', "Filler")],
        required=True, default='side')
    board_role = fields.Selection(
        [('carcass', "Carcass board"), ('front', "Front board"),
         ('back', "Back board"), ('custom', "A particular board")],
        required=True, default='carcass',
        help="Which of the cabinet's chosen boards this panel is cut from, "
             "so one type serves every material combination.")
    board_id = fields.Many2one(
        'product.product', string="Board",
        help="Only when the role above is a particular board.")

    qty_expr = fields.Char(
        string="Quantity", required=True, default='1',
        help="How many of this panel. May use W, H, D, T, std and opt. "
             "Zero is allowed: a panel that does not occur at this "
             "configuration is not an error.")
    length_expr = fields.Char(
        string="Length", required=True,
        help="Finished length in millimetres, as an expression.")
    width_expr = fields.Char(
        string="Width", required=True,
        help="Finished width in millimetres, as an expression.")
    condition_expr = fields.Char(
        string="Only When",
        help="Leave empty for a panel that is always there. Otherwise an "
             "expression: opt.shelves > 0, opt.has_back.")

    grain = fields.Selection(
        [('length', "Along the length"), ('width', "Across the width"),
         ('none', "No grain")],
        required=True, default='length',
        help="A grained panel cannot be turned to make it fit a sheet.")
    edge_l1_id = fields.Many2one('product.product', string="Front edge")
    edge_l2_id = fields.Many2one('product.product', string="Back edge")
    edge_w1_id = fields.Many2one('product.product', string="Left edge")
    edge_w2_id = fields.Many2one('product.product', string="Right edge")
    drilling_pattern = fields.Char(
        help="Named pattern the router's own software applies. Coordinates "
             "are not held here.")

    @api.constrains('qty_expr', 'length_expr', 'width_expr', 'condition_expr',
                    'board_role', 'board_id')
    def _check_expressions(self):
        self._validate_expressions()

    def _validate_expressions(self):
        """Evaluate every row against the type's minimum, default and maximum.

        A typo becomes a validation error the moment it is typed. Checking
        only the default would let through the common mistake - a row that is
        positive at 720 mm and negative at 600 - and it would surface in
        front of the first customer who orders the smallest size the type
        allows.
        """
        for part in self:
            cab_type = part.type_id
            if part.board_role == 'custom' and not part.board_id:
                raise ValidationError(_(
                    "%(part)s: choose the board it is cut from, or set its "
                    "board role to one of the cabinet's own choices.",
                    part=part.name))
            options = cab_type._option_defaults()
            for width, height, depth in cab_type._test_dimension_sets():
                namespace = build_namespace(
                    cab_type.standard_id, width, height, depth, options)
                label = _("%(part)s at %(w)s x %(h)s x %(d)s",
                          part=part.name, w=width, h=height, d=depth)
                if part.condition_expr:
                    evaluate(part.condition_expr, namespace, label)
                quantity = evaluate(part.qty_expr, namespace, label)
                if quantity < 0:
                    raise ValidationError(_(
                        "%(label)s: the quantity works out to %(qty)s. A "
                        "negative count is not something that can be cut.",
                        label=label, qty=quantity))
                for dimension, expression in (
                        (_("length"), part.length_expr),
                        (_("width"), part.width_expr)):
                    size = evaluate(expression, namespace, label)
                    if size <= 0:
                        raise ValidationError(_(
                            "%(label)s: the %(dimension)s works out to "
                            "%(size)s. A panel has to have a size at every "
                            "dimension this type allows.",
                            label=label, dimension=dimension, size=size))


class KitchenCabinetTypeHardware(models.Model):
    """A hardware item of a cabinet type: hinges, runners, handles, legs, pins."""
    _name = 'kitchen.cabinet.type.hardware'
    _description = "Kitchen Cabinet Type Hardware"
    _order = 'type_id, sequence, id'

    type_id = fields.Many2one(
        'kitchen.cabinet.type', required=True, ondelete='cascade')
    sequence = fields.Integer(default=10)
    product_id = fields.Many2one(
        'product.product', string="Hardware", required=True)
    qty_expr = fields.Char(
        string="Quantity", required=True, default='1',
        help="How many per cabinet, as an expression: "
             "(2 if H <= 900 else 3) * opt.doors.")
    condition_expr = fields.Char(string="Only When")

    @api.constrains('qty_expr', 'condition_expr')
    def _check_expressions(self):
        self._validate_expressions()

    def _validate_expressions(self):
        for row in self:
            cab_type = row.type_id
            options = cab_type._option_defaults()
            for width, height, depth in cab_type._test_dimension_sets():
                namespace = build_namespace(
                    cab_type.standard_id, width, height, depth, options)
                label = _("%(item)s at %(w)s x %(h)s x %(d)s",
                          item=row.product_id.display_name,
                          w=width, h=height, d=depth)
                if row.condition_expr:
                    evaluate(row.condition_expr, namespace, label)
                quantity = evaluate(row.qty_expr, namespace, label)
                if quantity < 0:
                    raise ValidationError(_(
                        "%(label)s: the quantity works out to %(qty)s.",
                        label=label, qty=quantity))
