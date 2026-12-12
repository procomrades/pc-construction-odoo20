from odoo import api, fields, models


class KitchenCabinetPart(models.Model):
    """One panel to cut, as a record.

    These are written by `action_configure`, not computed. Once the run is
    confirmed the part records *are* the document: a stored compute that
    skipped confirmed records would leave the field unassigned and Odoo
    would write 0.0, so the frozen figure would silently become zero.
    """

    _name = 'kitchen.cabinet.part'
    _description = "Cabinet panel"
    _order = 'cabinet_id, sequence, id'

    cabinet_id = fields.Many2one(
        'kitchen.cabinet', required=True, ondelete='cascade', index=True)
    run_id = fields.Many2one(related='cabinet_id.run_id', store=True,
                             index=True)
    company_id = fields.Many2one(related='cabinet_id.company_id', store=True)
    currency_id = fields.Many2one(related='cabinet_id.currency_id')
    sequence = fields.Integer(default=10)
    name = fields.Char(required=True)
    role = fields.Selection(
        [('side', "Side"), ('top', "Top"), ('bottom', "Bottom"),
         ('shelf', "Shelf"), ('back', "Back"), ('door', "Door"),
         ('drawer_front', "Drawer front"), ('drawer_box', "Drawer box"),
         ('rail', "Rail"), ('toe_kick', "Toe kick"), ('filler', "Filler")],
        required=True, default='side')
    board_id = fields.Many2one('product.product', string="Board",
                               required=True, ondelete='restrict')
    qty = fields.Float(string="Quantity", digits='Product Unit', default=1.0)
    # Integers, not floats: a panel is cut to the millimetre, and a float
    # millimetre prints on the label as 563.9999.
    length_mm = fields.Integer(string="Length (mm)")
    width_mm = fields.Integer(string="Width (mm)")
    grain = fields.Selection(
        [('none', "No grain"), ('length', "Along the length"),
         ('width', "Across the width")], default='none', required=True)
    edge_l1_id = fields.Many2one('product.product', string="Front edge")
    edge_l2_id = fields.Many2one('product.product', string="Back edge")
    edge_w1_id = fields.Many2one('product.product', string="Left edge")
    edge_w2_id = fields.Many2one('product.product', string="Right edge")
    drilling_pattern = fields.Char(string="Drilling")
    label_code = fields.Char(string="Label", index=True, copy=False)

    area_m2 = fields.Float(
        string="Area (m²)", digits=(12, 4),
        compute='_compute_area_and_edge', store=True)
    edge_m = fields.Float(
        string="Edge band (m)", digits=(12, 3),
        compute='_compute_area_and_edge', store=True)

    # Snapshots, written at configure time. Never read live off the product:
    # a manager's price edit next month must not re-value a signed
    # quotation.
    rate_per_m2 = fields.Monetary(string="Board rate / m²", readonly=True)
    edge_rate_per_m = fields.Monetary(string="Edge rate / m", readonly=True)
    edge_cost = fields.Monetary(
        string="Edge band cost", readonly=True,
        help="Priced edge by edge at the band this cabinet was configured "
             "with, each against its own length.")

    @api.depends('qty', 'length_mm', 'width_mm',
                 'edge_l1_id', 'edge_l2_id', 'edge_w1_id', 'edge_w2_id')
    def _compute_area_and_edge(self):
        for part in self:
            part.area_m2 = (
                part.length_mm * part.width_mm / 1000000.0 * part.qty)
            banded = 0.0
            if part.edge_l1_id:
                banded += part.length_mm
            if part.edge_l2_id:
                banded += part.length_mm
            if part.edge_w1_id:
                banded += part.width_mm
            if part.edge_w2_id:
                banded += part.width_mm
            part.edge_m = banded / 1000.0 * part.qty


class KitchenCabinetHardware(models.Model):
    """One hardware item on one cabinet, with its cost frozen."""

    _name = 'kitchen.cabinet.hardware'
    _description = "Cabinet hardware"
    _order = 'cabinet_id, sequence, id'

    cabinet_id = fields.Many2one(
        'kitchen.cabinet', required=True, ondelete='cascade', index=True)
    run_id = fields.Many2one(related='cabinet_id.run_id', store=True,
                             index=True)
    company_id = fields.Many2one(related='cabinet_id.company_id', store=True)
    currency_id = fields.Many2one(related='cabinet_id.currency_id')
    sequence = fields.Integer(default=10)
    product_id = fields.Many2one(
        'product.product', string="Item", required=True, ondelete='restrict')
    qty = fields.Float(string="Quantity", digits='Product Unit', default=1.0)
    unit_cost = fields.Monetary(string="Unit cost", readonly=True)
