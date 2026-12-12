# Patches to vendor code

`tk_construction_management` is vendor code and is **gitignored**, so a
fix made inside it is not under version control: reinstalling or updating
the module silently takes it away again. Each fix therefore lives here as
a script that can be run against whatever copy of the module is on disk,
and that does nothing when the fix is already in place.

Run one after installing or updating the vendor module:

    python3 setup/vendor-patches/<name>.py /path/to/tk_construction_management

## fix_compute_count_singleton

`_compute_count` on `tk.construction.project` loops `for rec in self` but
reads `self.id` on one line. Reading two sub projects together raises
`ValueError: Expected singleton`, so any list carrying those counts fails
to render. It was wrong before it crashed, too: with a single record it
read that record's work orders by accident rather than by intent.

## mark_dashboard_names_translatable

`construction_owl.js` sets its twenty dashboard breadcrumb titles as bare
string literals — `info['name'] = 'Total Project'`. A bare literal is
invisible to Odoo's extractor, so the term never reaches the `.pot` and no
catalogue can carry it: "Total Project" and nineteen more stayed English on
an `ar_001` system however much else was translated. The patch wraps those
assignments in `_t()` and adds the import.

Only `info['name'] = '...'` is touched, and those values are display text —
`getTotalStatic` and its siblings branch on `state`, never on the name — so
the patch changes what is shown and nothing that is decided.

After running it, re-export the template and rebuild the catalogue, because
the newly visible terms only exist in the `.pot` once the extractor can see
them:

    ./odoo-20-env/bin/python odoo/odoo-bin i18n export \
        -c conf/odoo-dev.conf -d alessa_contracting \
        tk_construction_management \
        -o V20-addons/pc-construction/setup/i18n/vendor/tk_construction_management.pot
    python3 setup/i18n/vendor_code_ar.py

Then **restart Odoo**: code translations are cached per process.
