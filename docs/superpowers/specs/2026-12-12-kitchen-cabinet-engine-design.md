# Kitchen cabinet engine — design

**Date:** 2026-12-12
**Target:** Odoo 20.0+e, database `alessa_kitchens`
**Repository:** `V20-addons/pc-construction`

---

## 1. Intent, and why

The kitchens company needs to do inside Odoo what a fabrication shop would
otherwise buy **Winner Design** (sell a kitchen) and **imos iX** (build it) for:
configure a cabinet once, and have the quotation, the shop-floor part list and
the costed actual all fall out of that one configuration.

Today none of this exists. A kitchen is quoted by hand, the workshop re-derives
panel sizes from a drawing, and what a kitchen actually cost is known only after
the fact, if at all. Three consequences follow, and they are the reason for the
work:

1. **Quoting is slow and inconsistent.** Two salespeople price the same kitchen
   differently, because the price is assembled by hand each time.
2. **The shop does not trust the paperwork.** Panels are re-measured on the
   floor, which is where the scrap and the rework come from.
3. **Cost is discovered, not managed.** There is no line from the quoted price
   to the board and labour actually consumed.

The commercial reason to build rather than buy: imos and Winner are both
quote-only licences, renewed forever, and neither has a published Odoo
connector. Buying either means paying the licence *and* building the Odoo half
anyway. See §5, approach C, for why that option was considered and rejected
rather than overlooked.

### Why this is buildable in Odoo at all

Odoo has no geometry kernel and no 3D canvas, so a general CAD system is out of
reach. But this shop builds to **one house construction standard on 18 mm
board**, and a box cabinet built to a fixed standard is **arithmetic, not
geometry**:

```
side panel   length = H,                width = D
bottom panel length = W - 2*T,          width = D - back_groove_setback
shelf        length = W - 2*T - clear,  width = D - 2*T - shelf_setback
```

That is the whole insight the design rests on. Everything imos does that
requires real geometry — curved doors, free-form islands, mitred corner
assemblies, collision checking — is a non-goal (§3).

---

## 2. Goals

1. **Configure a cabinet in one place.** A designer picks a cabinet type, types
   width, height and depth, chooses materials and options, and gets a priced
   line on a quotation.
2. **Derive the part list from the configuration.** Every panel with its size
   in millimetres, grain direction, which of its four edges are banded, and its
   drilling pattern. Plus the hardware: hinges, runners, handles, legs, pins.
3. **One standard, changed in one place.** Board thickness, back groove, 32 mm
   system hole pitch, reveals, toe-kick height live in a single
   `kitchen.construction.standard` record. Change it and every cabinet type
   follows.
4. **A cabinet type is data, not code.** The shop foreman can add a new cabinet
   type, or correct an existing one, without a developer and without a module
   upgrade. This is the goal that forced approach A and it is not negotiable
   (see anti-goals).
5. **Feed the shop in its own terms.** A printed cut list, a barcode label per
   part for the edgebander, and a CSV part list the nesting router's own
   software can ingest.
6. **Quote and actual reconcile.** Material and labour consumed per kitchen,
   landing on the existing `construction.cost.node` hierarchy, comparable to
   what was quoted.
7. **Arabic throughout**, `ar_001`, like the rest of the system.

---

## 3. Non-goals

Deliberately out of scope. Each is a thing imos or Winner does that this will
not:

| Not building | Why |
|---|---|
| 3D room design, drag-and-drop planning | No 3D canvas in Odoo. A weak version is worse than none, and this is where Winner's value actually sits. If presentation drawings are needed, that stays an external tool — a later and separate decision. |
| Photorealistic rendering | Same reason. |
| True nesting optimisation | The nesting router ships with software that does this better than anything built here could. See §6.6. |
| Machine post-processors (G-code, CIX, BTL, NC) | Brand- and machine-specific, and the router's own software generates them from a part list. The handoff is the part list. |
| Brand hardware catalogue imports (Blum, Hettich data) | Hardware is entered as ordinary Odoo products. A catalogue feed is a possible later addition, not part of this. |
| Customer-facing web configurator | Internal tool first. The data model does not preclude it later. |
| Worktops, splashbacks, appliances as parametric items | They are quotation lines and purchased products, not derived panel sets. |

## 3a. Anti-goals

Outcomes that would make this a failure even if every feature worked:

1. **A cabinet type only a developer can add.** The moment the shop has to ask
   for a module upgrade to build a 350 mm-wide filler, the system is a tax
   rather than a tool, and it will be bypassed.
2. **A part list the shop re-measures anyway.** If the floor does not trust the
   numbers, nothing has been gained: the scrap and the rework are unchanged and
   there is now software to maintain as well.
3. **A quoted price that cannot be reconciled with the costed actual.** Two
   numbers that never meet is worse than one honest number.
4. **Thousands of junk records.** A `product.product` variant or an `mrp.bom`
   per configured cabinet would make the product catalogue and the BoM list
   unusable within a year. See §6.5.
5. **A sheet-yield figure presented as fact.** The estimate in §6.6 is for
   purchasing and quoting. If anyone takes it for a nesting result, the material
   budget will be wrong and the blame will land on the system.

---

## 4. Constraints

**From the project's own `CLAUDE.md`** — these are verified Odoo 20 facts and
house rules, not preferences, and the builder should read that file in full:

- Security in `security/ir.access.csv`. `ir.rule` does not exist; ACL and record
  rules are one model, `ir.access`, with a `domain` column. Operations
  `r` / `cru` / `crud`.
- Constraints as `_name = models.Constraint(sql, message)` class attributes.
  `_sql_constraints` is silently ignored.
- Zero `attrs=`, zero `states=`, zero `<tree>`. Modifiers are plain Python
  expressions. All three are hard errors in v20.
- View inheritance may not select on `string`. Put `name=` on every group a
  later module will reach into.
- A filter's domain may only name a **searchable** field.
- A non-stored compute must not share its method with stored ones.
- A `<group>` inside a `<search>` takes neither `expand` nor `string`.
- An inherited view cannot carry `group_ids` on the record; put `groups="..."`
  on the fields inside.
- Rows in `ir.access.csv` combine **permissively** — an unrestricted row beside
  a domain-restricted one leaves no restriction.
- An embedded x2many list silently caps at 40 rows: set `limit="200"`. The part
  list of a tall unit will exceed 40.
- A newly added `optional="show"` column starts hidden for anyone who has used
  that list before.
- Selection field `.selection` is a tuple; use `field.get_values(env)`.
- `widget="percentage"` multiplies by 100.
- Bump the manifest version on **every** module edit, i18n included.

**Money and measurement:**

- Currency is KWD, rounding `0.001`, **three decimals**. Never compare money
  with `==`; use `float_compare` / `float_is_zero` with
  `precision_rounding=currency.rounding`.
- Quantities use `digits='Product Unit'`.
- **Part dimensions are integer millimetres.** Areas are m², edge banding is
  linear metres. A panel size is not money and must not inherit the currency
  precision.

**Freezing:** a posted or confirmed document is never re-valued. The house
pattern is explicit that you freeze by *reading the value off the document that
holds it*, never by `continue`-ing past a record in a stored compute — Odoo
writes `0.0` in that case and the frozen figure silently becomes zero. §6.3
applies this.

**Naming and layering:** `pc_<domain>_<concern>`, one concern per module, a
module that joins two others named for the join and depending on both. **No
client name anywhere but the database name.** No ruling-family names in demo
data (Al-Sabah is restricted; use given-name surnames).

**Cost hierarchy:** material and labour reach a building through
`construction.cost.node` and the `construction.cost.node.mixin`, which merges
the node's analytic account into the line's existing `analytic_distribution`.
Two documented traps apply directly here:

- **Never set `project_id`** on an `account.analytic.line` that is not a
  timesheet — `hr_timesheet` then requires an employee and refuses the line.
- **Never set `employee_id`** on an equipment analytic line, or one hour of
  plant counts as both labour and equipment.

**Installed base on `alessa_kitchens`:** `mrp`, `mrp_account`,
`mrp_account_enterprise`, `mrp_accountant`, `mrp_maintenance`, `mrp_workorder`,
`mrp_workorder_hr_account`, `quality`, `quality_control`, `quality_mrp`,
`quality_mrp_workorder`. **No product configurator is installed** —
`product_matrix` and `sale_product_matrix` are absent, and §5 explains why they
stay absent. 29 of the project's own modules are installed; `pc_construction_menus`,
`_desk` and `_bridge` are not, because the vendor module is uninstalled there.

**Shop reality, as stated by the user:** a **nesting router** and an
**edgebander**, and **one house standard on 18 mm** board.

---

## 5. Approaches considered

### A. Parametric cabinet type as data — **chosen**

A `kitchen.cabinet.type` record holds part templates, one row per panel, each
carrying an *expression* for quantity, length and width written against the
cabinet's `W`, `H`, `D` and the construction standard. Configuring a cabinet
evaluates those expressions through Odoo's `safe_eval` and writes concrete part
records.

- **For:** a new cabinet type is data entry, not a release. One standard record
  governs every type. The expression layer is written once.
- **Against:** the expression layer is the most design work up front, and a bad
  expression is a runtime error rather than a compile-time one — mitigated by
  validating every expression on save against the type's default dimensions.

### B. A Python class per cabinet type — rejected

Each cabinet type is code computing its own parts.

- **For:** no expression evaluator; the first five types are quicker to get
  exactly right.
- **Against:** every new type forever is a developer, a module edit and a
  version bump. That is anti-goal 1 by construction. B's head start is
  recoverable inside A by shipping the standard types as seeded data, which §6.7
  does.

### C. Keep imos or Winner and build only the Odoo half — rejected

License the CAD system, import its part list, do MO and costing in Odoo.

- **For:** by far the cheapest and lowest-risk path. Real nesting, real 3D, a
  mature parametric library, vendor support.
- **Against:** it is the thing the user explicitly does not want, the licence
  renews forever, and the Odoo-side work (§6.5, §6.8) still has to be built.
  Named here so the decision is on the record as deliberate. **If the schedule
  slips badly, this is the fallback**, and nothing in approach A's data model
  prevents feeding it from an external part list instead.

### D. Attribute-driven product variants — rejected, not viable

Cabinet types as `product.template` with width/height/depth as product
attributes and a BoM per variant.

- Cannot express arithmetic: there is no way to say "side = `H`" or
  "shelf = `W - 2*T - clearance`" in an attribute value.
- Continuous dimensions explode the variant count — a shop that builds to the
  millimetre has effectively infinite variants.
- This is anti-goal 4. It is recorded because it is the obvious first idea and
  the reason it fails is not obvious.

---

## 6. The design

Five modules, layered so nothing depends on anything above it.

| Module | Concern | Depends on |
|---|---|---|
| `pc_kitchen_catalog` | the construction standard, boards, edge bands, hardware classes | `pc_kw_base`, `stock` |
| `pc_kitchen_cabinet` | cabinet types, their part and hardware templates, configured cabinets and their parts | `pc_kitchen_catalog` |
| `pc_kitchen_quotation` | the configurator on a quotation line, the price build-up, the customer spec sheet | `pc_kitchen_cabinet`, `sale_management` |
| `pc_kitchen_production` | part list to manufacturing order, work orders, part labels, nesting CSV, sheet-yield estimate | `pc_kitchen_cabinet`, `mrp`, `mrp_workorder` |
| `pc_kitchen_billing_link` | **the join**: a kitchen run quoted on a construction contract's BoQ instead of a sale order | `pc_kitchen_cabinet`, `pc_construction_billing` |
| `pc_kitchen_cost_link` | **the join**: a configured cabinet's material and labour onto `construction.cost.node` | `pc_kitchen_cabinet`, `pc_construction_cost_hierarchy` — `auto_install` |

> **Amended by §9.** The design review added `pc_kitchen_billing_link` to this
> table, and `pc_kitchen_cabinet` gained the `kitchen.run` container. Read §9
> before planning from §6.

`pc_kitchen_cost_link` is `auto_install` on the house rule that a rule which has
to be remembered gets forgotten: wherever both halves are present, kitchen cost
reaches the cost hierarchy.

### 6.1 The construction standard

`kitchen.construction.standard` — one active record per company, the thing a
shop changes when it changes how it builds.

| Field | Example | Note |
|---|---|---|
| `board_thickness` | 18.0 | mm. Exposed to expressions as `T`. |
| `back_thickness` | 8.0 | mm |
| `back_groove_depth`, `back_groove_setback` | 8.0, 12.0 | mm |
| `system_hole_pitch`, `system_hole_offset` | 32.0, 37.0 | mm — the 32 mm system |
| `toe_kick_height`, `toe_kick_setback` | 100.0, 50.0 | mm |
| `door_reveal`, `drawer_gap` | 3.0, 3.0 | mm |
| `shelf_clearance`, `shelf_depth_setback` | 1.0, 20.0 | mm |
| `carcass_method` | dowel / confirmat / dado | selection; drives the drilling pattern and the operation set |
| `default_edge_band_id` | 0.8 mm ABS | many2one |
| `saw_kerf` | 4.0 | mm — used only by the yield estimate |

An `active` boolean and a `company_id`. A `models.Constraint` enforces one
active standard per company, so an expression can always resolve `std`.

### 6.2 The parametric cabinet type

`kitchen.cabinet.type`

- `name`, `code`, `category` (base / wall / tall / corner / drawer_bank /
  filler / open), `image`
- `default_width`, `default_height`, `default_depth`, and `min`/`max` for each —
  the min/max are validation, and they are also the dimensions every expression
  is test-evaluated against on save
- `standard_id` (defaults to the company's active standard)
- `part_template_ids`, `hardware_template_ids`, `operation_template_ids`
- `option_ids` — the type's own options (`shelves`, `doors`, `drawers`,
  `handed`, `has_back`), each with a type, a default and bounds

`kitchen.cabinet.type.part` — **the parametric row, the heart of the design**

| Field | Purpose |
|---|---|
| `sequence`, `name` | 'Side Left', 'Shelf' |
| `role` | side / top / bottom / shelf / back / door / drawer_front / drawer_box / rail / toe_kick / filler |
| `board_role` | carcass / front / back / custom — resolved to a real board by the designer's material choice at configure time, so one type serves every material combination |
| `board_id` | only when `board_role = custom` |
| `qty_expr`, `length_expr`, `width_expr` | Char. Evaluated through `safe_eval`. |
| `condition_expr` | Char, optional. The part exists only when this is true — `shelves > 0`, `has_back`. |
| `grain` | length / width / none. A grain-locked part may not be rotated by the yield estimate. |
| `edge_l1`, `edge_l2`, `edge_w1`, `edge_w2` | many2one edge band, each nullable. Banding is per edge, not per part — a shelf is banded on its front edge only, and getting this wrong is a visible defect. |
| `drilling_pattern_id` | many2one, optional |

**Expression namespace** — fixed, documented, and the only thing an expression
can see:

```
W, H, D      cabinet width, height, depth in mm (integers)
T            board thickness, from the standard
std          the construction standard record, read-only
opt          the configured option values: opt.shelves, opt.doors, ...
min, max, round, int, float, abs   (and nothing else)
```

Example rows for a base unit with a door and a shelf:

| name | role | qty_expr | length_expr | width_expr | grain | edges |
|---|---|---|---|---|---|---|
| Side | side | `2` | `H - std.toe_kick_height` | `D` | length | front |
| Bottom | bottom | `1` | `W - 2*T` | `D - std.back_groove_setback` | length | front |
| Top rail | rail | `2` | `W - 2*T` | `100` | length | — |
| Shelf | shelf | `opt.shelves` | `W - 2*T - std.shelf_clearance` | `D - std.shelf_depth_setback` | length | front |
| Back | back | `1 if opt.has_back else 0` | `W - 2*T + 2*std.back_groove_depth` | `H - std.toe_kick_height - T` | none | — |
| Door | door | `opt.doors` | `H - std.toe_kick_height - std.door_reveal` | `(W - (opt.doors+1)*std.door_reveal) / opt.doors` | length | all four |

**Validation on save** is what makes a data-driven engine safe. Every
expression is evaluated against the type's default and both extreme dimension
sets, and the save is refused if it raises, returns a non-number, or returns a
negative or zero size. A typo becomes a validation error at the moment it is
typed, not a crash in front of a customer.

`kitchen.cabinet.type.hardware` — `product_id`, `qty_expr`, `condition_expr`.
Hinges `2 if H <= 900 else 3` per door; runners one per drawer; handles
`opt.doors + opt.drawers`; legs `4` on a base unit; shelf pins `opt.shelves * 4`.

`kitchen.cabinet.type.operation` — the work-order template:
`workcenter_id`, `name`, `sequence`, `duration_expr` (minutes, same namespace),
so cutting time can scale with panel count and edging time with banded metres.

### 6.3 The configured cabinet

`kitchen.cabinet` — one record per configured cabinet, created from a quotation
line.

- `order_line_id`, `type_id`, `standard_id`, `width`, `height`, `depth`,
  `carcass_board_id`, `front_board_id`, `edge_band_id`, option values,
  `position_label` ('run A, unit 3'), `quantity` — **and see §9.4: `handed` is
  an ordinary option row, not a column of its own**
- `part_ids` (one2many to `kitchen.cabinet.part`), `hardware_ids`
- `panel_area_m2`, `edge_length_m`, `sheets_estimated`, `material_cost`,
  `labour_minutes`, `labour_cost`, `overhead_amount`, `price_unit`
- `state`: draft / configured / confirmed / produced
- `cost_node_id` (via the join module)

**Parts are real records, written by an action — not a compute.** Pressing
*Configure* (or confirming the order) evaluates the type's templates and writes
`kitchen.cabinet.part` rows. This is deliberate and follows the house freezing
rule: once the order is confirmed the part records are the document, they are no
longer re-derived, and the figures read off them cannot silently become zero the
way a stored compute that skips a record does. Re-configuring a confirmed
cabinet is refused by `_configure_blockers()`.

`kitchen.cabinet.part` — `cabinet_id`, `sequence`, `name`, `role`, `board_id`,
`qty`, `length_mm`, `width_mm`, `grain`, the four edge fields,
`drilling_pattern_id`, `area_m2`, `edge_m`, `label_code` (barcode:
cabinet code + part sequence), `nest_sheet` and `nest_position` (filled by the
yield estimate, informational).

### 6.4 Quoting and the price build-up

**Amended by §9.1 and §9.2:** a kitchen is quoted from a `kitchen.run`, and a
run can hang off **either** a sale order **or** a construction contract's BoQ.
The build-up below is unchanged; only the document that carries it varies.

A **Configure** button on the run opens the cabinet configurator.
The priced line's `price_unit` is built up as:

```
material = Σ(part.area_m2 × board.rate_per_m2)
         + Σ(part.edge_m × edge_band.rate_per_m)
         + Σ(hardware.qty × product.standard_price)
labour   = Σ(operation.duration_minutes) / 60 × workcenter.costs_hour
overhead = (material + labour) × standard.overhead_pct
price    = (material + labour + overhead) × (1 + margin_pct)
```

All of it in KWD at three decimals, compared with `float_compare` against
`currency.rounding`. The margin is per order line, defaulted from the cabinet
type, so a designer can discount a unit without editing a cost.

The customer-facing output is a **spec sheet** report: one page per run, each
cabinet with its code, position, finished size, finish and options — the
finished sizes and the price, never the panel list. The panel list is internal
and goes to the shop.

### 6.5 Production: no BoM per cabinet

**This is the one significant technical decision, and the one real risk.**

Odoo's normal path is `mrp.bom` → `mrp.production` → work orders. A BoM per
configured cabinet would create thousands of single-use BoM records, which is
anti-goal 4. So:

- A single `mrp.production` per kitchen **order** (or per run — see §8), with
  `move_raw_ids` written directly from the aggregated part list and hardware.
  No BoM record is created.
- Work orders are generated from `kitchen.cabinet.type.operation` rows
  aggregated across the order's cabinets, one work order per workcentre.

**The risk:** `mrp_workorder` is built around BoM operations, and a work order
created without one may not behave correctly in the shop-floor app, in
`quality_mrp_workorder`'s check triggering, or in `mrp_account`'s cost
attribution. **The builder must prove this on `alessa_kitchens` before building
on it** — create a BoM-less MO with raw moves and work orders by hand, drive it
through the shop-floor app to `done`, and check that the analytic lines land.

If it does not hold, the fallback, in order of preference:

1. One **reusable** `mrp.bom` per cabinet *type* with `move_raw_ids` overridden
   per MO from the configured parts.
2. One BoM per *order*, archived on completion.

Either fallback is a contained change: the part list is the same, only the
record that carries it into MRP differs. Choose with the evidence, record which,
and say why.

### 6.6 Sheet yield, and where nesting stops

Odoo computes an **estimate** of how many boards an order consumes:
first-fit-decreasing guillotine packing per board type, respecting the saw kerf
and refusing to rotate a grain-locked part. It exists for two purposes only:
quoting material and forecasting board purchases.

It is **not** nesting, and every place it is displayed says so — the field is
`sheets_estimated`, its label says *estimated*, and its help text names the
router's software as the authority. Anti-goal 5 is this paragraph.

The real nesting stays with the router's own software, fed by a **CSV part list
export** (`kitchen.nesting.export` wizard): part code, description, length,
width, quantity, material, grain, the four edge specifications, and the label
text. Column mapping is a per-machine-brand record so a second machine does not
mean a code change. CSV first; the machine brand has not been named yet (§8).

Building a nesting optimiser to beat the one bundled with the router would be
the most expensive available mistake here.

### 6.7 Seeded data

So the shop starts with something that works rather than an empty screen, and so
approach B's head start is not lost:

- One construction standard: 18 mm board, 8 mm back, 32/37 system holes, 100 mm
  toe kick, 3 mm reveals, dowel carcass.
- **Twelve cabinet types**, fully expressed: base unit 1-door, base unit 2-door,
  base drawer bank (3 and 4 drawer), sink base, corner base, wall unit 1-door,
  wall unit 2-door, wall open shelf unit, tall larder, oven housing, filler
  panel.
- Boards, edge bands and the usual hardware as ordinary products.

This data is the specification of the house standard, and it is also the test
fixture. Demo data uses given-name surnames — no ruling-family names.

### 6.8 Costing: quote against actual

`pc_kitchen_cost_link` inherits `construction.cost.node.mixin` on the line that
carries the cost, so a kitchen's material and labour reach the building's cost
node through the analytic distribution, alongside the project's own account.
`mrp_account` already values component consumption and work-order time; the join
routes those analytic lines to the node and nothing re-implements valuation.

Both documented traps apply: **no `project_id`** on a non-timesheet analytic
line, and **no `employee_id`** on anything that is not labour.

**A caution the builder must respect:** the project's cost memory records that
contracting values stock **periodically**, so material cost lands at period
close rather than at consumption. Before promising live cost-vs-quote on a
kitchen, check `alessa_kitchens`' own valuation setting. If it is periodic, say
so in the UI — a cost figure that is three weeks behind and does not say so is
worse than one that is plainly labelled.

The comparison report is one line per cabinet: quoted material, actual material,
quoted labour minutes, actual minutes, variance. Commitment-style indicators are
**not summed** — the project's memory records a measured case where
ordered-minus-invoiced already contained received-not-invoiced and 12,000 was
reported against a 10,000 order.

### 6.9 Rules on the model

The house pattern, not optional: the screen and the refusal read **one** helper
returning plain sentences, raised from the action and rendered as a banner above
the sheet so the reason is read before the button is pressed.

- `_configure_blockers()` — no active standard; a dimension outside the type's
  bounds; an expression that fails to evaluate; no board chosen for a
  `board_role` the type uses.
- `_release_blockers()` — releasing to production with no parts; a part with a
  non-positive size; a part larger than the chosen board's sheet; a hardware
  product with no supplier or no cost.
- `_reconfigure_blockers()` — the cabinet is confirmed or produced.

A guard that reads through to another model searches with `sudo()`.

### 6.10 Security

`security/ir.access.csv` in each module. Three groups:

| Group | Can |
|---|---|
| Kitchen Designer | configure cabinets, quote, read types and the standard |
| Kitchen Production | read configured cabinets, part lists, labels, exports; drive MOs |
| Kitchen Manager | edit cabinet types, the construction standard, rates and margins |

Rows combine permissively — do not put an unrestricted row beside a
domain-restricted one. Tests run as superuser, so any gate guarded by
`if self.env.su: return` must be tested `with_user()`.

### 6.11 Arabic

Every string translated, `ar_001`, through `setup/i18n/build_ar.py`. New shared
terms go in `setup/i18n/ar_terms.py` so a word reads the same across modules.
Export each new module's `.pot` **together with every other module's**, never
alone. Cabinet, panel and hardware vocabulary is the new ground here: صاج,
ظهر, رف, جنب, حرف, مفصلة, مجرى.

---

## 7. Phasing

Each phase ends usable, and the order follows the user's own ranking of the
three pains.

**Phase 1 — quoting.** `pc_kitchen_catalog` and `pc_kitchen_cabinet` with the
expression engine and its validation, the twelve seeded types,
`pc_kitchen_quotation` with the configurator, the price build-up and the
customer spec sheet. *Done when* a designer configures a 12-unit kitchen and
gets a priced quotation and a spec sheet, in Arabic.

**Phase 2 — the shop.** `pc_kitchen_production`: the part list to MO and work
orders (after the §6.5 proof), the printed cut list, barcode part labels, the
nesting CSV export, and the sheet-yield estimate. *Done when* the floor cuts a
real kitchen from Odoo's output without re-measuring.

**Phase 3 — cost.** `pc_kitchen_cost_link` and the quote-against-actual report.
*Done when* a completed kitchen shows its material and labour variance against
the quote on its cost node.

---

## 8. Left to the builder

- **The §6.5 proof, first.** Whether a BoM-less MO with work orders behaves in
  `mrp_workorder`, `quality_mrp_workorder` and `mrp_account`. Everything in
  phase 2 rests on the answer. Run it before writing phase 2 code, and record
  the result and the chosen path in this document.
- **MO granularity:** one manufacturing order per kitchen order, per run, or per
  cabinet. Per order is the starting proposal — fewest records, and the shop
  cuts a whole kitchen at once — but the shop's actual batching should decide
  it, and it is worth asking the foreman before committing.
- **The nesting CSV's exact columns**, once the router's brand and software are
  known (bNest, Maestro, intelliDivide or other). The mapping is a record, so
  this is configuration rather than a rewrite.
- **Field and model naming** within the conventions above.
- **Test coverage**, in the house style — `scripts/run_tests.sh`, and remember
  the test count matters as much as the exit code, because a run that starts no
  tests exits zero. Expression evaluation, every seeded cabinet type's parts at
  minimum / default / maximum dimensions, the blocker helpers, and the price
  build-up at KWD three decimals are the places that must be covered.
- **Drilling patterns:** modelled as a reference on the part for now. Whether
  they need coordinates in Odoo, or whether the router's software derives them
  from the 32 mm system and the carcass method, is a question for the shop. Do
  not build coordinate geometry speculatively.

---

## 9. Decisions taken after the design review

A reviewer read §1–§8 as a builder would and reported nine places where a wrong
guess would matter. Four were the user's to answer and were answered; five were
settled here. This section is **authoritative** where it contradicts §6.

### 9.1 Both commercial documents, not one — *user's answer*

A kitchen is quoted and invoiced **either** as a `sale.order` **or** as a
`construction.contract` with BoQ and payment certificates. Retail kitchens are
sold as orders; villa fit-out is billed by progress certificate like the rest of
the suite. Both `sale_management` and `pc_construction_billing` are installed on
`alessa_kitchens`, so both paths are already live in the business.

Consequence: **the cabinet and the run must not know about either document.**
`kitchen.run` carries no link to a sale order or a BoQ line. Two thin join
modules add that, each named for its join and depending on both halves:

- `pc_kitchen_quotation` → `sale.order.line`
- `pc_kitchen_billing_link` → the contract BoQ line

A run is attached to at most one of them, enforced where both fields exist.

### 9.2 A kitchen run is a record — *user's answer*

`kitchen.run` groups the cabinets of one kitchen: the designer works in one
screen and the run writes the priced lines, rather than opening a dialog twelve
times. The run carries the position sequence, the spec sheet's pagination, the
margin, the project and (phase 3) the cost node, and in phase 2 it becomes the
unit the manufacturing order is created for — which also settles the MO
granularity question §8 left open: **one manufacturing order per run.**

### 9.3 A change after signature is a revision — *user's answer*

A confirmed cabinet is never edited. Changing a 600 unit to 550 **supersedes**
it: the confirmed record is kept with `state = 'superseded'` and a new revision
is created, linked both ways. You can always see what was priced and what the
shop actually cut, and the phase 3 variance report has a thread to follow.
Supersession links are schema, not a later tweak, which is why they are in
phase 1.

### 9.4 Options are all data, including `handed` — *settled here*

§6.3 gave `kitchen.cabinet` a dedicated `handed` column while §6.2 described a
generic option model. The column goes. **Every option is a
`kitchen.cabinet.type.option` row with a `kitchen.cabinet.option.value` beside
it**, and the expression namespace resolves `opt.<code>` from those rows.
Anti-goal 1 decides this: the moment an option needs a column, adding a `glazed`
option is a module upgrade, which is the failure the design calls
non-negotiable.

### 9.5 One product per cabinet type — *settled here*

§3 rules out parametric variants and anti-goal 4 rules out a record per
configured cabinet, but a sale line needs a product for its income account, tax
and UoM, and `mrp.production` requires a `product_id` even with no BoM.

**Each `kitchen.cabinet.type` owns one `product.template`**, storable and
manufactured, created with the type and renamed with it. Twelve products, not
twelve thousand: the shop floor sees *Base Unit, 1 Door* on its order rather
than *Configured Cabinet* twelve times, stock valuation has something meaningful
to value, and a foreman adding a type gets its product without asking anybody.

### 9.6 Rates are frozen onto the parts at configure time — *settled here*

The reviewer caught a real defect. §6.3 freezes the *parts* but left the money
as live computes reading `product.standard_price`, so a manager editing a board
rate next month would re-value every confirmed quotation — exactly what the
house rule forbids.

**Configuring snapshots the rate onto the row that uses it:**
`kitchen.cabinet.part` gains `rate_per_m2` and `edge_rate_per_m`,
`kitchen.cabinet.hardware` gains `unit_cost`, and `kitchen.cabinet` gains
`labour_rate_snapshot`. Every cost field is computed from the snapshots, never
from the product. A draft cabinet re-snapshots on each configure; a confirmed
one never re-snapshots, because it is never reconfigured (§9.3).

### 9.7 Boards are stocked in sheets — *settled here*

A board is a `product.template` with `kitchen_material_type = 'board'`, stocked
and purchased in **sheets**, because that is how the yard counts them and how a
purchase order reads. Sheet length and width are fields on the product, and the
m² rate is **derived** — `standard_price / sheet_area_m2` — so there is one
price in one place. An edge band is stocked in metres and its rate is its
`standard_price` directly.

### 9.8 Every kitchen gets a project — *user's answer*

`construction.cost.node` requires a `project_id`, so a run creates or links a
`project.project` on confirmation, and phase 3 hangs its cost node off that
uniformly. No special case for retail.

### 9.9 Labour has one basis, and it does not exist yet — *settled here*

`alessa_kitchens` has **zero work centres configured**. So phase 1 prices labour
as `labour_minutes_expr` evaluated per cabinet × a `labour_rate` on the
construction standard, and `kitchen.cabinet.type.operation` moves out of §6.2
and into phase 2.

The reviewer's warning stands and is recorded as a phase 3 requirement:
**quoted and actual labour must be measured on the same basis.** If phase 2
introduces work centres and `mrp_account` costs actual time at employee rates
while quotes price it at work-centre rates, the variance report will show a
standing difference that is an artefact of the two bases and nothing else.
Whoever builds phase 2 sets up the work centres and makes both sides read the
same rate, or says in the report which basis each side used.

### 9.10 Left standing from §8

The reviewer explicitly did not reopen these, and neither does this section:
the §6.5 BoM-less manufacturing-order proof (still the first task of phase 2),
the nesting CSV's columns, drilling-pattern coordinates, and field naming and
test coverage within the conventions of §4.
