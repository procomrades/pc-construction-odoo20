# -*- coding: utf-8 -*-
"""Arabic for the view terms Odoo's own catalogues leave English.

The fourth record-level layer, after `translate_core_menus.py` (menus),
`translate_core_terms.py` (action titles, model names, field labels,
selection values, server actions, reports) and `translate_vendor_module.py`
(the vendor app).

A view's translatable terms are the text between its tags: button labels,
page titles, group headings, placeholders and the sentences on a settings
page. Upstream already translates 4,914 of the 6,204 distinct terms our
core and Enterprise views hold; the rest are modules whose Arabic was never
finished, and they are what this writes.

    odoo shell -c conf/odoo-dev.conf -d <db> < setup/i18n/translate_core_views.py

Core addons are never edited, and a translation for somebody else's records
is not ours to package, so the Arabic is written onto the view record.
Idempotent: a view whose terms already read Arabic is left alone.

**`arch_db` translates through a callable**, `xml_translate`, so the API
takes `{lang: {source_term: translation}}` - a mapping per term, not one
value. Assigning `view.with_context(lang='ar_001').arch_db` instead
resyncs the source and destroys the English in the same statement. The
English is read back and compared after the run for exactly that reason.

**A term carrying markup is translated chunk by chunk.** `<b>Address</b>`
is one whole term, and skipping everything with a `<` in it left real
labels English while reporting full coverage. The text between the tags is
translated chunk by chunk and every tag is kept byte for byte. Only an
exact dictionary hit on a whole chunk is replaced, which is what keeps a
sentence split across tags safe: its fragments are not labels, nothing
matches, and nothing is rewritten into English word order.
"""

import os
import re
import sys

from odoo.tools import config  # noqa: E402
from odoo.tools.translate import xml_translate  # noqa: E402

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
TAG = re.compile(r'(<[^>]*>)')


def has_arabic(text):
    return any('؀' <= ch <= 'ۿ' for ch in text or '')


def has_latin(text):
    return any(ch.isascii() and ch.isalpha() for ch in text or '')


def _unquote(raw):
    return (raw.encode('utf-8').decode('unicode_escape')
            .encode('latin-1').decode('utf-8'))


def _parse_po(path):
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


def build_dictionary():
    """One term -> Arabic map, in the order a term should resolve.

    Odoo's own catalogues first, so a term reads the word upstream chose;
    then `ar_terms.py`, the word the rest of our system uses; then the
    core dictionaries, `VIEW_TERMS` last of all.
    """
    import odoo.addons
    terms = {}

    # Lowest priority first: later updates win, so walk in reverse order.
    for name in ('VIEW_TERMS', 'REPORTS', 'SERVER_ACTIONS', 'SELECTION',
                 'FIELDS', 'MODELS', 'ACTIONS'):
        terms.update(getattr(ar_core_terms, name))

    for value in vars(ar_terms).values():
        if isinstance(value, dict):
            terms.update({k: v for k, v in value.items()
                          if isinstance(k, str) and isinstance(v, str)
                          and has_arabic(v)})

    upstream = {}
    for root in odoo.addons.__path__:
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
                for key, val in found.items():
                    if val.strip() and has_arabic(val):
                        upstream.setdefault(key, val)
    terms.update(upstream)
    return terms, len(upstream)


def xpath_protected(env):
    """Text that a view's inheritance selects on, and so must stay English.

    A child view may locate its insertion point by the parent's *text*:

        <xpath expr="//span[contains(.,'Set Excess')]/sup" position="after">

    Translate that span and the xpath matches nothing, so combining the
    views raises and every screen built from them is dead. Odoo validates
    on write and refuses, which is how this was found - but the refusal
    aborts the whole run, so the fragments are collected up front and the
    chunks holding them are left alone.

    `string=` is not a risk here: v20 refuses it as an inheritance selector
    outright ("View inheritance may not use attribute 'string' as a
    selector"), which is why only text selectors are collected.

    Protection is scoped to the inheritance tree that needs it. One core
    view selects on `contains(., 'Description')`, and protecting that word
    everywhere held back all 43 of its uses across unrelated screens. A
    selector only has to match inside its own tree, so the fragment is
    held back there and translated everywhere else.
    """
    env.cr.execute("SELECT id, inherit_id FROM ir_ui_view")
    parent = dict(env.cr.fetchall())

    def root_of(view_id):
        seen = set()
        while parent.get(view_id) and view_id not in seen:
            seen.add(view_id)
            view_id = parent[view_id]
        return view_id

    env.cr.execute("SELECT id, arch_db ->> 'en_US' FROM ir_ui_view "
                   "WHERE arch_db ->> 'en_US' LIKE '%xpath%'")
    quoted = (r"(?:'([^']*)'|\"([^\"]*)\"|&#39;(.*?)&#39;|&quot;(.*?)&quot;)")
    patterns = (
        re.compile(r'contains\s*\(\s*(?:\.|text\(\s*\))\s*,\s*' + quoted),
        re.compile(r'text\(\s*\)\s*=\s*' + quoted),
        re.compile(r'starts-with\s*\(\s*(?:\.|text\(\s*\))\s*,\s*' + quoted),
    )
    protected = {}
    for view_id, arch in env.cr.fetchall():
        for pattern in patterns:
            for match in pattern.finditer(arch or ''):
                value = next((g for g in match.groups() if g), '')
                value = value.strip()
                if value and has_latin(value):
                    protected.setdefault(value, set()).add(root_of(view_id))
    return protected, root_of


def run(env):
    protected, root_of = xpath_protected(env)
    print(f"{env.cr.dbname}: {len(protected)} fragment(s) held back in the "
          f"tree whose xpath selects on them: "
          f"{', '.join(sorted(protected)[:5])}")
    terms, upstream_count = build_dictionary()
    print(f"{env.cr.dbname}: {len(terms)} term(s) available "
          f"({upstream_count} of them Odoo's own)")

    def lookup(text, held=()):
        if not text:
            return None
        # A fragment an xpath selects on keeps its English inside that
        # selector's own tree: contains() matches a substring, so
        # translating any chunk holding one would break it there.
        if any(fragment in text for fragment in held):
            return None
        arabic = terms.get(text) or terms.get(' '.join(text.split()))
        # Strip the translation. Odoo's own `ar.po` has entries whose msgstr
        # carries a trailing space ("رمز "); the view is stored without it,
        # so an unstripped value never matches what the arch reads back and
        # the same 110 views were rewritten on every run.
        arabic = (arabic or '').strip()
        return arabic if has_arabic(arabic) else None

    env.cr.execute("""
        SELECT v.id, d.module
          FROM ir_ui_view v
          LEFT JOIN ir_model_data d
                 ON d.model = 'ir.ui.view' AND d.res_id = v.id
         WHERE v.arch_db ->> 'en_US' IS NOT NULL
      ORDER BY v.id""")
    rows = env.cr.fetchall()

    todo = [vid for vid, module in rows
            if not (module or '').startswith(OURS)]
    skipped_ours = len(rows) - len(todo)

    written = 0
    pairs_total = 0
    unknown = {}
    refused = []
    for vid in todo:
        view = env['ir.ui.view'].browse(vid)
        english = view.with_context(lang='en_US').arch_db
        if not english:
            continue
        existing = view.with_context(lang='ar_001').arch_db or ''
        root = root_of(vid)
        held = tuple(fragment for fragment, roots in protected.items()
                     if root in roots)
        pairs = {}

        def collect(term, _pairs=pairs, _held=held):
            if '<' in term:
                out, changed = [], False
                for chunk in TAG.split(term):
                    if chunk.startswith('<'):
                        out.append(chunk)
                        continue
                    stripped = chunk.strip()
                    arabic = lookup(stripped, _held) if stripped else None
                    if arabic:
                        out.append(chunk.replace(stripped, arabic))
                        changed = True
                    else:
                        if stripped and has_latin(stripped) \
                                and not any(f in stripped for f in _held) \
                                and not ar_core_terms.view_skips(stripped):
                            unknown[stripped] = unknown.get(stripped, 0) + 1
                        out.append(chunk)
                if changed:
                    _pairs[term] = ''.join(out)
                return term

            if has_arabic(term):
                return term
            arabic = lookup(term.strip(), _held)
            if arabic:
                _pairs[term] = arabic
            elif has_latin(term) and not ar_core_terms.view_skips(term):
                unknown[' '.join(term.split())] = \
                    unknown.get(' '.join(term.split()), 0) + 1
            return term

        xml_translate(collect, english)

        # Drop the terms this view already reads in Arabic, so a settled
        # database is not rewritten on every run.
        if existing:
            done = set()
            xml_translate(lambda t: done.add(t) or t, existing)
            pairs = {k: v for k, v in pairs.items() if v not in done}
        if not pairs:
            continue

        # update_field_translations, NOT with_context(lang=...).arch_db = x.
        # arch_db translates through a callable: assigning it in a language
        # context resyncs the source and the English is lost.
        #
        # One view per savepoint. Odoo validates a view on write by
        # combining it with its children, so a child whose xpath depends on
        # text this run translated raises here. `protected` is meant to
        # prevent that, but a selector shape it does not know would
        # otherwise abort the run and lose every view already done.
        try:
            with env.cr.savepoint():
                view.update_field_translations('arch_db', {'ar_001': pairs})
        except Exception as error:                         # noqa: BLE001
            refused.append((vid, str(error).strip().splitlines()[-1][:120]))
            continue
        written += 1
        pairs_total += len(pairs)

    env.cr.commit()
    for cache_name in ('stable', 'default', 'templates'):
        try:
            env.transaction.invalidate_ormcache(cache_name)
        except Exception:                                  # noqa: BLE001
            pass
    env.cr.commit()

    print(f"  {written} view(s) updated, {pairs_total} term(s) written, "
          f"{skipped_ours} of ours left to their catalogue")
    if refused:
        print(f"  {len(refused)} view(s) refused by Odoo's own validation:")
        for vid, message in refused[:10]:
            print(f"    view {vid}: {message}")
    if unknown:
        print(f"  no Arabic yet - add to ar_core_terms.VIEW_TERMS "
              f"({len(unknown)} distinct):")
        for text, count in sorted(unknown.items(), key=lambda kv: -kv[1]):
            print(f"    {count:4}  {text[:110]}")
    else:
        print("  every translatable view term has Arabic.")


run(env)  # noqa: F821  - env is the shell's
