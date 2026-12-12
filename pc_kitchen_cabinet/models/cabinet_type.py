import re

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class KitchenCabinetType(models.Model):
    """A kind of cabinet, expressed as data rather than as code.

    The type holds rows of expressions - one per panel, one per hardware item
    - written against `W`, `H`, `D`, `T`, `std` and `opt`. Configuring a
    cabinet evaluates them. That is what lets the shop add a 350 mm filler
    without a developer and a module upgrade, which is the whole reason this
    is data and not a Python class per type.

    The type also owns one `product.template`. A quotation line needs a
    product for its income account, tax and unit of measure, and a
    manufacturing order needs one to produce - but a product per *configured*
    cabinet would be thousands of single-use records, so the product belongs
    to the type. Twelve products, not twelve thousand.
    """
    _name = 'kitchen.cabinet.type'
    _description = "Kitchen Cabinet Type"
    _order = 'category, name'

    name = fields.Char(required=True)
    code = fields.Char(
        required=True,
        help="Short identifier used in a panel's label and in the run's "
             "position references.")
    category = fields.Selection(
        [('base', "Base unit"),
         ('wall', "Wall unit"),
         ('tall', "Tall unit"),
         ('corner', "Corner unit"),
         ('drawer_bank', "Drawer bank"),
         ('filler', "Filler"),
         ('open', "Open shelf unit")],
        required=True, default='base')
    active = fields.Boolean(default=True)
    standard_id = fields.Many2one(
        'kitchen.construction.standard', string="Construction Standard",
        required=True,
        default=lambda self:
            self.env['kitchen.construction.standard']._active_standard())
    company_id = fields.Many2one(related='standard_id.company_id', store=True)
    currency_id = fields.Many2one(related='standard_id.currency_id')
    image_1920 = fields.Image()

    default_width = fields.Float(string="Default Width", required=True)
    min_width = fields.Float(string="Minimum Width", required=True)
    max_width = fields.Float(string="Maximum Width", required=True)
    default_height = fields.Float(string="Default Height", required=True)
    min_height = fields.Float(string="Minimum Height", required=True)
    max_height = fields.Float(string="Maximum Height", required=True)
    default_depth = fields.Float(string="Default Depth", required=True)
    min_depth = fields.Float(string="Minimum Depth", required=True)
    max_depth = fields.Float(string="Maximum Depth", required=True)

    labour_minutes_expr = fields.Char(
        string="Labour Minutes",
        help="Minutes to build one of these, as an expression. It may use "
             "W, H, D, T, std and opt, so cutting time can scale with size.")
    margin_pct = fields.Float(
        string="Margin %", digits=(16, 4),
        help="Added on top of cost to give the selling price. 0.25 is "
             "twenty-five per cent. A run may override it.")

    option_ids = fields.One2many(
        'kitchen.cabinet.type.option', 'type_id', string="Options")
    part_template_ids = fields.One2many(
        'kitchen.cabinet.type.part', 'type_id', string="Panels")
    hardware_template_ids = fields.One2many(
        'kitchen.cabinet.type.hardware', 'type_id', string="Hardware")

    product_tmpl_id = fields.Many2one(
        'product.template', string="Product", readonly=True, copy=False,
        help="Created with the type. A quotation line and a manufacturing "
             "order both need a product; this is it, one per type.")

    _code_unique = models.Constraint(
        'unique(code)',
        "That cabinet type code is already in use. A code appears on every "
        "panel label, so two types cannot share one.")

    @api.model_create_multi
    def create(self, vals_list):
        types = super().create(vals_list)
        for cab_type in types:
            if not cab_type.product_tmpl_id:
                cab_type.product_tmpl_id = self.env['product.template'].create(
                    cab_type._product_values())
        return types

    def write(self, vals):
        result = super().write(vals)
        if 'name' in vals:
            # The shop floor reads the product's name on its order, so a type
            # renamed here has to carry through rather than leaving the old
            # wording in production.
            for cab_type in self:
                if cab_type.product_tmpl_id:
                    cab_type.product_tmpl_id.name = cab_type.name
        return result

    def _product_values(self):
        self.ensure_one()
        return {
            'name': self.name,
            'type': 'consu',
            'is_storable': True,
            'sale_ok': True,
            'purchase_ok': False,
            'default_code': self.code,
        }

    def _test_dimension_sets(self):
        """The three dimension sets every expression is validated against.

        Minimum, default and maximum. A row that is positive at the default
        and negative at an extreme is the common typo, and checking only the
        default would let it through to the first customer who orders the
        smallest or largest size the type allows.
        """
        self.ensure_one()
        return [
            (self.min_width, self.min_height, self.min_depth),
            (self.default_width, self.default_height, self.default_depth),
            (self.max_width, self.max_height, self.max_depth),
        ]

    def _option_defaults(self):
        """option code -> default value, for validating the type's rows."""
        self.ensure_one()
        return {option.code: option.default_value
                for option in self.option_ids}

    @api.constrains('min_width', 'max_width', 'default_width',
                    'min_height', 'max_height', 'default_height',
                    'min_depth', 'max_depth', 'default_depth')
    def _check_dimension_bounds(self):
        for cab_type in self:
            for label, low, default, high in (
                    (_("width"), cab_type.min_width, cab_type.default_width,
                     cab_type.max_width),
                    (_("height"), cab_type.min_height, cab_type.default_height,
                     cab_type.max_height),
                    (_("depth"), cab_type.min_depth, cab_type.default_depth,
                     cab_type.max_depth)):
                if low <= 0:
                    raise ValidationError(_(
                        "%(type)s: the minimum %(label)s has to be more than "
                        "zero.", type=cab_type.display_name, label=label))
                if not low <= default <= high:
                    raise ValidationError(_(
                        "%(type)s: the default %(label)s of %(default)s is "
                        "outside the %(low)s to %(high)s this type allows.",
                        type=cab_type.display_name, label=label,
                        default=default, low=low, high=high))


class KitchenCabinetTypeOption(models.Model):
    """An option a cabinet type offers, reached in an expression as `opt.code`.

    Every option is a row here, `handed` included. A dedicated column for one
    of them would mean that adding a `glazed` option later is a module
    upgrade - which is the one failure this design calls non-negotiable.
    """
    _name = 'kitchen.cabinet.type.option'
    _description = "Kitchen Cabinet Type Option"
    _order = 'type_id, sequence, id'

    type_id = fields.Many2one(
        'kitchen.cabinet.type', required=True, ondelete='cascade')
    sequence = fields.Integer(default=10)
    name = fields.Char(required=True)
    code = fields.Char(
        required=True,
        help="The name an expression uses: a row writing opt.shelves needs an "
             "option whose code is shelves.")
    value_type = fields.Selection(
        [('integer', "Number"), ('boolean', "Yes / No")],
        required=True, default='integer')
    default_value = fields.Integer(default=0)
    min_value = fields.Integer(default=0)
    max_value = fields.Integer(default=10)

    _code_unique_per_type = models.Constraint(
        'unique(type_id, code)',
        "That option code is already on this cabinet type. An expression "
        "resolves opt.<code> to one value, so a code appears once.")

    @api.constrains('code', 'default_value', 'min_value', 'max_value')
    def _check_option_rows_still_evaluate(self):
        """Renaming or removing an option breaks the rows that name it.

        Not in the brief, added here: the task's purpose is that a row is
        refused when it is typed, and an option renamed afterwards would
        otherwise leave a row that fails for the first customer instead.
        """
        self.mapped('type_id').part_template_ids._validate_expressions()
        self.mapped('type_id').hardware_template_ids._validate_expressions()

    @api.ondelete(at_uninstall=False)
    def _unlink_except_named_by_a_row(self):
        """An option a row names cannot simply be deleted.

        `@api.constrains` does not fire on unlink, so tidying a type by
        deleting an option left every row saying `opt.<code>` intact - and
        the type then failed to configure in front of the next customer.
        """
        for option in self:
            if not option.code:
                continue
            pattern = re.compile(r'\bopt\.%s\b' % re.escape(option.code))
            cab_type = option.type_id
            expressions = [cab_type.labour_minutes_expr or '']
            for row in cab_type.part_template_ids:
                expressions += [row.qty_expr or '', row.length_expr or '',
                                row.width_expr or '', row.condition_expr or '']
            for row in cab_type.hardware_template_ids:
                expressions += [row.qty_expr or '', row.condition_expr or '']
            named = [text for text in expressions if pattern.search(text)]
            if named:
                raise ValidationError(_(
                    "%(option)s cannot be deleted: %(count)s row(s) of "
                    "%(type)s still work their sizes out from "
                    "opt.%(code)s, and would stop configuring. Change "
                    "those rows first.",
                    option=option.name, count=len(named),
                    type=cab_type.name, code=option.code))
