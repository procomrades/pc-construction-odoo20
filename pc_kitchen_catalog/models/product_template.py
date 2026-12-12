from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import float_is_zero


class ProductTemplate(models.Model):
    """A board and an edge band are products, not a catalogue of their own.

    Both are bought, stocked and consumed, so they have to be products for a
    manufacturing order to issue them at all; and a second catalogue would
    mean two places to maintain one price. A board is stocked in **sheets**,
    because that is how the yard counts them and how a purchase order reads,
    and the m2 rate is derived from the sheet price rather than typed again.
    """
    _inherit = 'product.template'

    kitchen_material_type = fields.Selection(
        [('board', "Board"), ('edge_band', "Edge Band")],
        string="Kitchen Material",
        help="Set this to have the product offered as a cabinet's carcass, "
             "front, back or edge banding.")
    kitchen_sheet_length = fields.Float(
        string="Sheet Length", help="Long side of a sheet, in millimetres.")
    kitchen_sheet_width = fields.Float(
        string="Sheet Width", help="Short side of a sheet, in millimetres.")
    kitchen_board_thickness = fields.Float(
        string="Board Thickness", help="In millimetres.")
    kitchen_has_grain = fields.Boolean(
        string="Has Grain",
        help="A grained board cannot be turned to make a panel fit: the "
             "grain would run the wrong way on a visible face.")
    kitchen_sheet_area_m2 = fields.Float(
        string="Sheet Area", compute='_compute_kitchen_sheet_area_m2',
        store=True, digits=(16, 4), help="Square metres in one sheet.")
    kitchen_rate_per_m2 = fields.Monetary(
        string="Rate per m²", compute='_compute_kitchen_rates', store=True,
        help="Derived: the sheet's cost divided by its area. One price, in "
             "one place - the product's own cost.")
    kitchen_rate_per_m = fields.Monetary(
        string="Rate per m", compute='_compute_kitchen_rates', store=True,
        help="An edge band's cost per linear metre, which is its own cost "
             "because a band is stocked in metres.")

    @api.depends('kitchen_sheet_length', 'kitchen_sheet_width')
    def _compute_kitchen_sheet_area_m2(self):
        for template in self:
            template.kitchen_sheet_area_m2 = (
                template.kitchen_sheet_length * template.kitchen_sheet_width
                / 1_000_000.0)

    @api.depends('standard_price', 'kitchen_material_type',
                 'kitchen_sheet_area_m2')
    def _compute_kitchen_rates(self):
        """Both rates together: they read the same two inputs.

        Every record is assigned, zero included. A compute that skipped a
        record would have Odoo write 0.0 anyway, and then the zero would look
        like an answer rather than an omission.
        """
        for template in self:
            area = template.kitchen_sheet_area_m2
            is_board = template.kitchen_material_type == 'board'
            template.kitchen_rate_per_m2 = (
                template.standard_price / area
                if is_board and not float_is_zero(area, precision_digits=6)
                else 0.0)
            template.kitchen_rate_per_m = (
                template.standard_price
                if template.kitchen_material_type == 'edge_band' else 0.0)

    @api.constrains('kitchen_material_type', 'kitchen_sheet_length',
                    'kitchen_sheet_width')
    def _check_kitchen_sheet_size(self):
        for template in self:
            if template.kitchen_material_type != 'board':
                continue
            if (float_is_zero(template.kitchen_sheet_length, precision_digits=2)
                    or float_is_zero(template.kitchen_sheet_width,
                                     precision_digits=2)):
                raise ValidationError(_(
                    "Give %(board)s a sheet length and width. A board's sheet "
                    "size is what a panel is checked against before it is cut "
                    "and what the material estimate is measured in; without "
                    "it, both answer nothing.",
                    board=template.display_name))

    def _kitchen_fits(self, length_mm, width_mm, grain):
        """Can this board yield a panel of this size, this way up.

        Two things decide it, and both have to be read. The panel's own
        grain says which of its dimensions must run along the sheet - a
        front grained across its width lies the other way up from a side
        grained along its length. The BOARD's grain says whether turning
        the panel spoils anything at all: a plain white melamine sheet has
        no grain to run the wrong way, so a row that asks for one is asking
        for nothing and the panel may be turned.

        One function, so the configurator's refusal and any later nesting
        answer the same question the same way.
        """
        self.ensure_one()
        sheet_long = self.kitchen_sheet_length
        sheet_short = self.kitchen_sheet_width

        def lies(along, across):
            return along <= sheet_long and across <= sheet_short

        if grain == 'width':
            primary, turned = (width_mm, length_mm), (length_mm, width_mm)
        else:
            primary, turned = (length_mm, width_mm), (width_mm, length_mm)
        if lies(*primary):
            return True
        if grain == 'none' or not self.kitchen_has_grain:
            return lies(*turned)
        return False


class ProductProduct(models.Model):
    """`_inherits` delegates the template's fields to a variant, not its
    methods. A cabinet's board is a variant, so the fit check needs a way in
    from here rather than every caller reaching for `product_tmpl_id`.
    """
    _inherit = 'product.product'

    def _kitchen_fits(self, length_mm, width_mm, grain):
        self.ensure_one()
        return self.product_tmpl_id._kitchen_fits(length_mm, width_mm, grain)
