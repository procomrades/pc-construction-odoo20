from markupsafe import Markup, escape

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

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

    margin_pct_snapshot = fields.Float(
        string="Margin %", digits=(16, 4), readonly=True,
        help="The margin as it stood when this cabinet was confirmed. "
             "Until then the margin is live, because repricing a quotation "
             "before it goes out is deliberate work.")
    overhead_pct_snapshot = fields.Float(
        string="Overhead %", digits=(5, 4), readonly=True,
        help="The standard's overhead as it stood when this cabinet was "
             "configured. Frozen with the rates, for the same reason.")

    panel_area_m2 = fields.Float(
        string="Panel area (m²)", digits=(12, 4),
        compute='_compute_quantities', store=True)
    edge_length_m = fields.Float(
        string="Edge band (m)", digits=(12, 3),
        compute='_compute_quantities', store=True)

    material_cost = fields.Monetary(
        string="Board cost", compute='_compute_cost', store=True)
    edge_cost = fields.Monetary(
        string="Edge band cost", compute='_compute_cost', store=True)
    edge_band_resolved_id = fields.Many2one(
        'product.product', string="Band used", readonly=True,
        help="The band actually written onto this cabinet's panels, which "
             "is what the shop applies and what the customer is charged.")
    hardware_cost = fields.Monetary(
        string="Hardware cost", compute='_compute_cost', store=True)
    labour_cost = fields.Monetary(
        string="Labour cost", compute='_compute_cost', store=True)
    overhead_amount = fields.Monetary(
        string="Overhead", compute='_compute_cost', store=True)
    cost_total = fields.Monetary(
        string="Cost", compute='_compute_cost', store=True)
    price_unit = fields.Monetary(
        string="Unit price", compute='_compute_price', store=True)
    price_subtotal = fields.Monetary(
        string="Price", compute='_compute_price', store=True)

    revision = fields.Integer(default=1, readonly=True, copy=False)
    supersedes_id = fields.Many2one(
        'kitchen.cabinet', string="Supersedes", readonly=True, copy=False)
    superseded_by_id = fields.Many2one(
        'kitchen.cabinet', string="Superseded by", readonly=True, copy=False)

    option_summary = fields.Char(
        string="Options", compute='_compute_option_summary',
        help="The options in words, as they read on the customer's "
             "specification.")

    blocker_html = fields.Html(
        string="Why this cannot be configured yet", compute='_compute_blocker_html',
        sanitize=False)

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

    @api.depends('part_ids.area_m2', 'part_ids.edge_m')
    def _compute_quantities(self):
        """How much board and how much banding this cabinet takes.

        Read off the panel records, which are frozen once the run is
        confirmed, so these do not move when the type is edited later.
        """
        for cabinet in self:
            cabinet.panel_area_m2 = sum(cabinet.part_ids.mapped('area_m2'))
            cabinet.edge_length_m = sum(cabinet.part_ids.mapped('edge_m'))

    @api.depends('part_ids.area_m2', 'part_ids.rate_per_m2',
                 'part_ids.edge_cost',
                 'hardware_ids.qty', 'hardware_ids.unit_cost',
                 'labour_minutes', 'labour_rate_snapshot',
                 'overhead_pct_snapshot')
    def _compute_cost(self):
        """The build-up, every term from a rate frozen onto a record.

        Nothing here reads a product's price. That is the whole point: a
        manager raising the board price next month must not re-value a
        quotation the customer has already signed.
        """
        for cabinet in self:
            material = sum(part.area_m2 * part.rate_per_m2
                           for part in cabinet.part_ids)
            # The panel's own frozen banding cost: each banded edge was
            # priced at the band the cabinet was configured with, against
            # that edge's own length.
            edge = sum(cabinet.part_ids.mapped('edge_cost'))
            hardware = sum(row.qty * row.unit_cost
                           for row in cabinet.hardware_ids)
            labour = (cabinet.labour_minutes / 60.0
                      * cabinet.labour_rate_snapshot)
            direct = material + edge + hardware + labour
            overhead = direct * cabinet.overhead_pct_snapshot
            cabinet.material_cost = material
            cabinet.edge_cost = edge
            cabinet.hardware_cost = hardware
            cabinet.labour_cost = labour
            cabinet.overhead_amount = overhead
            cabinet.cost_total = direct + overhead

    @api.depends('cost_total', 'quantity', 'state', 'margin_pct_snapshot',
                 'run_id.margin_pct', 'type_id.margin_pct')
    def _compute_price(self):
        """Cost plus margin.

        The margin stays live while the run is a draft - a manager repricing
        a quotation before it goes out expects the figure to move - and is
        frozen the moment the run is confirmed. Without that freeze, raising
        a type's margin for next season's quotes reprices every kitchen
        already signed, and a superseded cabinet's recorded price moves too,
        which destroys the one thing it is kept for.
        """
        for cabinet in self:
            cabinet.price_unit = cabinet.cost_total * (
                1.0 + cabinet._margin())
            cabinet.price_subtotal = cabinet.price_unit * cabinet.quantity

    def _margin(self):
        """The margin this cabinet is priced at.

        A zero on the run means "use the type's": a Float cannot be null,
        so there is no other way to say "not set here". A run that really
        is to be sold at cost sets the type's margin to zero.
        """
        self.ensure_one()
        if self.state not in ('draft', 'configured'):
            return self.margin_pct_snapshot
        return self.run_id.margin_pct or self.type_id.margin_pct

    def _oversize_blockers(self):
        """One sentence per panel this cabinet's board cannot cut.

        Evaluated from the type's expressions rather than from `part_ids`,
        because the answer is needed before the panels exist. A row whose
        expressions do not evaluate is left alone: `action_configure` is
        what reports a broken expression, and this method is read by a
        compute that must never raise.
        """
        self.ensure_one()
        blockers = []
        try:
            namespace = self._configure_namespace()
        except Exception:
            return blockers
        for template in self.type_id.part_template_ids:
            try:
                if template.condition_expr and not evaluate(
                        template.condition_expr, namespace, template.name):
                    continue
                length = int(round(evaluate(
                    template.length_expr, namespace, template.name)))
                width = int(round(evaluate(
                    template.width_expr, namespace, template.name)))
                board = self._board_for(template)
            except Exception:
                continue
            if not board.kitchen_sheet_length or not board.kitchen_sheet_width:
                continue
            if board._kitchen_fits(length, width, template.grain):
                continue
            blockers.append(_(
                "%(part)s comes out %(length)s × %(width)s mm, and "
                "%(board)s is a %(sheet_long)s × %(sheet_short)s mm sheet "
                "%(why)s. Make the cabinet smaller, or choose a board that "
                "comes in a bigger sheet.",
                part=template.name, length=length, width=width,
                board=board.display_name,
                sheet_long=int(board.kitchen_sheet_length),
                sheet_short=int(board.kitchen_sheet_width),
                why=(_("and the grain has to run along the panel, so it "
                       "cannot be turned")
                     if template.grain != 'none'
                     else _("either way up"))))
        return blockers

    @api.depends('option_value_ids.value', 'option_value_ids.option_id')
    def _compute_option_summary(self):
        """The options as a customer reads them, not as codes.

        A boolean reads Yes or No; a count reads the number. Own method,
        and not stored: it is display text derived from rows that are
        already stored.
        """
        for cabinet in self:
            parts = []
            for row in cabinet.option_value_ids:
                option = row.option_id
                if option.value_type == 'boolean':
                    shown = _("Yes") if row.value else _("No")
                else:
                    shown = str(row.value)
                parts.append(f"{option.name}: {shown}")
            cabinet.option_summary = ", ".join(parts)

    def _compute_blocker_html(self):
        """The banner above the sheet, rendering exactly what the button would
        raise.

        Not stored, and on a method of its own: a non-stored compute sharing
        its method with stored ones makes reading it rewrite them.
        """
        for cabinet in self:
            blockers = (cabinet._reconfigure_blockers()
                        or cabinet._configure_blockers())
            if blockers:
                items = ''.join(f'<li>{escape(sentence)}</li>'
                                for sentence in blockers)
                cabinet.blocker_html = Markup(f'<ul>{items}</ul>')
            else:
                cabinet.blocker_html = False

    def _reconfigure_blockers(self):
        """Why this cabinet may not be configured again at all."""
        self.ensure_one()
        if self.state in ('draft', 'configured'):
            return []
        return [_(
            "%(cabinet)s has been %(state)s, so its panels are the document "
            "it was priced from. Press Revise to change it: that keeps this "
            "one and starts a new revision.",
            cabinet=self.display_name,
            state=dict(self._fields['state'].selection)[self.state])]

    def _configure_blockers(self):
        """Plain sentences saying what is missing, in the order to fix it."""
        self.ensure_one()
        blockers = []
        standard = self.standard_id
        if not standard or not standard.active:
            blockers.append(_(
                "This run has no active construction standard. Set one on "
                "the run before configuring: every panel size is measured "
                "from it."))
        cab_type = self.type_id
        for label, value, low, high in (
                (_("width"), self.width, cab_type.min_width,
                 cab_type.max_width),
                (_("height"), self.height, cab_type.min_height,
                 cab_type.max_height),
                (_("depth"), self.depth, cab_type.min_depth,
                 cab_type.max_depth)):
            if value < low or value > high:
                blockers.append(_(
                    "The %(dimension)s is %(value)s mm, and %(type)s is "
                    "built between %(low)s and %(high)s mm. Change the "
                    "%(dimension)s, or pick a type that goes that far.",
                    dimension=label, value=int(value), type=cab_type.name,
                    low=int(low), high=int(high)))
        roles_used = set(cab_type.part_template_ids.mapped('board_role'))
        for role, field_name, title in (
                ('carcass', 'carcass_board_id', _("carcass board")),
                ('front', 'front_board_id', _("front board")),
                ('back', 'back_board_id', _("back board"))):
            if role in roles_used and not self[field_name]:
                blockers.append(_(
                    "%(type)s has panels cut from the %(board)s, and none is "
                    "chosen. Pick one before configuring.",
                    type=cab_type.name, board=title))
        for row in self.option_value_ids:
            option = row.option_id
            if not option.min_value <= row.value <= option.max_value:
                blockers.append(_(
                    "%(option)s is set to %(value)s, and %(type)s allows "
                    "%(low)s to %(high)s. Change it before configuring.",
                    option=option.name, value=row.value, type=cab_type.name,
                    low=option.min_value, high=option.max_value))
        for field_name, kind, title in (
                ('carcass_board_id', 'board', _("carcass board")),
                ('front_board_id', 'board', _("front board")),
                ('back_board_id', 'board', _("back board")),
                ('edge_band_id', 'edge_band', _("edge band"))):
            product = self[field_name]
            if product and product.kitchen_material_type != kind:
                blockers.append(_(
                    "%(product)s is chosen as the %(slot)s, and it is not a "
                    "kitchen %(kind)s. Pick one from the kitchen materials, "
                    "or a panel is costed at nothing at all.",
                    product=product.display_name, slot=title,
                    kind=(_("board") if kind == 'board'
                          else _("edge band"))))
        if not self._resolved_band() and any(
                template.edge_l1_id or template.edge_l2_id
                or template.edge_w1_id or template.edge_w2_id
                for template in cab_type.part_template_ids):
            blockers.append(_(
                "%(type)s has panels that are edge banded, and no band is "
                "chosen here or on %(standard)s. Pick one, or the banding "
                "is quoted at nothing.",
                type=cab_type.name, standard=standard.name or ''))
        if not blockers:
            # Only once the dimensions and the boards are sound: a panel
            # size derived from a width the type refuses is not news.
            blockers += self._oversize_blockers()
        return blockers

    #: Changing any of these after confirmation makes the document and the
    #: panels disagree, so they are refused on the model. A `readonly`
    #: column is a courtesy an import, a server action or the run's own
    #: editable list writes straight past.
    COMMITTED_FIELDS = (
        'type_id', 'width', 'height', 'depth', 'quantity',
        'carcass_board_id', 'front_board_id', 'back_board_id',
        'edge_band_id', 'option_value_ids', 'run_id',
    )

    def write(self, vals):
        guarded = sorted(set(vals) & set(self.COMMITTED_FIELDS))
        if guarded:
            for cabinet in self:
                if cabinet.state in ('draft', 'configured'):
                    continue
                raise UserError(_(
                    "%(cabinet)s has been %(state)s, so %(fields)s cannot "
                    "be changed: its panels are the document it was priced "
                    "from. Press Revise, which keeps this one and starts a "
                    "new revision.",
                    cabinet=cabinet.display_name,
                    state=dict(
                        cabinet._fields['state'].selection)[cabinet.state],
                    fields=", ".join(
                        cabinet._fields[name]._description_string(self.env)
                        for name in guarded)))
        return super().write(vals)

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

    def _resolved_band(self):
        """The band this cabinet's panels are actually banded with.

        The type's row says WHICH edges are banded; this says which band.
        Reading the rate off the cabinet while writing the type's own
        product onto the panel is how the shop came to consume white while
        the customer was charged oak - and how, with no band chosen at all,
        every kitchen was quoted with no banding cost.
        """
        self.ensure_one()
        return self.edge_band_id or self.standard_id.default_edge_band_id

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
        a width and presses again. Anything past configured is refused and
        pointed at Revise, because its parts are the document a price was
        quoted from.
        """
        for cabinet in self:
            blockers = (cabinet._reconfigure_blockers()
                        or cabinet._configure_blockers())
            if blockers:
                raise UserError('\n'.join(blockers))
            cabinet._configure_one()
        return True

    def action_revise(self):
        """Keep this cabinet exactly as it is, and start a new revision.

        Spec 9.3: a change after signature supersedes rather than edits. The
        original keeps its panels and the rates it was priced at.
        """
        self.ensure_one()
        if self.state != 'confirmed' or self.superseded_by_id:
            raise UserError(_(
                "Only a confirmed cabinet that has not already been revised "
                "can be revised. %(cabinet)s is %(state)s.",
                cabinet=self.display_name,
                state=dict(self._fields['state'].selection)[self.state]))
        revision = self.copy({
            'revision': self.revision + 1,
            'supersedes_id': self.id,
            'state': 'draft',
        })
        revision.part_ids.unlink()
        revision.hardware_ids.unlink()
        revision.write({
            'labour_rate_snapshot': 0.0,
            'overhead_pct_snapshot': 0.0,
            'margin_pct_snapshot': 0.0,
            'labour_minutes': 0.0,
        })
        self.write({
            'state': 'superseded',
            'superseded_by_id': revision.id,
        })
        return revision

    def _configure_one(self):
        self.ensure_one()
        namespace = self._configure_namespace()
        standard = self.standard_id

        self.part_ids.unlink()
        self.hardware_ids.unlink()

        band = self._resolved_band()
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
                'edge_l1_id': (band or template.edge_l1_id).id
                               if template.edge_l1_id else False,
                'edge_l2_id': (band or template.edge_l2_id).id
                               if template.edge_l2_id else False,
                'edge_w1_id': (band or template.edge_w1_id).id
                               if template.edge_w1_id else False,
                'edge_w2_id': (band or template.edge_w2_id).id
                               if template.edge_w2_id else False,
                'drilling_pattern': template.drilling_pattern,
                'rate_per_m2': board.kitchen_rate_per_m2,
                'edge_rate_per_m': band.kitchen_rate_per_m,
                'edge_cost': self._edge_cost_for(
                    template, band, quantity, length, width),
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
            'edge_band_resolved_id': band.id,
            'part_ids': [(0, 0, values) for values in part_values],
            'hardware_ids': [(0, 0, values) for values in hardware_values],
            'labour_rate_snapshot': standard.labour_rate,
            'overhead_pct_snapshot': standard.overhead_pct,
            'labour_minutes': labour_minutes,
            'state': 'configured',
        })

    def _edge_cost_for(self, template, band, quantity, length, width):
        """What banding this panel costs, edge by edge.

        Each banded edge is priced against its OWN length: a front edge
        runs the panel's length, a side edge its width. Summing the metres
        first and multiplying by one rate gives the same answer only while
        every edge carries the same band, which is not something to rely
        on.
        """
        self.ensure_one()
        total = 0.0
        for named, size in ((template.edge_l1_id, length),
                            (template.edge_l2_id, length),
                            (template.edge_w1_id, width),
                            (template.edge_w2_id, width)):
            if not named:
                continue
            product = band or named
            total += size / 1000.0 * product.kitchen_rate_per_m
        return total * quantity

    def _label_code(self, part_sequence):
        """The code printed on the panel's label.

        Run, cabinet, panel — so a panel found on the floor can be put back
        in the right kitchen without reading a drawing.
        """
        self.ensure_one()
        reference = self.run_id.reference or str(self.run_id.id)
        return f"{reference}-{self.sequence:03d}-{part_sequence:03d}"

    def action_open_superseding_revision(self):
        """Open the revision that replaced this cabinet."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'kitchen.cabinet',
            'res_id': self.superseded_by_id.id,
            'view_mode': 'form',
        }
