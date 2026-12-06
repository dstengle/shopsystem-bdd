"""What each entry of the rule and the construct catalogues says beside what the grammar and model.lp give it (b370):
its purpose and the items it came by and was changed by, kept in the plugin's `grammar/catalogue-entries.toml` (one
table `[rules.<code>]` or `[constructs.<code>]`: `purpose`, `since`, `changed`, and of a warning a new bounded context
expects at its stage its `remedy`, what clears it, which `spec check` prints beside the warning's row: b1170, checking
r184), which `spec rules --write` and `spec constructs --write` write into each entry as `- Purpose:`, `- Since:`,
`- Changed:` and `- Remedy:`, and the header line naming
whose items they are (the plugin's context, from its `spec/index.md`). An entry the file has no table of is written
with none of these lines, which `spec check` fails (model_catalogue: v_c2, v_c3)."""
import re
import tomllib
from functools import cache

from plumbing import plugin_home

PLUGIN = plugin_home.PLACE
DATA = plugin_home.CATALOGUE_ENTRIES


@cache
def _data(_stamp):
    return tomllib.loads(DATA.read_text()) if DATA.is_file() else {}


def data():
    """{"rules": {code: {...}}, "constructs": {code: {...}}} as the file gives them."""
    return _data(DATA.stat().st_mtime_ns if DATA.is_file() else 0)


def lines(catalogue, code):
    """The entry's `- Purpose:`, `- Since:`, `- Changed:` and `- Remedy:` lines (catalogue "rules" or "constructs")."""
    return said(data().get(catalogue, {}).get(code, {}))


def said(found):
    """The `- Purpose:`, `- Since:`, `- Changed:` and `- Remedy:` lines of one entry's table."""
    out = ["- Purpose: %s" % found["purpose"]] if found.get("purpose") else []
    out += ["- Since: %s" % found["since"]] if found.get("since") else []
    out += ["- Changed: %s" % ", ".join(found["changed"])] if found.get("changed") else []
    out += ["- Remedy: %s" % found["remedy"]] if found.get("remedy") else []
    return out


def remedies():
    """{code: remedy} of each rule the file gives a remedy."""
    return {code: found["remedy"] for code, found in data().get("rules", {}).items() if found.get("remedy")}


def owner(root=None):
    """The context whose items Since: and Changed: name, `<owner>/<product>/<context name>`: the context at `root`
    that keeps the catalogue, else the one the plugin is developed in (b1020)."""
    from plumbing import layout
    index = layout.located(PLUGIN if root is None else root).index
    found = re.search(r"^id: bounded-context/(\S+)$", index.read_text(), re.MULTILINE) if index.is_file() else None
    return found.group(1) if found else "?"


def header(root=None):
    return ("Each entry says its purpose, the item it came by (Since:) and the items that changed it (Changed:); "
            "Since: and Changed: name items of `%s`, kept in `%s`." % (owner(root), plugin_home.relative(DATA)))
