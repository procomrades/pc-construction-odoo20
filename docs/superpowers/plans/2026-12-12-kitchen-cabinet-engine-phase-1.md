# Kitchen Cabinet Engine — Phase 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A designer opens one screen, enters the cabinets of a kitchen with their widths, heights and depths, and gets a derived panel list, a hardware list, a price in KWD and a customer spec sheet — quoted either on a sale order or on a construction contract's BoQ, and all in Arabic.

**Architecture:** Four new Odoo 20 modules. `pc_kitchen_catalog` holds the single house construction standard and extends `product.template` so a board and an edge band are ordinary stocked products. `pc_kitchen_cabinet` holds cabinet *types* whose panel rows are arithmetic expressions over `W/H/D/T/std/opt`, the `kitchen.run` that groups a kitchen's cabinets, and the configure action that evaluates those expressions into real part records with their rates snapshotted onto them. Two thin join modules — `pc_kitchen_quotation` and `pc_kitchen_billing_link` — attach a run to a sale order line or to a BoQ line; the cabinet knows about neither.

**Tech Stack:** Odoo 20.0+e, Python 3.12, PostgreSQL 16. `odoo.tools.safe_eval`, `odoo.tools.float_compare`, QWeb PDF reports, `TransactionCase`.

**Spec:** [docs/superpowers/specs/2026-12-12-kitchen-cabinet-engine-design.md](../specs/2026-12-12-kitchen-cabinet-engine-design.md) — **§9 is authoritative where it contradicts §6.** It records the four decisions the user made after the design review and the five settled in the write-up.

## Global Constraints

Every task's requirements implicitly include all of these. Values copied verbatim from the spec and the project's `CLAUDE.md`.

- **Database:** `alessa_kitchens`. Not `alessa_contracting` — the manufacturing apps are only on the siblings.
- **Naming:** `pc_<domain>_<concern>`; a module that joins two others is named for the join and depends on both. No client name anywhere but the database name. Models are `kitchen.*`.
- **Security:** `security/ir.access.csv`, header `id,name,model_id,group_id/id,operation,domain`; operations `r` / `cru` / `crud`. `ir.rule` does not exist. **Rows combine permissively** — never put an unrestricted row beside a domain-restricted one for the same model, group and operation.
- **Constraints:** `_name = models.Constraint(sql, message)` as a class attribute. `_sql_constraints` is silently ignored.
- **Views:** zero `attrs=`, zero `states=`, zero `<tree>`. Modifiers are plain Python expressions. An xpath may not select on `string` — put `name=` on every group a later module reaches into. A `<group>` inside a `<search>` takes neither `expand` nor `string`. An inherited view cannot carry `group_ids` on the record; put `groups="..."` on the fields inside. Every embedded x2many list that can exceed 40 rows sets `limit="200"`.
- **Computes:** a non-stored compute must not share its method with stored ones. A stored compute must assign **every** record it is given — a `continue` writes `0.0`.
- **Money:** KWD, rounding `0.001`, **three decimals**. Never compare money with `==`; use `float_compare` / `float_is_zero` with `precision_digits=3`.
- **Measurement:** part dimensions are **integer millimetres**. Areas m², edge banding linear metres, boards stocked in **sheets**. Quantities use `digits='Product Unit'`. A panel size never inherits the currency precision.
- **Freezing:** a confirmed document is never re-valued, and **never by skipping a write**. Rates are snapshotted onto the row that uses them (spec §9.6).
- **Manifest version:** bump on **every** module edit, i18n included. New modules start at `20.0.1.0.0`. Menus load **last** in the `data` list.
- **Rules on the model:** the screen and the refusal read one `_<thing>_blockers()` helper returning plain sentences; raise from the action and render the same list in a banner above the sheet. A guard reading through to another model searches with `sudo()`.
- **Tests:** `@tagged('post_install', '-at_install')`, `TransactionCase`. Tests run as superuser, so a gate guarded by `if self.env.su: return` must be exercised with `with_user()`. Read the test **count**, not just the exit code — a run that starts no tests exits zero. Never grep the log for a bare `ERROR`: a test asserting a constraint logs an `IntegrityError` on its way past.
- **Arabic:** every user-visible string translated to `ar_001`. Shared terms in `setup/i18n/ar_terms.py`. Export every module's `.pot` **together**, never one alone.
- **Seed data:** no ruling-family names. Given-name surnames only.

**The install/test command**, referred to below as *the suite command*:

```bash
cd /Users/loaielbon/Odoo/V20 && ./odoo-20-env/bin/python odoo/odoo-bin \
    -c conf/odoo-dev.conf -d alessa_kitchens -u <module> \
    --test-enable --stop-after-init --no-http --http-port=8299 > /tmp/kt.log 2>&1
grep -E "odoo.tests.result|FAIL: |Error: odoo\.addons" /tmp/kt.log | tail
```

Use `-i` instead of `-u` the first time a module is installed. **Stop the demo servers first** (`STOP_SERVERS=1`), or the upgrade dies with `canceling statement due to lock timeout`.

## Review Focus

Five failure modes the spec implies that no happy path exercises. Each line's test is assigned to the task that owns the code.

1. **An expression divides by a zero option.** `W / opt.doors` on a cabinet configured with `doors = 0` must refuse with a sentence naming the part, not raise `ZeroDivisionError`. → Tasks 3 and 5.
2. **A derived panel is bigger than the sheet it is cut from.** 2400 mm on a 2440 × 1220 board is fine; 2500 is not, and neither is a 1300 mm-wide panel whose grain forbids rotation — which is the case a naive `max/min` comparison gets wrong. → Task 7.
3. **A rate or the standard changes after confirmation.** A manager editing a board's price next month must not re-value a signed quotation, and changing 18 mm to 16 mm must not resize a kitchen already in the shop. → Tasks 6 and 7.
4. **An expression names an option its type does not define.** `opt.drawers` on a wall unit must be refused when the row is saved, naming the missing option. → Task 4.
5. **A run attached to two commercial documents at once.** A run on both a sale order line and a BoQ line would be invoiced twice. → Task 11.

---

### Task 1: `pc_kitchen_catalog` — the construction standard

**Files:**
- Create: `pc_kitchen_catalog/__init__.py`, `__manifest__.py`, `models/__init__.py`, `models/construction_standard.py`
- Create: `pc_kitchen_catalog/security/kitchen_groups.xml`, `security/ir.access.csv`
- Create: `pc_kitchen_catalog/data/construction_standard.xml`
- Create: `pc_kitchen_catalog/views/construction_standard_views.xml`, `views/menus.xml`
- Test: `pc_kitchen_catalog/tests/__init__.py`, `tests/test_construction_standard.py`

**Interfaces:**
- Consumes: nothing.
- Produces: `kitchen.construction.standard` with Float millimetre fields `board_thickness`, `back_thickness`, `back_groove_depth`, `back_groove_setback`, `system_hole_pitch`, `system_hole_offset`, `toe_kick_height`, `toe_kick_setback`, `door_reveal`, `drawer_gap`, `shelf_clearance`, `shelf_depth_setback`, `saw_kerf`; `carcass_method` (Selection `dowel`/`confirmat`/`dado`); `labour_rate` (Monetary, KWD/hour); `overhead_pct` (Float); `default_edge_band_id` (Many2one `product.product`); `active`; `company_id`; `currency_id` (related `company_id.currency_id`). Method `_active_standard(self, company=None) -> recordset`, empty when there is none. Groups `group_kitchen_designer`, `group_kitchen_production`, `group_kitchen_manager` (manager implies both). Seeded record `pc_kitchen_catalog.standard_house_18mm`.

- [ ] **Step 1: Write the failing tests**

```python
@tagged('post_install', '-at_install')
class TestConstructionStandard(TransactionCase):

    def test_seeded_standard_is_the_house_standard(self):
        std = self.env.ref('pc_kitchen_catalog.standard_house_18mm')
        self.assertEqual(std.board_thickness, 18.0)
        self.assertEqual(std.back_thickness, 8.0)
        self.assertEqual(std.system_hole_pitch, 32.0)
        self.assertEqual(std.system_hole_offset, 37.0)
        self.assertEqual(std.toe_kick_height, 100.0)
        self.assertEqual(std.door_reveal, 3.0)
        self.assertEqual(std.carcass_method, 'dowel')

    def test_only_one_active_standard_per_company(self):
        with self.assertRaises(Exception):
            self.env['kitchen.construction.standard'].create({
                'name': 'Second', 'company_id': self.env.company.id})

    def test_a_second_standard_may_exist_when_archived(self):
        second = self.env['kitchen.construction.standard'].create({
            'name': 'Old 16mm', 'active': False,
            'company_id': self.env.company.id})
        self.assertFalse(second.active)

    def test_active_standard_finds_the_seeded_one(self):
        Standard = self.env['kitchen.construction.standard']
        self.assertEqual(Standard._active_standard(),
                         self.env.ref('pc_kitchen_catalog.standard_house_18mm'))

    def test_active_standard_is_empty_when_none_is_active(self):
        self.env.ref('pc_kitchen_catalog.standard_house_18mm').active = False
        self.assertFalse(self.env['kitchen.construction.standard']._active_standard())
```

- [ ] **Step 2: Run the suite command with `-i pc_kitchen_catalog` to verify it fails**

Expected: the module does not exist — install fails.

- [ ] **Step 3: Write the manifest and the model**

Manifest: name `'Kitchen Catalogue (كتالوج المطابخ)'`, version `20.0.1.0.0`, author `'Pro Comrades'`, website `'https://www.procomrades.com'`, category `'Manufacturing'`, license `'LGPL-3'`, `depends = ['pc_kw_base', 'stock']`, `data` in order: groups, access, standard data, standard views, menus.

Uniqueness of the *active* standard cannot be a plain unique index, because `active` is part of it:

```python
_one_active_per_company = models.Constraint(
    'unique(company_id) where (active)',
    "There is already an active construction standard for this company. "
    "Archive it before adding another: an expression has to resolve one "
    "standard without ambiguity.")
```

Give every field a `help` in the shop's own terms — these are the numbers a foreman changes.

- [ ] **Step 4: Write the groups, access rows, seeded standard and views**

Groups under a `Kitchen` category. Access: designer and production `r`, manager `crud`; one row per group.

Seeded record carries the asserted values plus `back_groove_depth` 8.0, `back_groove_setback` 12.0, `toe_kick_setback` 50.0, `drawer_gap` 3.0, `shelf_clearance` 1.0, `shelf_depth_setback` 20.0, `saw_kerf` 4.0, `overhead_pct` 0.0, `labour_rate` 0.0. **Not `noupdate`** — a correction to the house standard should arrive with an upgrade.

Form grouped as *Board & Back*, *Joinery & Holes*, *Fronts & Reveals*, *Rates*, each `<group>` carrying a `name=`. Menu root `Kitchens`, with `Configuration > Construction Standard`.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `5 tests`, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_catalog
git commit -m "feat(kitchen): the house construction standard, one active per company"
```

---

### Task 2: `pc_kitchen_catalog` — a board and an edge band are products

**Files:**
- Create: `pc_kitchen_catalog/models/product_template.py`, `views/product_views.xml`
- Modify: `pc_kitchen_catalog/__manifest__.py`, `models/__init__.py`
- Test: `pc_kitchen_catalog/tests/test_board_product.py`

**Interfaces:**
- Consumes: Task 1's module.
- Produces: on `product.template` — `kitchen_material_type` (Selection `board`/`edge_band`, nullable), `kitchen_sheet_length`, `kitchen_sheet_width` (Float, mm), `kitchen_board_thickness` (Float, mm), `kitchen_has_grain` (Boolean), `kitchen_sheet_area_m2` (Float, stored compute), `kitchen_rate_per_m2` (Monetary, stored compute), `kitchen_rate_per_m` (Monetary, stored compute). Helper `_kitchen_fits(self, length_mm, width_mm, grain) -> bool` — **lives here, on the product, because the board owns its own sheet size**; Task 7's blocker and any later nesting read this one function.

Why `product.template` rather than a parallel `kitchen.board` model (spec §9.7): a board is bought, stocked in **sheets** and consumed, so it must be a product for phase 2's manufacturing orders to work at all, and a second catalogue would mean two places to maintain one price.

- [ ] **Step 1: Write the failing tests**

```python
def test_rate_per_m2_derives_from_the_sheet_price(self):
    board = self._board(price=12.300, length=2440.0, width=1220.0)
    # 2.9768 m2 per sheet -> 12.300 / 2.9768 = 4.132 KWD/m2
    self.assertEqual(float_compare(board.kitchen_rate_per_m2, 4.132,
                                   precision_digits=3), 0)

def test_rate_is_zero_when_the_sheet_has_no_area(self):
    board = self._board(price=12.300, length=0.0, width=0.0, skip_check=True)
    self.assertTrue(float_is_zero(board.kitchen_rate_per_m2, precision_digits=3))

def test_a_board_must_carry_a_sheet_size(self):
    with self.assertRaises(ValidationError):
        self._board(price=12.300, length=0.0, width=1220.0)

def test_an_edge_band_needs_no_sheet_size(self):
    band = self._edge_band(price=0.450)
    self.assertEqual(float_compare(band.kitchen_rate_per_m, 0.450,
                                   precision_digits=3), 0)

def test_a_panel_within_the_sheet_fits(self):
    board = self._board(price=12.300, length=2440.0, width=1220.0)
    self.assertTrue(board._kitchen_fits(2400, 600, 'length'))

def test_a_panel_longer_than_the_sheet_does_not_fit(self):
    board = self._board(price=12.300, length=2440.0, width=1220.0)
    self.assertFalse(board._kitchen_fits(2500, 600, 'length'))

def test_a_grainless_panel_may_be_rotated_to_fit(self):
    board = self._board(price=12.300, length=2440.0, width=1220.0)
    self.assertTrue(board._kitchen_fits(1300, 600, 'none'))

def test_a_grain_locked_panel_may_not_be_rotated(self):
    board = self._board(price=12.300, length=2440.0, width=1220.0)
    self.assertFalse(board._kitchen_fits(600, 1300, 'length'))
```

- [ ] **Step 2: Run the suite command with `-u pc_kitchen_catalog` to verify they fail**

Expected: FAIL — `kitchen_rate_per_m2` does not exist.

- [ ] **Step 3: Implement the product extension**

`kitchen_sheet_area_m2` is a stored compute on the two sheet dimensions. `kitchen_rate_per_m2` is a stored compute on `standard_price` and that area, returning zero when the area is zero. `kitchen_rate_per_m` is `standard_price` for an edge band, zero otherwise. Each must assign **every** record in `self`; do not share a method between a stored and a non-stored compute.

A `@api.constrains` refuses a `board` with either sheet dimension at zero, saying a sheet size is what the oversize check and the yield estimate are measured against.

`_kitchen_fits` returns true when `length_mm <= sheet_length and width_mm <= sheet_width`, or — **only when `grain == 'none'`** — when the swapped pair fits.

- [ ] **Step 4: Write the product view inheritance**

A *Kitchen Material* page, `invisible="not kitchen_material_type"`. Sheet fields `invisible="kitchen_material_type != 'board'"`. Modifiers as plain Python; `groups="pc_kitchen_catalog.group_kitchen_manager"` on the fields, never `group_ids` on the record.

- [ ] **Step 5: Seed the materials the twelve cabinet types are built from**

Create `pc_kitchen_catalog/data/materials.xml` and add it to the manifest, after the construction standard and before the views. Spec §6.7 asks for this, and Task 8's seeded cabinet types cannot reference a board that does not exist.

- Two boards: `board_mfc_18_white` and `board_mfc_18_oak`, 2440 × 1220 × 18 mm, `kitchen_has_grain` true on the oak and false on the white, `standard_price` 0.0 — the price is the customer's to enter, and a seeded price that looks real is worse than an obvious zero.
- One back board: `board_hdf_8_white`, 2440 × 1220 × 8 mm, no grain.
- Two edge bands: `edge_abs_08_white`, `edge_abs_08_oak`, stocked in metres.
- Five hardware products: `hw_hinge`, `hw_runner`, `hw_handle`, `hw_leg`, `hw_shelf_pin` — plain consumable products, no kitchen fields.

Point the seeded construction standard's `default_edge_band_id` at `edge_abs_08_white`. Not `noupdate`.

Add one test to `test_board_product.py`:

```python
def test_the_seeded_materials_are_usable_as_boards(self):
    board = self.env.ref('pc_kitchen_catalog.board_mfc_18_white')
    self.assertEqual(board.kitchen_material_type, 'board')
    self.assertEqual(float_compare(board.kitchen_sheet_area_m2, 2.9768,
                                   precision_digits=4), 0)
    self.assertTrue(self.env.ref(
        'pc_kitchen_catalog.board_mfc_18_oak').kitchen_has_grain)
```

- [ ] **Step 6: Run the suite command to verify the tests pass**

Expected: `14 tests` across the module, 0 failed.

- [ ] **Step 7: Commit**

```bash
git add pc_kitchen_catalog
git commit -m "feat(kitchen): boards and edge bands as products, with the house materials seeded"
```

---

### Task 3: `pc_kitchen_cabinet` — the expression evaluator

**Files:**
- Create: `pc_kitchen_cabinet/__init__.py`, `__manifest__.py`, `models/__init__.py`, `models/expression.py`
- Test: `pc_kitchen_cabinet/tests/__init__.py`, `tests/test_expression.py`

**Interfaces:**
- Consumes: `pc_kitchen_catalog`.
- Produces: two module-level functions in `models/expression.py`, **not model methods**, so they are unit-testable without a record:

```python
def build_namespace(standard, width, height, depth, options) -> dict
def evaluate(expression, namespace, label) -> float
```

`build_namespace` returns exactly `W`, `H`, `D` (floats, mm), `T` (`standard.board_thickness`), `std` (the standard recordset), `opt` (an object whose `__getattr__` raises `KeyError(name)` for an option the type does not define), and the builtins `min`, `max`, `round`, `int`, `float`, `abs` — and nothing else. `evaluate` runs the expression through `odoo.tools.safe_eval` against that namespace and returns a float; it raises `ValidationError` naming `label`, the expression text and the original message when the expression raises, or returns a non-number, NaN or infinity. **Division by zero and an unknown option both arrive here as the expression raising, and both must leave as a sentence** — Review Focus 1 and 4.

This is the only file in the plan with no Odoo record behaviour, so it carries the heaviest coverage.

- [ ] **Step 1: Write the failing tests**

```python
def test_arithmetic_over_the_cabinet_dimensions(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'shelves': 1})
    self.assertEqual(evaluate('W - 2*T', ns, 'Bottom'), 564.0)
    self.assertEqual(evaluate('H', ns, 'Side'), 720.0)
    self.assertEqual(evaluate('opt.shelves', ns, 'Shelf'), 1.0)

def test_the_standard_is_readable_by_name(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
    self.assertEqual(evaluate('H - std.toe_kick_height', ns, 'Side'), 620.0)

def test_division_by_a_zero_option_is_a_sentence_not_a_traceback(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'doors': 0})
    with self.assertRaises(ValidationError) as caught:
        evaluate('W / opt.doors', ns, 'Door')
    self.assertIn('Door', str(caught.exception))

def test_an_option_the_type_does_not_define_is_a_sentence_naming_it(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {'shelves': 1})
    with self.assertRaises(ValidationError) as caught:
        evaluate('opt.drawers', ns, 'Drawer front')
    self.assertIn('drawers', str(caught.exception))

def test_a_non_numeric_result_is_refused(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
    with self.assertRaises(ValidationError):
        evaluate('"600"', ns, 'Side')

def test_the_namespace_hides_everything_else(self):
    ns = build_namespace(self.std, 600.0, 720.0, 560.0, {})
    for forbidden in ('__import__("os")', 'self', 'env', 'open("/etc/passwd")'):
        with self.assertRaises(ValidationError):
            evaluate(forbidden, ns, 'Side')

def test_conditional_and_rounding_expressions(self):
    ns = build_namespace(self.std, 900.0, 2100.0, 560.0, {'doors': 2})
    self.assertEqual(evaluate('2 if H <= 900 else 3', ns, 'Hinge'), 3.0)
    self.assertEqual(
        evaluate('round((W - 3*std.door_reveal) / opt.doors)', ns, 'Door'), 446.0)
```

- [ ] **Step 2: Run the suite command with `-i pc_kitchen_cabinet` to verify they fail**

Expected: FAIL — `build_namespace` is not importable.

- [ ] **Step 3: Implement `build_namespace` and `evaluate`**

`safe_eval(expression, namespace, nocopy=True)`. Catch `Exception` around the call and re-raise as `ValidationError` carrying all three pieces — a foreman debugging his own expression needs the label, the text and the reason.

- [ ] **Step 4: Run the suite command to verify the tests pass**

Expected: `7 tests`, 0 failed.

- [ ] **Step 5: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): a safe arithmetic evaluator for parametric part rows"
```

---

### Task 4: The cabinet type, its options, its rows, and its product

**Files:**
- Create: `pc_kitchen_cabinet/models/cabinet_type.py`, `cabinet_type_option.py`, `cabinet_type_part.py`, `cabinet_type_hardware.py`
- Create: `pc_kitchen_cabinet/security/ir.access.csv`, `views/cabinet_type_views.xml`, `views/menus.xml`
- Modify: `pc_kitchen_cabinet/__manifest__.py`, `models/__init__.py`
- Test: `pc_kitchen_cabinet/tests/test_cabinet_type.py`

**Interfaces:**
- Consumes: Task 3's `evaluate` and `build_namespace`.
- Produces:
  - `kitchen.cabinet.type`: `name`, `code` (unique), `category` (Selection `base`/`wall`/`tall`/`corner`/`drawer_bank`/`filler`/`open`), `standard_id`, `default_width`/`_height`/`_depth`, `min_width`/`max_width` and the same for height and depth (Float, mm), `labour_minutes_expr` (Char), `margin_pct` (Float), `option_ids`, `part_template_ids`, `hardware_template_ids`, `product_tmpl_id` (Many2one `product.template`, readonly), `image_1920`, `active`. Methods `_test_dimension_sets(self) -> list[tuple]` returning the minimum, default and maximum triples, and `_option_defaults(self) -> dict` mapping option code to default value.
  - `kitchen.cabinet.type.option`: `type_id`, `name`, `code`, `value_type` (Selection `integer`/`boolean`), `default_value` (Integer), `min_value`, `max_value`. `code` unique per type.
  - `kitchen.cabinet.type.part`: `type_id`, `sequence`, `name`, `role` (Selection `side`/`top`/`bottom`/`shelf`/`back`/`door`/`drawer_front`/`drawer_box`/`rail`/`toe_kick`/`filler`), `board_role` (Selection `carcass`/`front`/`back`/`custom`), `board_id`, `qty_expr`, `length_expr`, `width_expr`, `condition_expr`, `grain` (Selection `length`/`width`/`none`), `edge_l1_id`, `edge_l2_id`, `edge_w1_id`, `edge_w2_id` (Many2one `product.product`), `drilling_pattern` (Char).
  - `kitchen.cabinet.type.hardware`: `type_id`, `sequence`, `product_id`, `qty_expr`, `condition_expr`.

**Two things this task exists for.**

*Validation.* An `@api.constrains` on every `*_expr` of both child models evaluates it against all three dimension sets from `_test_dimension_sets()` with the type's option defaults, and refuses the save when it raises, or when a length or width comes out zero, negative or non-numeric. A typo becomes a validation error the moment it is typed, not a crash in front of a customer. **A quantity of zero is legitimate** — a part that does not occur at this configuration — but a zero length or width is not; the two are tested separately for that reason.

*The product.* Spec §9.5: **each type owns one `product.template`**, storable and manufactured, created in `create()` and renamed in `write()` alongside the type. A sale line needs a product for its income account, tax and UoM, and phase 2's `mrp.production` requires a `product_id` even with no BoM. Twelve products, not twelve thousand.

- [ ] **Step 1: Write the failing tests**

```python
def test_a_part_row_is_validated_against_min_default_and_max(self):
    # positive at the default height, negative at the minimum
    with self.assertRaises(ValidationError) as caught:
        self._part(self.base_type, name='Side', length_expr='H - 2000',
                   width_expr='D')
    self.assertIn('Side', str(caught.exception))

def test_an_expression_naming_an_undefined_option_is_refused(self):
    wall = self._type('wall', options=['shelves'])
    with self.assertRaises(ValidationError) as caught:
        self._part(wall, qty_expr='opt.drawers', length_expr='H', width_expr='D')
    self.assertIn('drawers', str(caught.exception))          # Review Focus 4

def test_a_zero_quantity_expression_is_allowed(self):
    part = self._part(self.base_type, qty_expr='0', length_expr='W',
                      width_expr='D')
    self.assertTrue(part.id)

def test_a_zero_length_expression_is_refused(self):
    with self.assertRaises(ValidationError):
        self._part(self.base_type, length_expr='W - W', width_expr='D')

def test_a_hardware_row_is_validated_too(self):
    with self.assertRaises(ValidationError):
        self._hardware(self.base_type, qty_expr='opt.nonexistent')

def test_a_type_gets_its_own_product_on_create(self):
    self.assertTrue(self.base_type.product_tmpl_id)
    self.assertEqual(self.base_type.product_tmpl_id.name, self.base_type.name)
    self.assertEqual(self.base_type.product_tmpl_id.type, 'consu')
    self.assertTrue(self.base_type.product_tmpl_id.is_storable)

def test_renaming_a_type_renames_its_product(self):
    self.base_type.name = 'Base Unit, One Door'
    self.assertEqual(self.base_type.product_tmpl_id.name,
                     'Base Unit, One Door')

def test_code_is_unique(self):
    with self.assertRaises(Exception):
        self._type('base', code=self.base_type.code)

def test_option_code_is_unique_within_a_type(self):
    with self.assertRaises(Exception):
        self._option(self.base_type, code='shelves')

def test_test_dimension_sets_returns_min_default_max(self):
    self.assertEqual(len(self.base_type._test_dimension_sets()), 3)
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — `kitchen.cabinet.type` does not exist.

- [ ] **Step 3: Implement the four models**

`_order = 'category, name'` on the type; `sequence, id` on the children. Uniqueness through `models.Constraint`. The validator lives on the child models, calls Task 3's `evaluate` once per expression per dimension set, and reports the **first** failure with the row's `name`, the expression and which dimension set broke it.

The product is created with `type='consu'`, `is_storable=True`, `purchase_ok=False`, `sale_ok=True`, the type's own UoM (units), and a route that allows manufacturing. Confirm the v20 field names for storability before writing this — `type`/`is_storable` changed across recent versions and a guess here fails at install.

- [ ] **Step 4: Write the views and access rows**

Type form: header `code`, `category`; a *Dimensions* group (default/min/max); notebook pages *Panels*, *Hardware*, *Options*, each an embedded editable list with **`limit="200"`** — a tall larder exceeds 40 rows. Expression fields in the order `qty_expr`, `length_expr`, `width_expr`, `condition_expr`, each with a `help` naming the namespace: `W, H, D, T, std, opt`. A `<search>` view with a **bare** `<group>` around the `group_by` filters. Every `<group>` carries `name=`.

Access: designer `r` on all four; manager `crud`. Menu `Kitchens > Configuration > Cabinet Types`, loaded last.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `17 tests` across the module, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): cabinet types with validated expressions and a product each"
```

---

### Task 5: The run, the configured cabinet, and the rate snapshot

**Files:**
- Create: `pc_kitchen_cabinet/models/run.py`, `cabinet.py`, `cabinet_option_value.py`, `cabinet_part.py`, `cabinet_hardware.py`
- Create: `pc_kitchen_cabinet/views/run_views.xml`, `views/cabinet_views.xml`
- Modify: `pc_kitchen_cabinet/__manifest__.py`, `models/__init__.py`, `security/ir.access.csv`, `views/menus.xml`
- Test: `pc_kitchen_cabinet/tests/test_cabinet_configure.py`

**Interfaces:**
- Consumes: Task 4's models, Task 3's evaluator, Task 2's rates.
- Produces:
  - `kitchen.run`: `name`, `reference` (Char, from a sequence), `partner_id`, `standard_id`, `cabinet_ids`, `project_id` (Many2one `project.project`), `margin_pct`, `state` (Selection `draft`/`configured`/`confirmed`/`produced`), `company_id`, `currency_id`, and the rolled-up `material_cost`, `labour_cost`, `price_total` (stored, Task 7 fills them). Method `action_configure_all(self)` configuring every draft cabinet.
  - `kitchen.cabinet`: `run_id` (required, `ondelete='cascade'`), `sequence`, `name` (compute display), `type_id` (required), `standard_id`, `width`, `height`, `depth` (Float, mm, required), `carcass_board_id`, `front_board_id`, `back_board_id`, `edge_band_id`, `option_value_ids`, `position_label`, `quantity` (Float, `digits='Product Unit'`, default 1), `part_ids`, `hardware_ids`, `labour_rate_snapshot` (Monetary), `state`. Method `action_configure(self) -> True`.
  - `kitchen.cabinet.option.value`: `cabinet_id`, `option_id`, `value` (Integer). **All options live here, `handed` included** — spec §9.4.
  - `kitchen.cabinet.part`: `cabinet_id`, `sequence`, `name`, `role`, `board_id`, `qty` (Float), `length_mm` (Integer), `width_mm` (Integer), `grain`, the four edge Many2ones, `drilling_pattern`, `area_m2` (Float, stored), `edge_m` (Float, stored), **`rate_per_m2` (Monetary, snapshot)**, **`edge_rate_per_m` (Monetary, snapshot)**, `label_code` (Char).
  - `kitchen.cabinet.hardware`: `cabinet_id`, `product_id`, `qty` (Float), **`unit_cost` (Monetary, snapshot)**.

**Three decisions this task carries.**

*Parts are real records written by an action, not a compute* — the spec's freezing rule. Once confirmed the part records **are** the document. A stored compute that skips confirmed records writes `0.0` instead, and the frozen figure silently becomes zero.

*`length_mm` and `width_mm` are integers.* A panel is cut to the millimetre; a float millimetre prints as `563.9999`.

*Rates are snapshotted at configure time* — spec §9.6. `rate_per_m2`, `edge_rate_per_m`, `unit_cost` and `labour_rate_snapshot` are **written**, never computed from the product. This is what stops a manager's price edit next month from re-valuing a signed quotation.

- [ ] **Step 1: Write the failing tests**

```python
def test_configuring_a_base_unit_derives_its_panels(self):
    cab = self._cabinet(self.base_1door, width=600, height=720, depth=560)
    cab.action_configure()
    sides = cab.part_ids.filtered(lambda p: p.role == 'side')
    self.assertEqual(sides.qty, 2.0)
    self.assertEqual(sides.length_mm, 620)        # H - toe_kick_height
    self.assertEqual(sides.width_mm, 560)
    self.assertEqual(cab.part_ids.filtered(
        lambda p: p.role == 'bottom').length_mm, 564)     # W - 2*T
    self.assertEqual(cab.state, 'configured')

def test_a_conditional_part_is_absent_when_its_condition_is_false(self):
    cab = self._cabinet(self.base_1door, options={'has_back': 0})
    cab.action_configure()
    self.assertFalse(cab.part_ids.filtered(lambda p: p.role == 'back'))

def test_reconfiguring_a_draft_replaces_its_parts(self):
    cab = self._cabinet(self.base_1door, width=600)
    cab.action_configure()
    first = len(cab.part_ids)
    cab.width = 900
    cab.action_configure()
    self.assertEqual(len(cab.part_ids), first)
    self.assertEqual(cab.part_ids.filtered(
        lambda p: p.role == 'bottom').length_mm, 864)

def test_a_zero_option_that_divides_is_refused_with_the_part_named(self):
    cab = self._cabinet(self.base_1door, options={'doors': 0})
    with self.assertRaises(ValidationError) as caught:
        cab.action_configure()
    self.assertIn('Door', str(caught.exception))          # Review Focus 1

def test_hardware_scales_with_the_configuration(self):
    cab = self._cabinet(self.base_1door, height=2100, options={'doors': 1})
    cab.action_configure()
    self.assertEqual(cab.hardware_ids.filtered(
        lambda h: h.product_id == self.hinge).qty, 3.0)   # 2 if H<=900 else 3

def test_handed_is_an_option_not_a_column(self):
    self.assertFalse('handed' in self.env['kitchen.cabinet']._fields)

def test_configuring_snapshots_the_board_rate_onto_each_part(self):
    cab = self._cabinet(self.base_1door)
    cab.action_configure()
    part = cab.part_ids[0]
    self.assertEqual(float_compare(part.rate_per_m2,
                                   part.board_id.kitchen_rate_per_m2,
                                   precision_digits=3), 0)

def test_the_snapshot_does_not_follow_a_later_price_change(self):
    cab = self._cabinet(self.base_1door)
    cab.action_configure()
    before = cab.part_ids[0].rate_per_m2
    self.carcass.standard_price = self.carcass.standard_price * 2
    cab.part_ids.invalidate_recordset()
    self.assertEqual(float_compare(cab.part_ids[0].rate_per_m2, before,
                                   precision_digits=3), 0)   # Review Focus 3

def test_area_and_edge_length_are_derived_per_part(self):
    cab = self._cabinet(self.base_1door, width=600, height=720, depth=560)
    cab.action_configure()
    bottom = cab.part_ids.filtered(lambda p: p.role == 'bottom')
    self.assertEqual(float_compare(bottom.area_m2, 0.3046,
                                   precision_digits=4), 0)

def test_every_part_gets_a_unique_label_code(self):
    cab = self._cabinet(self.base_1door)
    cab.action_configure()
    self.assertEqual(len(set(cab.part_ids.mapped('label_code'))),
                     len(cab.part_ids))

def test_a_run_configures_all_its_draft_cabinets(self):
    run = self._run(cabinets=3)
    run.action_configure_all()
    self.assertTrue(all(c.state == 'configured' for c in run.cabinet_ids))
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — `kitchen.run` does not exist.

- [ ] **Step 3: Implement the five models and `action_configure`**

`action_configure` builds the namespace once per cabinet from its own option values, then per part template: evaluate `condition_expr` (empty or truthy means the part occurs), then `qty_expr`, `length_expr`, `width_expr`; skip a row whose quantity rounds to zero; resolve `board_role` to the cabinet's chosen board; round length and width to integer millimetres; copy grain, the four edges and the drilling pattern; **snapshot the board's `kitchen_rate_per_m2`, the band's `kitchen_rate_per_m` and each hardware product's `standard_price` onto the row**, and the standard's `labour_rate` onto the cabinet. `label_code` is the run's reference plus the cabinet's sequence plus the part's sequence, zero-padded.

`area_m2` and `edge_m` are stored computes on the part, each assigning every record. `edge_m` sums only banded edges: `l1`/`l2` contribute `length_mm`, `w1`/`w2` contribute `width_mm`, divided by 1000, times `qty`.

- [ ] **Step 4: Write the run and cabinet views, and the sequence**

Run form: header with `state` and a **Configure All** button; `partner_id`, `project_id`, `reference`; an embedded editable list of cabinets carrying `sequence` (handle), `type_id`, `width`, `height`, `depth`, materials, `quantity`, `position_label` and `price_unit`, with `limit="200"`. **This list is the configurator** — it is the screen the designer spends the day in, so put the dimension columns first and keep them editable inline.

Cabinet form (opened from the list): notebook pages *Panels* and *Hardware*, both `limit="200"`; dimensions and materials `readonly="state in ('confirmed', 'produced', 'superseded')"`.

An `ir.sequence` for the run reference. Menu `Kitchens > Kitchen Runs`, loaded last.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `28 tests` across the module, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): a kitchen run, configured cabinets, and rates frozen onto the parts"
```

---

### Task 6: Blockers, confirmation, the project, and revisions

**Files:**
- Modify: `pc_kitchen_cabinet/models/cabinet.py`, `models/run.py`, `views/cabinet_views.xml`, `views/run_views.xml`, `__manifest__.py`
- Test: `pc_kitchen_cabinet/tests/test_cabinet_blockers.py`, `tests/test_cabinet_revision.py`

**Interfaces:**
- Consumes: Task 5's models.
- Produces: on `kitchen.cabinet` — `_configure_blockers(self) -> list[str]`, `_reconfigure_blockers(self) -> list[str]`, `blocker_html` (**non-stored** Html compute, its own method), `revision` (Integer, default 1), `supersedes_id` and `superseded_by_id` (Many2one `kitchen.cabinet`), `state` gains `superseded`, and `action_revise(self) -> recordset` returning the new revision. On `kitchen.run` — `_confirm_blockers(self) -> list[str]`, `action_confirm(self)` which confirms the cabinets and **creates or links the run's `project.project`** (spec §9.8), and `blocker_html`.

`action_configure` raises `UserError` with the joined blockers when `_configure_blockers()` is non-empty. The screen and the refusal read **one** helper, and the banner shows the same sentences the button would raise, so the reason is read before the button is pressed rather than after.

**Revisions** are spec §9.3: `action_revise` copies the confirmed cabinet, sets `revision + 1`, links both ways, and marks the original `superseded`. The original keeps its parts and its snapshots, so what was priced and what the shop cut stay visible for ever.

- [ ] **Step 1: Write the failing tests**

```python
# test_cabinet_blockers.py
def test_configuring_without_an_active_standard_is_refused(self):
    self.env.ref('pc_kitchen_catalog.standard_house_18mm').active = False
    with self.assertRaises(UserError) as caught:
        self._cabinet(self.base_1door).action_configure()
    self.assertIn('construction standard', str(caught.exception).lower())

def test_a_width_outside_the_types_bounds_is_refused(self):
    cab = self._cabinet(self.base_1door, width=2000)      # max_width 1200
    self.assertTrue(any('width' in s.lower() for s in cab._configure_blockers()))

def test_a_missing_carcass_board_is_refused(self):
    self.assertTrue(self._cabinet(self.base_1door,
                                  carcass_board=False)._configure_blockers())

def test_an_option_outside_its_own_bounds_is_refused(self):
    cab = self._cabinet(self.base_1door, options={'shelves': 99})
    self.assertTrue(any('shelves' in s for s in cab._configure_blockers()))

def test_the_banner_says_what_the_button_would_say(self):
    cab = self._cabinet(self.base_1door, width=2000)
    for sentence in cab._configure_blockers():
        self.assertIn(sentence, cab.blocker_html or '')

def test_confirming_a_run_creates_its_project(self):
    run = self._run(cabinets=2)
    run.action_configure_all()
    run.action_confirm()
    self.assertTrue(run.project_id)                       # spec 9.8

def test_a_confirmed_cabinet_keeps_its_parts_when_the_standard_changes(self):
    cab = self._cabinet(self.base_1door, width=600, height=720)
    cab.action_configure()
    cab.run_id.action_confirm()
    before = cab.part_ids.filtered(lambda p: p.role == 'bottom').length_mm
    self.env.ref('pc_kitchen_catalog.standard_house_18mm').board_thickness = 16.0
    cab.invalidate_recordset()
    self.assertEqual(cab.part_ids.filtered(
        lambda p: p.role == 'bottom').length_mm, before)  # Review Focus 3

# test_cabinet_revision.py
def test_a_confirmed_cabinet_cannot_be_reconfigured(self):
    cab = self._confirmed_cabinet()
    with self.assertRaises(UserError):
        cab.action_configure()

def test_revising_supersedes_the_original_and_keeps_it(self):
    cab = self._confirmed_cabinet(width=600)
    new = cab.action_revise()
    self.assertEqual(cab.state, 'superseded')
    self.assertEqual(cab.superseded_by_id, new)
    self.assertEqual(new.supersedes_id, cab)
    self.assertEqual(new.revision, 2)
    self.assertEqual(new.state, 'draft')

def test_the_superseded_cabinet_keeps_its_parts_and_its_rates(self):
    cab = self._confirmed_cabinet(width=600)
    before = cab.part_ids.filtered(lambda p: p.role == 'bottom').length_mm
    new = cab.action_revise()
    new.width = 550
    new.action_configure()
    self.assertEqual(cab.part_ids.filtered(
        lambda p: p.role == 'bottom').length_mm, before)
    self.assertEqual(new.part_ids.filtered(
        lambda p: p.role == 'bottom').length_mm, 514)

def test_a_superseded_cabinet_cannot_be_revised_twice(self):
    cab = self._confirmed_cabinet()
    cab.action_revise()
    with self.assertRaises(UserError):
        cab.action_revise()

def test_a_draft_cabinet_cannot_be_revised(self):
    with self.assertRaises(UserError):
        self._cabinet(self.base_1door).action_revise()
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — `_configure_blockers` is not defined.

- [ ] **Step 3: Implement the blockers, confirmation, the project and revisions**

Each blocker is a plain sentence naming the thing and what to do: no active standard for the company; a dimension outside the type's bounds, naming the dimension and the bound; no board chosen for a `board_role` the type's panels use; an option value outside its own min/max, naming the option. `_reconfigure_blockers()` returns one sentence when `state` is not `draft` or `configured`, and points at *Revise*.

`blocker_html` is **non-stored** and must not share its method with any stored compute.

`action_confirm` on the run creates a `project.project` named for the run when `project_id` is empty, then sets every cabinet to `confirmed`. Do **not** write `project_id` onto any analytic line here — `hr_timesheet` treats an analytic line carrying a project as a timesheet and refuses one without an employee. The project is the run's, and phase 3 carries cost through the analytic distribution.

`action_revise` refuses anything but a `confirmed` cabinet with no `superseded_by_id`. Copy with `copy()`, then reset `state`, `revision`, the links, and clear the copied parts so the new revision is reconfigured from scratch.

- [ ] **Step 4: Render the banner and the Revise button**

A `<div class="alert alert-warning" role="alert" invisible="not blocker_html">` above both sheets, with `<field name="blocker_html" widget="html" readonly="1" nolabel="1"/>`. A **Revise** button `invisible="state != 'confirmed' or superseded_by_id"`, and a smart button to the superseding revision.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `40 tests` across the module, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): blockers, run confirmation with its project, and cabinet revisions"
```

---

### Task 7: Cost from the snapshots, and the oversize check

**Files:**
- Modify: `pc_kitchen_cabinet/models/cabinet.py`, `models/cabinet_part.py`, `models/run.py`, `views/cabinet_views.xml`, `views/run_views.xml`, `__manifest__.py`
- Test: `pc_kitchen_cabinet/tests/test_cabinet_cost.py`

**Interfaces:**
- Consumes: Task 5's snapshots, Task 2's `_kitchen_fits`, Task 1's `labour_rate` and `overhead_pct`.
- Produces: on `kitchen.cabinet`, stored Monetary `material_cost`, `edge_cost`, `hardware_cost`, `labour_cost`, `overhead_amount`, `cost_total`, `price_unit`, `price_subtotal`, and stored Float `panel_area_m2`, `edge_length_m`, `labour_minutes`. On `kitchen.run`, the same figures rolled up. Adds to `_configure_blockers()` one sentence per panel its board cannot cut.

```
material = Σ(part.area_m2 × part.rate_per_m2)          ← the snapshot, not the product
edge     = Σ(part.edge_m  × part.edge_rate_per_m)      ← the snapshot
hardware = Σ(hw.qty × hw.unit_cost)                    ← the snapshot
labour   = labour_minutes / 60 × labour_rate_snapshot
overhead = (material + edge + hardware + labour) × standard.overhead_pct
price_unit = cost_total × (1 + margin_pct)
price_subtotal = price_unit × quantity
```

All KWD at three decimals; every money assertion uses `float_compare(..., precision_digits=3)` — Review Focus 5. The margin comes from the run when set, else the type.

The oversize check reads **Task 2's `_kitchen_fits`**, so the blocker and any later nesting share one rotation rule. Review Focus 2.

- [ ] **Step 1: Write the failing tests**

```python
def test_material_cost_uses_the_snapshotted_rate(self):
    cab = self._configured(width=600, height=720, depth=560)
    expected = sum(p.area_m2 * p.rate_per_m2 for p in cab.part_ids)
    self.assertEqual(float_compare(cab.material_cost, expected,
                                   precision_digits=3), 0)

def test_cost_does_not_move_when_the_board_price_changes(self):
    cab = self._configured()
    before = cab.material_cost
    self.carcass.standard_price = self.carcass.standard_price * 3
    cab.invalidate_recordset()
    self.assertEqual(float_compare(cab.material_cost, before,
                                   precision_digits=3), 0)   # Review Focus 3

def test_labour_cost_comes_from_the_minute_expression_and_the_snapshot(self):
    cab = self._configured()
    self.assertEqual(float_compare(
        cab.labour_cost,
        cab.labour_minutes / 60.0 * cab.labour_rate_snapshot,
        precision_digits=3), 0)

def test_price_carries_the_margin(self):
    self.base_1door.margin_pct = 0.25
    cab = self._configured()
    self.assertEqual(float_compare(cab.price_unit, cab.cost_total * 1.25,
                                   precision_digits=3), 0)

def test_the_run_rolls_up_its_cabinets(self):
    run = self._configured_run(cabinets=3)
    self.assertEqual(float_compare(
        run.price_total, sum(run.cabinet_ids.mapped('price_subtotal')),
        precision_digits=3), 0)

def test_a_panel_taller_than_its_sheet_is_refused(self):
    cab = self._cabinet(self._type('tall', max_height=2600.0), height=2500)
    self.assertTrue(any('2500' in s for s in cab._configure_blockers()))

def test_a_panel_that_only_fits_rotated_is_allowed_without_grain(self):
    cab = self._cabinet(self.no_grain_type, width=1300, depth=600)
    self.assertFalse(cab._configure_blockers())

def test_the_same_panel_is_refused_when_its_grain_forbids_rotation(self):
    cab = self._cabinet(self.grain_type, width=1300, depth=600)
    self.assertTrue(cab._configure_blockers())             # Review Focus 2

def test_a_board_with_no_price_gives_a_zero_cost_not_a_crash(self):
    self.carcass.standard_price = 0.0
    cab = self._configured()
    self.assertTrue(float_is_zero(cab.material_cost, precision_digits=3))
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — `material_cost` does not exist.

- [ ] **Step 3: Implement the build-up and the fit check**

One stored compute per group of fields sharing dependencies, each assigning every record in `self`. `labour_minutes` comes from `evaluate(type.labour_minutes_expr, ...)`, zero when the expression is empty. The oversize blocker iterates the part templates at the cabinet's own dimensions — it has to run **before** configure, so it evaluates the expressions itself rather than reading `part_ids`.

- [ ] **Step 4: Show the figures**

A right-hand group on the cabinet form: area, edge metres, the cost lines, `price_unit`. The cost lines carry `groups="pc_kitchen_catalog.group_kitchen_manager"` **on the fields** — a designer sees the price, not the build-up. The run form totals `price_total` in its footer.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `49 tests` across the module, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): KWD cost from the frozen rates, and refuse a panel its sheet cannot cut"
```

---

### Task 8: The twelve seeded cabinet types

**Files:**
- Create: `pc_kitchen_cabinet/data/cabinet_types.xml`
- Modify: `pc_kitchen_cabinet/__manifest__.py`
- Test: `pc_kitchen_cabinet/tests/test_seeded_types.py`

**Interfaces:**
- Consumes: everything above.
- Produces: twelve `kitchen.cabinet.type` records with their option, panel and hardware rows, XML ids `pc_kitchen_cabinet.type_<code>`: `base_1door`, `base_2door`, `base_drawer_3`, `base_drawer_4`, `base_sink`, `base_corner`, `wall_1door`, `wall_2door`, `wall_open`, `tall_larder`, `tall_oven`, `filler`.

This data **is** the written-down house standard, and it is the fixture everything else is tested against. It is also the task most likely to be wrong in a way tests catch, which is why the test iterates every type at every extreme rather than sampling.

- [ ] **Step 1: Write the failing tests**

```python
def test_every_seeded_type_configures_at_min_default_and_max(self):
    types = self.env['kitchen.cabinet.type'].search([])
    self.assertEqual(len(types), 12)
    for cab_type in types:
        for width, height, depth in cab_type._test_dimension_sets():
            with self.subTest(type=cab_type.code, w=width, h=height, d=depth):
                cab = self._cabinet(cab_type, width=width, height=height,
                                    depth=depth)
                self.assertFalse(cab._configure_blockers())
                cab.action_configure()
                self.assertTrue(cab.part_ids)
                for part in cab.part_ids:
                    self.assertGreater(part.length_mm, 0)
                    self.assertGreater(part.width_mm, 0)

def test_every_seeded_type_has_a_product(self):
    for cab_type in self.env['kitchen.cabinet.type'].search([]):
        self.assertTrue(cab_type.product_tmpl_id)

def test_a_shelf_is_banded_on_its_front_edge_only(self):
    cab = self._configured_type('base_1door')
    shelf = cab.part_ids.filtered(lambda p: p.role == 'shelf')
    self.assertTrue(shelf.edge_l1_id)
    self.assertFalse(shelf.edge_l2_id)

def test_a_wall_unit_has_no_toe_kick_in_its_side_height(self):
    cab = self._configured_type('wall_1door', height=720)
    self.assertEqual(cab.part_ids.filtered(
        lambda p: p.role == 'side').length_mm, 720)

def test_a_two_door_unit_splits_its_door_width(self):
    cab = self._configured_type('base_2door', width=900)
    doors = cab.part_ids.filtered(lambda p: p.role == 'door')
    self.assertEqual(doors.qty, 2.0)
    self.assertEqual(doors.width_mm, 446)        # (900 - 3*3) / 2

def test_a_drawer_bank_divides_its_height_not_its_width(self):
    cab = self._configured_type('base_drawer_3', width=600, height=720)
    fronts = cab.part_ids.filtered(lambda p: p.role == 'drawer_front')
    self.assertEqual(fronts.qty, 3.0)
    self.assertEqual(fronts.width_mm, 594)       # W - 2*reveal
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — zero cabinet types exist.

- [ ] **Step 3: Write `data/cabinet_types.xml`**

The spec's §6.2 worked example is the pattern for the base unit; derive the other eleven from it. Hold to these across all twelve, because they are what makes the set coherent:

- Carcass panels are `board_role = carcass`; doors and drawer fronts `front`; the back `back`.
- A shelf is banded on `l1` only; a door on all four; a carcass side on its front edge (`w1`) only.
- Grain runs along the length on every visible panel; the back is `none`.
- A wall unit has no toe kick: its sides are `H`, not `H - std.toe_kick_height`.
- A drawer bank has no door and no shelf; its fronts divide the **height**, and their width is `W - 2*std.door_reveal`.
- A filler is one panel.
- `min_width`/`max_width` reflect what the shop will actually build, not what the arithmetic survives.
- Every type declares the options its expressions name — `shelves`, `doors`, `drawers`, `has_back`, `handed` — and no others, because Task 4's validator refuses an expression naming an option the type lacks.

Not `noupdate`: a correction to a cabinet type should arrive with an upgrade.

- [ ] **Step 4: Run the suite command to verify the tests pass**

Expected: `55 tests` across the module, 0 failed. The first test alone makes 36 `subTest` assertions.

- [ ] **Step 5: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): twelve cabinet types as data - the house standard, written down"
```

---

### Task 9: The customer spec sheet

**Files:**
- Create: `pc_kitchen_cabinet/report/__init__.py`, `report/kitchen_spec_sheet.xml`, `report/kitchen_spec_sheet_reports.xml`
- Modify: `pc_kitchen_cabinet/__manifest__.py`, `__init__.py`
- Test: `pc_kitchen_cabinet/tests/test_spec_sheet.py`

**Interfaces:**
- Consumes: `kitchen.run` and its cabinets.
- Produces: report action `pc_kitchen_cabinet.action_report_kitchen_spec_sheet` on **`kitchen.run`**, template `pc_kitchen_cabinet.report_kitchen_spec_sheet`.

It lives on the run, not on the sale order, so **both** commercial paths get it without duplicating a report — that is the whole reason the run is document-agnostic.

**What it must not show:** the panel list. The spec sheet is the customer's document — position, type, finished size, finish, options, price. Panel sizes are the shop's and go out in phase 2.

- [ ] **Step 1: Write the failing tests**

```python
def test_the_spec_sheet_renders_for_a_run(self):
    run = self._configured_run(cabinets=3)
    html = self.env['ir.actions.report']._render_qweb_html(
        'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
    self.assertIn(b'600', html)

def test_the_spec_sheet_does_not_leak_the_panel_list(self):
    run = self._configured_run(cabinets=1)
    html = self.env['ir.actions.report']._render_qweb_html(
        'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
    self.assertNotIn(b'564', html)      # the bottom panel's length

def test_an_empty_run_renders_without_raising(self):
    run = self._run(cabinets=0)
    self.env['ir.actions.report']._render_qweb_html(
        'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)

def test_a_superseded_cabinet_is_not_on_the_sheet(self):
    run = self._configured_run(cabinets=2)
    run.action_confirm()
    run.cabinet_ids[0].action_revise()
    html = self.env['ir.actions.report']._render_qweb_html(
        'pc_kitchen_cabinet.report_kitchen_spec_sheet', run.ids)[0]
    self.assertNotIn(b'Rev 1', html)
```

- [ ] **Step 2: Run the suite command to verify they fail**

Expected: FAIL — the template does not exist.

- [ ] **Step 3: Write the QWeb template**

Inherit `web.external_layout`. One table per run: position, type, finished W × H × D, carcass and front finish, options in words, quantity, price. Filter out `state == 'superseded'`. Use `t-out`, never `t-esc`. Do not hard-code `ltr` — direction follows the report's language.

The project runbook records that **PDF rendering hangs on IPv6**: `localhost` resolves to `::1` and Odoo binds IPv4. If `wkhtmltopdf` hangs, set `report.url` to `http://127.0.0.1:<port>`. Render **HTML** in tests so the suite does not depend on it.

- [ ] **Step 4: Run the suite command to verify the tests pass**

Expected: `59 tests` across the module, 0 failed.

- [ ] **Step 5: Commit**

```bash
git add pc_kitchen_cabinet
git commit -m "feat(kitchen): spec sheet on the run - finished sizes, never the panel list"
```

---

### Task 10: `pc_kitchen_quotation` — the sale order path

**Files:**
- Create: `pc_kitchen_quotation/__init__.py`, `__manifest__.py`, `models/__init__.py`, `models/sale_order.py`, `models/kitchen_run.py`
- Create: `pc_kitchen_quotation/security/ir.access.csv`, `views/sale_order_views.xml`, `views/kitchen_run_views.xml`
- Test: `pc_kitchen_quotation/tests/__init__.py`, `tests/test_quotation.py`

**Interfaces:**
- Consumes: `kitchen.run`, its cabinets and their `price_subtotal`.
- Produces: on `kitchen.run` — `order_id` (Many2one `sale.order`), `action_push_to_order(self)` creating or updating one `sale.order.line` per non-superseded cabinet, using the cabinet's **type's product** (spec §9.5), its `price_unit` and its `quantity`. On `sale.order` — `kitchen_run_ids`, `kitchen_run_count`, an action opening them, and `action_confirm` extended to confirm the runs. On `sale.order.line` — `kitchen_cabinet_id` (Many2one, `ondelete='set null'`).
- Manifest: `depends = ['pc_kitchen_cabinet', 'sale_management']`, version `20.0.1.0.0`.

The cabinet module must not learn about sales: every field and method above lives in **this** module.

- [ ] **Step 1: Write the failing tests**

```python
def test_pushing_a_run_writes_one_line_per_cabinet(self):
    run = self._configured_run(cabinets=3, order=self.order)
    run.action_push_to_order()
    self.assertEqual(len(self.order.order_line), 3)

def test_the_line_carries_the_types_product_and_the_cabinets_price(self):
    run = self._configured_run(cabinets=1, order=self.order)
    run.action_push_to_order()
    line, cab = self.order.order_line, run.cabinet_ids
    self.assertEqual(line.product_id, cab.type_id.product_tmpl_id.product_variant_id)
    self.assertEqual(float_compare(line.price_unit, cab.price_unit,
                                   precision_digits=3), 0)
    self.assertEqual(line.product_uom_qty, cab.quantity)

def test_pushing_twice_updates_rather_than_duplicates(self):
    run = self._configured_run(cabinets=2, order=self.order)
    run.action_push_to_order()
    run.cabinet_ids[0].quantity = 4
    run.action_push_to_order()
    self.assertEqual(len(self.order.order_line), 2)
    self.assertEqual(self.order.order_line.filtered(
        lambda l: l.kitchen_cabinet_id == run.cabinet_ids[0]).product_uom_qty, 4.0)

def test_a_superseded_cabinet_gets_no_line(self):
    run = self._configured_run(cabinets=2, order=self.order)
    run.action_push_to_order()
    run.action_confirm()
    run.cabinet_ids[0].action_revise()
    run.action_push_to_order()
    self.assertFalse(self.order.order_line.filtered(
        lambda l: l.kitchen_cabinet_id.state == 'superseded'))

def test_confirming_the_order_confirms_its_runs(self):
    run = self._configured_run(cabinets=1, order=self.order)
    run.action_push_to_order()
    self.order.action_confirm()
    self.assertEqual(run.state, 'confirmed')

def test_a_line_without_a_cabinet_is_untouched(self):
    line = self._plain_line(price=5.500)
    self.assertEqual(float_compare(line.price_unit, 5.500,
                                   precision_digits=3), 0)
```

- [ ] **Step 2: Run the suite command with `-i pc_kitchen_quotation` to verify they fail**

Expected: FAIL — the module does not exist.

- [ ] **Step 3: Implement the push and the confirm hook**

`action_push_to_order` matches an existing line by `kitchen_cabinet_id` and writes, else creates; it removes the lines of superseded cabinets. `sale.order.action_confirm` is extended to call the runs' `action_confirm`.

- [ ] **Step 4: Write the views**

A **Kitchen Runs** smart button on the order, `invisible="not kitchen_run_count"`. A **Push to Quotation** button on the run form when `order_id` is set. The run form gets `order_id` in its header group.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `6 tests`, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_quotation
git commit -m "feat(kitchen): quote a kitchen run on a sale order"
```

---

### Task 11: `pc_kitchen_billing_link` — the contract BoQ path

**Files:**
- Create: `pc_kitchen_billing_link/__init__.py`, `__manifest__.py`, `models/__init__.py`, `models/kitchen_run.py`
- Create: `pc_kitchen_billing_link/security/ir.access.csv`, `views/kitchen_run_views.xml`, `views/contract_views.xml`
- Test: `pc_kitchen_billing_link/tests/__init__.py`, `tests/test_billing_link.py`

**Interfaces:**
- Consumes: `kitchen.run`; `construction.contract` and its BoQ line model from `pc_construction_billing`.
- Produces: on `kitchen.run` — `boq_line_id` (Many2one the BoQ line), `action_push_to_boq(self)` writing the run's priced cabinets onto the BoQ, and a `@api.constrains` refusing a run that carries **both** `order_id` and `boq_line_id`. On the contract — a smart button to its runs.
- Manifest: `depends = ['pc_kitchen_cabinet', 'pc_construction_billing', 'pc_kitchen_quotation']`, version `20.0.1.0.0`.

Why it depends on `pc_kitchen_quotation`: the dual-attachment constraint needs both fields to exist, and `order_id` is the quotation module's. This is the cheapest honest place for the guard — spec §9.1 and Review Focus 5.

**Read `pc_construction_billing`'s BoQ model before writing this task.** Its model name, its quantity and rate fields, and whether a BoQ line with certified work against it locks its own quantity and rate — it does, per the project's `CLAUDE.md` — all decide what a push is allowed to write.

- [ ] **Step 1: Write the failing tests**

```python
def test_pushing_a_run_writes_the_boq_line_quantity_and_rate(self):
    run = self._configured_run(cabinets=3, boq_line=self.boq_line)
    run.action_push_to_boq()
    self.assertEqual(float_compare(self.boq_line.rate, run.price_total,
                                   precision_digits=3), 0)

def test_a_run_may_not_be_on_an_order_and_a_boq_at_once(self):
    run = self._configured_run(cabinets=1, boq_line=self.boq_line)
    with self.assertRaises(ValidationError):
        run.order_id = self.order                          # Review Focus 5

def test_a_boq_line_with_certified_work_refuses_the_push(self):
    self._certify(self.boq_line)
    run = self._configured_run(cabinets=1, boq_line=self.boq_line)
    with self.assertRaises(UserError):
        run.action_push_to_boq()

def test_the_contract_shows_its_runs(self):
    run = self._configured_run(cabinets=1, boq_line=self.boq_line)
    self.assertIn(run, self.boq_line.contract_id.kitchen_run_ids)
```

- [ ] **Step 2: Run the suite command with `-i pc_kitchen_billing_link` to verify they fail**

Expected: FAIL — the module does not exist.

- [ ] **Step 3: Implement the push and the guard**

The constraint reads both fields and refuses when both are set, with a sentence saying a run is quoted once, on one document, or it is invoiced twice. The push refuses a BoQ line that already carries certified work — read that guard with `sudo()`, because whether a line was certified is a fact about the company, not about who is looking.

- [ ] **Step 4: Write the views**

A **Push to BoQ** button on the run when `boq_line_id` is set; a **Kitchen Runs** smart button on the contract. The run form shows whichever of the two links is set and hides the other.

- [ ] **Step 5: Run the suite command to verify the tests pass**

Expected: `4 tests`, 0 failed.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_billing_link
git commit -m "feat(kitchen): quote a kitchen run on a construction contract's BoQ"
```

---

### Task 12: Arabic, and the full-suite gate

**Files:**
- Create: `i18n/*.pot` and `i18n/ar_001.po` in all four modules
- Modify: `setup/i18n/ar_terms.py`, the four manifests (version bump)

**Interfaces:**
- Consumes: the four installed modules.
- Produces: `build_ar.py --missing` reporting no untranslated string in any of the four.

- [ ] **Step 1: Export every module's `.pot` together**

```bash
cd /Users/loaielbon/Odoo/V20 && ./odoo-20-env/bin/python odoo/odoo-bin i18n export \
    -c conf/odoo-dev.conf -d alessa_kitchens \
    pc_kitchen_catalog,pc_kitchen_cabinet,pc_kitchen_quotation,pc_kitchen_billing_link
```

A per-module export freezes every other template at whatever date it was last written. Export all four at once.

- [ ] **Step 2: Add the new vocabulary to `setup/i18n/ar_terms.py`**

So a word reads the same across all four modules and anywhere else it appears: board/sheet (لوح/صاج), panel (بانل), side (جنب), back (ظهر), shelf (رف), door (باب), drawer front (واجهة درج), drawer box (صندوق درج), rail (رباط), toe kick (قاعدة), filler (حشوة), edge band (شريط الحرف), grain (اتجاه العرق), hinge (مفصلة), drawer runner (مجرى درج), handle (مقبض), leg (رجل), shelf pin (مسمار رف), carcass (هيكل), construction standard (معيار التصنيع), system holes (ثقوب النظام), reveal (خلوص), cut list (قائمة القص), kitchen run (صف المطبخ), revision (مراجعة), superseded (مُستبدل).

- [ ] **Step 3: Build the catalogues and confirm nothing is left**

```bash
cd /Users/loaielbon/Odoo/V20/V20-addons/pc-construction
python3 setup/i18n/build_ar.py
python3 setup/i18n/build_ar.py --missing
```

Expected: the four new modules contribute no untranslated string, and the four existing deliberate leftovers (`New`, the `KW...` IBAN hint, `manager_uid`, `procurement_uid`) are unchanged. A msgid containing a real newline is printed escaped by `--missing`, so do not key a term off that output.

- [ ] **Step 4: Run the whole suite on `alessa_kitchens`**

```bash
cd /Users/loaielbon/Odoo/V20/V20-addons/pc-construction
STOP_SERVERS=1 DB=alessa_kitchens scripts/run_tests.sh
```

Expected: the sibling's existing **655** tests still pass, plus this phase's. Read the test **count**.

- [ ] **Step 5: Confirm the record-translation layers still settle**

Run `translate_core_terms.py` and `translate_core_views.py` on `alessa_kitchens` once each; both must report zero written. Four new modules bring new core terms into view, and this is the check that the layer has not drifted.

- [ ] **Step 6: Commit**

```bash
git add pc_kitchen_catalog pc_kitchen_cabinet pc_kitchen_quotation \
        pc_kitchen_billing_link setup/i18n/ar_terms.py
git commit -m "i18n: Arabic for the kitchen cabinet engine"
```

---

## Not in this phase

Recorded so nobody builds them early: manufacturing orders and work orders, `kitchen.cabinet.type.operation`, the printed cut list, barcode part labels, the nesting CSV export and the sheet-yield estimate (phase 2); the cost-node join and quote-against-actual (phase 3).

Two things phase 2 must do **first**, from spec §6.5 and §9.9: prove that a BoM-less manufacturing order with hand-written `move_raw_ids` survives `mrp_workorder`, `quality_mrp_workorder` and `mrp_account` on `alessa_kitchens` — everything else in that phase rests on the answer — and **set up the work centres**, of which `alessa_kitchens` currently has **none**, making sure quoted and actual labour are measured on one basis rather than two.
