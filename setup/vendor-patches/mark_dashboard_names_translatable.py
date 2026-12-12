#!/usr/bin/env python3
"""Wrap the dashboard's breadcrumb names in _t() so they can be translated.

construction_owl.js sets twenty breadcrumb titles as bare string literals:

    info['name'] = 'Total Project'

A bare literal is invisible to Odoo's translation extractor, so the term
never reaches the .pot and no catalogue can carry it. "Total Project",
"Work Order" and eighteen more stayed English on an Arabic system however
much was translated elsewhere - the only fix is at the source.

Only `info['name'] = '...'` is touched. Those values are display text:
getTotalStatic and its siblings branch on `state`, never on the name, so
wrapping them changes what is shown and nothing that is decided. Other
literals in the file - model names, domains, field keys - are left alone.

Idempotent: says so and changes nothing when the fix is already there.

    python3 setup/vendor-patches/mark_dashboard_names_translatable.py \
        /path/to/tk_construction_management

Re-run after installing or updating the vendor module, then re-export the
.pot and regenerate the catalogue:

    odoo-bin i18n export -c conf/odoo-dev.conf -d <db> \
        tk_construction_management -o setup/i18n/vendor/tk_construction_management.pot
    python3 setup/i18n/vendor_code_ar.py
"""
import re
import sys
from pathlib import Path

RELATIVE = Path('static') / 'src' / 'js' / 'construction_owl.js'

IMPORT = 'import { _t } from "@web/core/l10n/translation";'

# info['name'] = 'Something'  ->  info['name'] = _t('Something')
ASSIGNMENT = re.compile(r"""(info\['name'\]\s*=\s*)('(?:[^'\\]|\\.)*')""")


def patch(text):
    """Return (new_text, how_many_wrapped, note)."""
    already = len(re.findall(r"info\['name'\]\s*=\s*_t\(", text))
    new_text, wrapped = ASSIGNMENT.subn(r'\1_t(\2)', text)
    if not wrapped:
        return text, 0, (
            f"already wrapped ({already})" if already else
            "no info['name'] assignments found - has the file changed?")

    if IMPORT not in new_text:
        lines = new_text.split('\n')
        # after the last existing import, so the file keeps its own shape
        last = max((i for i, l in enumerate(lines)
                    if l.startswith('import ')), default=-1)
        comment = ('// LOCAL PATCH (pc): breadcrumb names below are wrapped '
                   'in _t() so\n// the extractor can see them. See '
                   'setup/vendor-patches/ in pc-construction.')
        lines.insert(last + 1, comment + '\n' + IMPORT)
        new_text = '\n'.join(lines)
    return new_text, wrapped, ''


def main(root):
    target = Path(root) / RELATIVE
    if not target.is_file():
        print(f"not found: {target}")
        return 1
    original = target.read_text(encoding='utf-8')
    new_text, wrapped, note = patch(original)
    if not wrapped:
        print(f"nothing to do: {note}")
        return 0
    target.write_text(new_text, encoding='utf-8')
    print(f"wrapped {wrapped} breadcrumb name(s) in _t() in {target}")
    print("Now re-export the .pot and run setup/i18n/vendor_code_ar.py, "
          "then restart Odoo.")
    return 0


if __name__ == '__main__':
    default = (Path(__file__).resolve().parents[2]
               / 'tk_construction_management')
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else default))
