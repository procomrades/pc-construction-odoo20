# -*- coding: utf-8 -*-
"""Arabic for the action titles, model names and field labels Odoo leaves English.

The third translation layer, after ``build_ar.py`` (our 34 modules) and
``vendor_code_ar.py`` (the vendor module). Core and Enterprise addons ship an
``ar.po`` whose ``msgstr`` is empty for a large share of their own terms: a
Kuwaiti foreman opening a payslip read "Worked Paid Days", and the field label
is not something a catalogue of ours can reach, because the record belongs to
somebody else's module.

Core addons are never edited and a translation for their records is not ours
to package, so this writes the ``ar_001`` value onto the record itself - the
method ``translate_core_menus.py`` already uses for menus. The English value
is untouched, so an ``en_US`` user still reads English.

    odoo shell -c conf/odoo-dev.conf -d <database> < setup/i18n/translate_core_terms.py

Idempotent: a record that already reads Arabic is left alone. Run it again
after installing an app, for the terms it brings with it.

Three sources, in this order, so a term reads the same word everywhere:

1. Odoo's own ``ar*.po`` across every addons path. A term upstream translated
   in one module but not in another is carried over, in upstream's wording.
2. ``ar_terms.py`` - the word the rest of our system already uses.
3. ``ar_core_terms.py`` - written here, for what neither of the above has.

Records owned by ``pc_*`` are skipped: theirs is a catalogue, where the term
is shared with every other place it appears. The vendor module is skipped for
the same reason - ``vendor_code_ar.py`` and ``translate_vendor_module.py``
own it, and scoping a vendor translation by field ownership rather than by
model is what keeps 400 timezone names out of it.
"""

import os
import sys

# __file__ does not exist in a script piped into `odoo shell`. The repo root
# is an addons-path entry and setup/ is the modules' sibling, so the addons
# path is where to look - the same way translate_vendor_module.py finds it.
from odoo.tools import config  # noqa: E402

_paths = config['addons_path']
if isinstance(_paths, str):
    _paths = _paths.split(',')

for _entry in _paths:
    _candidate = os.path.join(str(_entry).strip(), 'setup', 'i18n')
    if os.path.exists(os.path.join(_candidate, 'ar_core_terms.py')):
        sys.path.insert(0, _candidate)
        break
else:
    raise SystemExit("ar_core_terms.py not found on any addons path entry")

import ar_core_terms  # noqa: E402
import ar_terms  # noqa: E402

OURS = ('pc_', 'tk_construction_management')


def is_arabic(text):
    """Does this read as Arabic rather than as English.

    A majority test, for deciding whether a *source* term needs translating
    at all. Not for deciding whether a translation has been written - see
    ``has_arabic``.
    """
    arabic = sum('؀' <= ch <= 'ۿ' for ch in text or '')
    latin = sum(ch.isascii() and ch.isalpha() for ch in text or '')
    return arabic > latin


def has_arabic(text):
    """Has a translation been written here.

    Any Arabic character is enough, and the majority test is wrong for this:
    `ملف PDF` and `رمز BIC/SWIFT` are finished translations that keep an
    acronym, so they hold more Latin letters than Arabic ones. Judging them
    by majority marked them untranslated and rewrote the same 32 records on
    every run - the script never settled, and the run's own report said 32
    terms "now Arabic" each time.
    """
    return any('؀' <= ch <= 'ۿ' for ch in text or '')


def _unquote(raw):
    """Decode a .po quoted string body."""
    return (raw.encode('utf-8').decode('unicode_escape')
            .encode('latin-1').decode('utf-8'))


def _parse_po(path):
    """msgid -> msgstr for the entries that carry a translation."""
    out, msgid, msgstr, mode = {}, None, None, None

    def flush():
        if msgid and msgstr:
            out.setdefault(msgid, msgstr)

    with open(path, encoding='utf-8') as handle:
        for line in handle:
            line = line.rstrip('\n')
            if line.startswith('msgid "'):
                flush()
                msgid, msgstr, mode = _unquote(line[7:-1]), '', 'id'
            elif line.startswith('msgstr "'):
                msgstr, mode = _unquote(line[8:-1]), 'str'
            elif line.startswith('"') and mode:
                chunk = _unquote(line[1:-1])
                if mode == 'id':
                    msgid += chunk
                else:
                    msgstr += chunk
            elif not line.strip():
                flush()
                msgid, msgstr, mode = None, None, None
    flush()
    return out


def upstream_arabic():
    """Every Arabic term Odoo itself ships, across all addons paths."""
    import odoo.addons
    roots = list(odoo.addons.__path__)
    terms = {}
    for root in roots:
        for dirpath, _dirs, files in os.walk(root):
            if os.path.basename(dirpath) != 'i18n':
                continue
            for name in files:
                if not (name.startswith('ar') and name.endswith('.po')):
                    continue
                try:
                    found = _parse_po(os.path.join(dirpath, name))
                except (OSError, UnicodeDecodeError):
                    continue
                for key, value in found.items():
                    if value.strip() and is_arabic(value):
                        terms.setdefault(key, value)
    return terms


def our_terms():
    """Every term -> Arabic pair in ar_terms.py, whatever dict it sits in.

    ar_terms.py groups them (TERMS, MORE, GATES, LABELS, ...) and the groups
    are presentational, so read them all. ``__builtins__`` is a dict too, and
    its values are not strings - hence the type check rather than a name one.
    """
    terms = {}
    for name, value in vars(ar_terms).items():
        if name.startswith('__') or not isinstance(value, dict):
            continue
        terms.update({k: v for k, v in value.items()
                      if isinstance(k, str) and isinstance(v, str)})
    return {k: v for k, v in terms.items() if is_arabic(v)}


def owners(env, model, ids):
    """res_id -> owning module, for the records named in ir_model_data."""
    if not ids:
        return {}
    env.cr.execute(
        "SELECT res_id, module FROM ir_model_data WHERE model = %s "
        "AND res_id IN %s", (model, tuple(ids)))
    return dict(env.cr.fetchall())


def run(env):
    upstream = upstream_arabic()
    ours = our_terms()
    print(f"{env.cr.dbname}: {len(upstream)} Arabic term(s) from Odoo's own "
          f"catalogues, {len(ours)} from ar_terms.py")

    targets = (
        ('ir.actions.act_window', 'name', ar_core_terms.ACTIONS, 'action'),
        ('ir.model', 'name', ar_core_terms.MODELS, 'model'),
        ('ir.model.fields', 'field_description', ar_core_terms.FIELDS, 'field'),
        # A selection value is the most visible layer of the three: it is what
        # a person picks in a dropdown, not something they only read.
        ('ir.model.fields.selection', 'name', ar_core_terms.SELECTION,
         'selection'),
        ('ir.actions.server', 'name', ar_core_terms.SERVER_ACTIONS, 'servact'),
        ('ir.actions.report', 'name', ar_core_terms.REPORTS, 'report'),
    )

    mine = {}
    for _model, _field, _dict, _label in targets:
        mine.update(_dict)

    total = {}
    for model, field, fallback, label in targets:
        table = env[model]._table
        # Only the records that actually read Latin. Scanning the whole table
        # through the ORM would map 20,000 field labels twice to find 1,500.
        env.cr.execute(
            f"""SELECT id,
                       {field} ->> 'en_US',
                       {field} ->> 'ar_001'
                  FROM {table}
                 WHERE coalesce({field} ->> 'ar_001', {field} ->> 'en_US') ~ '[A-Za-z]'"""
        )
        rows = env.cr.fetchall()
        owner = owners(env, model, [row[0] for row in rows])

        done = ours_count = deliberate = 0
        unknown = {}
        for rec_id, source, arabic_value in rows:
            # Already translated, acronym or not. Read the ar_001 column
            # itself rather than what the record displays: coalescing to
            # en_US cannot tell "no translation" from "translated to a term
            # that keeps a Latin acronym".
            if has_arabic(arabic_value):
                continue
            # Source already in Arabic, which ours are: nothing to do.
            if arabic_value is None and is_arabic(source or ''):
                continue
            if (owner.get(rec_id) or '').startswith(OURS):
                ours_count += 1
                continue
            source = (source or '').strip()
            if not source:
                continue
            if ar_core_terms.skips(source):
                deliberate += 1
                continue
            # The target's own dict first, then every other one: a term is the
            # same word whatever record carries it. "Salary Increase" is an
            # action title and a selection value, and translating it twice is
            # how the two drift apart.
            arabic = (upstream.get(source) or ours.get(source)
                      or fallback.get(source) or mine.get(source))
            if not arabic:
                unknown[source] = unknown.get(source, 0) + 1
                continue
            # field_description, ir.model.name and action name all translate
            # plainly, so the API takes {lang: value}. Never assign the field
            # in a language context: for a callable-translate field that
            # resyncs the source and destroys the English in the same write.
            env[model].browse(rec_id).update_field_translations(
                field, {'ar_001': arabic})
            done += 1

        env.cr.commit()
        total[label] = (done, ours_count, deliberate, unknown)
        print(f"  {label:7} {done:5} now Arabic, {ours_count:4} ours "
              f"(left to their catalogue), {deliberate:3} deliberately Latin")
        if unknown:
            print(f"    no Arabic yet - add to ar_core_terms.py ({len(unknown)}):")
            for source, count in sorted(unknown.items())[:40]:
                print(f"      {source}  ({count})")

    # Field labels are served from an ormcache keyed on the language
    # (ir.model.fields._get_fields_cached, cache='stable'), so a write that
    # does not invalidate it leaves the old English in place until the next
    # restart. There is no Registry.clear_cache in v20 - it is on the
    # transaction, by cache name.
    for cache_name in ('stable', 'default'):
        env.transaction.invalidate_ormcache(cache_name)
    env.cr.commit()
    still = sum(len(u) for _d, _o, _s, u in total.values())
    print(f"{env.cr.dbname}: done. {still} term(s) still without Arabic.")


run(env)  # noqa: F821  - env is the shell's
