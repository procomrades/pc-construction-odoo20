from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from .expression import build_namespace, evaluate


class KitchenCabinet(models.Model):
    """One cabinet in a run: a type, three dimensions, and its options.

    Nothing here is derived until `action_configure` runs. That action is
    what turns the type's expressions into panels that can be cut, and it
    freezes the rates it used onto those panels.
    """

    _name = 'kitchen.cabinet'
    _description = "Configured cabinet"
    _order = 'run_id, sequence, id'

    run_id = fields.Many2one(
        'kitchen.run', string="Kitchen run", required=True,
        ondelete='cascade', index=True)
    sequence = fields.Integer(default=10)
    type_id = fields.Many2one(
        'kitchen.cabinet.type', string="Cabinet type", required=True,
        ondelete='restrict')
    standard_id = fields.Many2one(
        related='run_id.standard_id', store=True, readonly=True)
    company_id = fields.Many2one(related='run_id.company_id', store=True)
    currency_id = fields.Many2one(related='run_id.currency_id')
    position_label = fields.Char(
        string="Position",
        help="Where it goes on the wall, as the fitters read it: B1, W3.")
    quantity = fields.Float(string="Qty", digits='Product Unit', default=1.0)

    width = fields.Float(string="Width (mm)", required=True)
    height = fields.Float(string="Height (mm)", required=True)
    depth = fields.Float(string="Depth (mm)", required=True)

    carcass_board_id = fields.Many2one(
        'product.product', string="Carcass board", ondelete='restrict')
    front_board_id = fields.Many2one(
        'product.product', string="Front board", ondelete='restrict')
    back_board_id = fields.Many2one(
        'product.product', string="Back board", ondelete='restrict')
    edge_band_id = fields.Many2one(
        'product.product', string="Edge band", ondelete='restrict')

    option_value_ids = fields.One2many(
        'kitchen.cabinet.option.value', 'cabinet_id', string="Options")
    part_ids = fields.One2many('kitchen.cabinet.part', 'cabinet_id',
                               string="Panels")
    hardware_ids = fields.One2many('kitchen.cabinet.hardware', 'cabinet_id',
                                   string="Hardware")

    labour_rate_snapshot = fields.Monetary(
        string="Labour rate", readonly=True,
        help="The standard's rate as it stood when this cabinet was "
             "configured.")
    labour_minutes = fields.Float(string="Labour (minutes)", readonly=True)

    # Task 7 computes these from the snapshots above.
    material_cost = fields.Monetary(string="Material cost", readonly=True)
    labour_cost = fields.Monetary(string="Labour cost", readonly=True)
    price_unit = fields.Monetary(string="Unit price", readonly=True)

    state = fields.Selection(
        [('draft', "Draft"), ('configured', "Configured"),
         ('confirmed', "Confirmed"), ('produced', "Produced"),
         ('superseded', "Superseded")],
        default='draft', required=True, copy=False)

    @api.depends('type_id', 'position_label', 'width', 'height', 'depth')
    def _compute_display_name(self):
        for cabinet in self:
            size = (f"{int(cabinet.width)}×{int(cabinet.height)}"
                    f"×{int(cabinet.depth)}")
            label = cabinet.position_label or cabinet.type_id.code or ''
            cabinet.display_name = (
                f"{label} {cabinet.type_id.name} {size}".strip())

    def _option_values(self):
        """option code -> value, the type's defaults with this cabinet's
        choices written over them.

        Reading the defaults first means a type that gains an option still
        configures: the cabinets already in the run take the new option's
        default rather than failing on an undefined name.
        """
        self.ensure_one()
        values = self.type_id._option_defaults()
        for row in self.option_value_ids:
            if row.code:
                values[row.code] = row.value
        return values

    def _configure_namespace(self):
        self.ensure_one()
        return build_namespace(
            self.standard_id, self.width, self.height, self.depth,
            self._option_values())

    def _board_for(self, part_template):
        """Which board a row is cut from, resolved against this cabinet."""
        self.ensure_one()
        by_role = {
            'carcass': self.carcass_board_id,
            'front': self.front_board_id or self.carcass_board_id,
            'back': self.back_board_id or self.carcass_board_id,
            'custom': part_template.board_id,
        }
        board = by_role.get(part_template.board_role)
        if not board:
            raise ValidationError(_(
                "%(part)s is cut from the %(role)s, and this cabinet has "
                "none chosen.",
                part=part_template.name,
                role=dict(part_template._fields['board_role'].selection)[
                    part_template.board_role]))
        return board

    def action_configure(self):
        """Turn the type's expressions into panels and hardware.

        Re-running on a draft replaces what was there: the designer changes
        a width and presses again. A cabinet past draft is refused, because
        its parts are the document a price was quoted from.
        """
        for cabinet in self:
            if cabinet.state not in ('draft', 'configured'):
                raise ValidationError(_(
                    "%(cabinet)s is %(state)s. A cabinet is only configured "
                    "while it is still a draft; change it by raising a "
                    "revision of the run instead.",
                    cabinet=cabinet.display_name,
                    state=dict(
                        cabinet._fields['state'].selection)[cabinet.state]))
            cabinet._configure_one()
        return True

    def _configure_one(self):
        self.ensure_one()
        namespace = self._configure_namespace()
        standard = self.standard_id

        self.part_ids.unlink()
        self.hardware_ids.unlink()

        part_values = []
        for template in self.type_id.part_template_ids:
            label = _("%(part)s on %(cabinet)s",
                      part=template.name, cabinet=self.display_name)
            if template.condition_expr and not evaluate(
                    template.condition_expr, namespace, label):
                continue
            quantity = evaluate(template.qty_expr, namespace, label)
            length = evaluate(template.length_expr, namespace, label)
            width = evaluate(template.width_expr, namespace, label)
            if float(round(quantity, 3)) == 0.0:
                continue
            board = self._board_for(template)
            part_values.append({
                'sequence': template.sequence,
                'name': template.name,
                'role': template.role,
                'board_id': board.id,
                'qty': quantity,
                'length_mm': int(round(length)),
                'width_mm': int(round(width)),
                'grain': template.grain,
                'edge_l1_id': template.edge_l1_id.id,
                'edge_l2_id': template.edge_l2_id.id,
                'edge_w1_id': template.edge_w1_id.id,
                'edge_w2_id': template.edge_w2_id.id,
                'drilling_pattern': template.drilling_pattern,
                'rate_per_m2': board.kitchen_rate_per_m2,
                'edge_rate_per_m': self.edge_band_id.kitchen_rate_per_m,
                'label_code': self._label_code(template.sequence),
            })

        hardware_values = []
        for template in self.type_id.hardware_template_ids:
            label = _("%(item)s on %(cabinet)s",
                      item=template.product_id.display_name,
                      cabinet=self.display_name)
            if template.condition_expr and not evaluate(
                    template.condition_expr, namespace, label):
                continue
            quantity = evaluate(template.qty_expr, namespace, label)
            if float(round(quantity, 3)) == 0.0:
                continue
            hardware_values.append({
                'sequence': template.sequence,
                'product_id': template.product_id.id,
                'qty': quantity,
                'unit_cost': template.product_id.standard_price,
            })

        labour_minutes = 0.0
        if self.type_id.labour_minutes_expr:
            labour_minutes = evaluate(
                self.type_id.labour_minutes_expr, namespace,
                _("Labour on %(cabinet)s", cabinet=self.display_name))

        self.write({
            'part_ids': [(0, 0, values) for values in part_values],
            'hardware_ids': [(0, 0, values) for values in hardware_values],
            'labour_rate_snapshot': standard.labour_rate,
            'labour_minutes': labour_minutes,
            'state': 'configured',
        })

    def _label_code(self, part_sequence):
        """The code printed on the panel's label.

        Run, cabinet, panel — so a panel found on the floor can be put back
        in the right kitchen without reading a drawing.
        """
        self.ensure_one()
        reference = self.run_id.reference or str(self.run_id.id)
        return f"{reference}-{self.sequence:03d}-{part_sequence:03d}"
