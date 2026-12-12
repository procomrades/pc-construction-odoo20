from odoo import api, fields, models


class KitchenConstructionStandard(models.Model):
    """How this shop builds a carcass - the numbers every cabinet derives from.

    A cabinet type's panel rows are arithmetic over `W`, `H`, `D` and these
    values, so an expression resolves `std` without qualifying it. That is
    only sound while exactly one standard is active per company, which the
    unique index below enforces.
    """
    _name = 'kitchen.construction.standard'
    _description = "Kitchen Construction Standard"
    _order = 'company_id, name'

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company', required=True, index=True,
        default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id')

    # --- board and back -------------------------------------------------
    board_thickness = fields.Float(
        string="Board Thickness", default=18.0, required=True,
        help="Carcass board thickness in millimetres. Exposed to a cabinet "
             "type's expressions as T, so a bottom panel is W - 2*T.")
    back_thickness = fields.Float(
        string="Back Thickness", default=8.0,
        help="Back panel thickness in millimetres.")
    back_groove_depth = fields.Float(
        string="Back Groove Depth", default=8.0,
        help="How deep the groove the back sits in is cut, in millimetres. "
             "The back is wider than the clear opening by twice this.")
    back_groove_setback = fields.Float(
        string="Back Groove Setback", default=12.0,
        help="How far the back's groove sits in from the rear edge of the "
             "sides, in millimetres. A bottom panel is shortened by it.")

    # --- joinery and holes ----------------------------------------------
    carcass_method = fields.Selection(
        [('dowel', "Dowelled"),
         ('confirmat', "Confirmat screwed"),
         ('dado', "Dadoed")],
        string="Carcass Method", default='dowel', required=True,
        help="How a carcass is joined. It decides the drilling pattern and, "
             "from phase 2, the operation set.")
    system_hole_pitch = fields.Float(
        string="System Hole Pitch", default=32.0,
        help="Spacing of the system holes, in millimetres. 32 is the "
             "European standard and hardware is bored to it.")
    system_hole_offset = fields.Float(
        string="System Hole Offset", default=37.0,
        help="Distance from the front edge to the first row of system "
             "holes, in millimetres.")

    # --- fronts and reveals ---------------------------------------------
    toe_kick_height = fields.Float(
        string="Toe Kick Height", default=100.0,
        help="Height of the plinth under a base unit, in millimetres. A "
             "base unit's sides are shortened by it; a wall unit's are not.")
    toe_kick_setback = fields.Float(
        string="Toe Kick Setback", default=50.0,
        help="How far the plinth sits back from the front of the carcass, "
             "in millimetres.")
    door_reveal = fields.Float(
        string="Door Reveal", default=3.0,
        help="Gap left around a door, in millimetres. Two doors on one "
             "carcass lose three reveals between and beside them.")
    drawer_gap = fields.Float(
        string="Drawer Gap", default=3.0,
        help="Gap between drawer fronts, in millimetres.")
    shelf_clearance = fields.Float(
        string="Shelf Clearance", default=1.0,
        help="How much narrower than the clear opening a shelf is cut, in "
             "millimetres, so it can be lifted in and out.")
    shelf_depth_setback = fields.Float(
        string="Shelf Depth Setback", default=20.0,
        help="How far a shelf sits back from the front edge, in millimetres.")

    # --- rates ----------------------------------------------------------
    default_edge_band_id = fields.Many2one(
        'product.product', string="Default Edge Band",
        help="The band a cabinet type reaches for when its panel row names "
             "no other.")
    labour_rate = fields.Monetary(
        string="Labour Rate", currency_field='currency_id',
        help="Shop rate per hour. A cabinet type's labour minutes are "
             "priced at it, and the rate is frozen onto the cabinet when it "
             "is configured.")
    saw_kerf = fields.Float(
        string="Saw Kerf", default=4.0,
        help="Width of cut, in millimetres. Used only by the sheet yield "
             "estimate, which is not nesting.")
    overhead_pct = fields.Float(
        string="Overhead %", digits=(16, 4),
        help="Added to material plus labour before margin. 0.1 is ten "
             "per cent.")

    _one_active_per_company = models.UniqueIndex(
        "(company_id) WHERE active IS TRUE",
        "There is already an active construction standard for this company. "
        "Archive it before adding another: a cabinet type's expressions have "
        "to resolve one standard without ambiguity.")

    @api.model
    def _active_standard(self, company=None):
        """The company's one active standard, or an empty recordset.

        Every caller that needs `std` goes through here, so "there is no
        standard" is one empty recordset rather than a different guess in
        each module.
        """
        company = company or self.env.company
        return self.search([('company_id', '=', company.id)], limit=1)
