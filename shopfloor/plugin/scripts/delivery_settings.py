"""`work settings set <setting> <value>` (b462, batches r84-r86): one setting of `.shop/delivery.toml` set in its own
table (toml_edit: every comment and other key kept) and committed. The delivery settings form is the settings the
plugin reads there, each under its table and of its type (`FORM`): `base`, `batch_size`, `batch.push`, `batch.tests`,
`batch.worktrees`, `batch.rules`, `review.size`, `review.checks`, `code.rules`, `prices.<model>`,
`agents.<role>`, the agent model of an agent role or a table of its agent model, effort and plugin agent,
`nodes.<service>.<operation>`, a node setting, such a table for a graph node that runs a plugin agent (agent_models,
i1224, i1459), and `context_checks.<name>`, a context check, which paths of the shop's other contexts this one's tests
check and what runs those tests (batch_watched, i1840); a setting named otherwise is refused naming the setting, and a value not of its type naming the value (`setting`, `value`). `problems`, the keys of
a settings file's text outside the form; `code_rules`, the code rules a settings file holds (b1206): `layout` and
`size`, the plugin's rules for its own code, which it applies to a context only where its settings name them."""
import math
import tomllib
from pathlib import Path

from agent_models import (
    DEFAULTS,
    NODE_FORM,
    ROLE_FORM,
    agent_nodes,
    conforms,
    node_conforms,
)
from measure_cost import FIELDS
from plumbing import layout, shop_files, toml_edit
from plumbing.shop_files import Refused


def _count(v):
    return isinstance(v, int) and not isinstance(v, bool) and v >= 1


def _text(v):
    return isinstance(v, str)


def _texts(v):
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _price(v):
    # isfinite is asked of a float alone: it raises OverflowError on an int past a float's range
    return (isinstance(v, dict) and set(v) == set(FIELDS)
            and all(isinstance(x, (int, float)) and not isinstance(x, bool) and x >= 0
                    and (isinstance(x, int) or math.isfinite(x)) for x in v.values()))


CONTEXT_CHECKS = "context_checks"
CONTEXT_CHECK = ("a table of watches, a list of folders or file globs below the top level of the repository, and tests, "
                 "a command")


def is_context_check(v):
    """Whether `v` is a context check (batch_watched, i1840): its `watches`, one or more relative paths that stay below
    the top level, and its `tests`, a command of a word or more."""
    return (isinstance(v, dict) and set(v) == {"watches", "tests"} and _texts(v["watches"]) and bool(v["watches"])
            and all(w.strip() and not w.startswith("/") and ".." not in w.split("/") for w in v["watches"])
            and _text(v["tests"]) and bool(v["tests"].strip()))


# each setting: (its table, its key) -> (what its value is, the check of it)
FORM = {((), "base"): ("a text", _text), ((), "batch_size"): ("a whole number of 1 or more", _count),
        (("batch",), "push"): ("a text", _text), (("batch",), "tests"): ("a text", _text),
        (("batch",), "worktrees"): ("a text", _text), (("batch",), "rules"): ("a list of texts", _texts),
        (("review",), "size"): ("a whole number of 1 or more", _count),
        (("review",), "checks"): ("a list of texts", _texts), (("code",), "rules"): ("a list of texts", _texts),
        **{(("agents",), role): (ROLE_FORM, conforms) for role in DEFAULTS}}
PRICE = ("a table of %s, finite numbers of 0 or more" % ", ".join(FIELDS), _price)
NODE = (NODE_FORM, node_conforms)
BARE = (conforms,)     # the checks of a setting whose value may be given as its bare name
# the tables whose keys the person names: a model, an operation, a context check
OPEN = {"prices": PRICE, "nodes": NODE, CONTEXT_CHECKS: (CONTEXT_CHECK, is_context_check)}
NAMES = ["base", "batch_size", "batch.push", "batch.tests", "batch.worktrees", "batch.rules",
         "review.size", "review.checks", "code.rules", "prices.<model>", "agents.<%s>" % "|".join(DEFAULTS), "nodes.<service>.<operation>",
         "%s.<name>" % CONTEXT_CHECKS]
TABLES = ("batch", "review", "code", "prices", "agents", "nodes", CONTEXT_CHECKS)


def code_rules(data):
    """The code rules of a settings file's data (`batch_git.delivery`): its `[code] rules`, each a text; none when it
    names none (b1206)."""
    code = data.get("code")
    found = code.get("rules", []) if isinstance(code, dict) else []
    return [r for r in found if isinstance(r, str)] if isinstance(found, list) else []


def rel(root):
    """The path of the delivery settings of `root`, as text from its context folder (b1043)."""
    lay = layout.of(root)
    return lay.relative(lay.delivery)


def setting(root, name):
    """(table, key, (what, check)) of a setting's name, `batch_size`, `review.checks`, `prices.<model>` or
    `nodes.<service>.<operation>`, its operation one the graph adapter contract binds to a plugin agent."""
    first, _, rest = name.partition(".")
    table, _, key = (first, ".", rest) if first in OPEN else name.rpartition(".")
    table = tuple(table.split(".")) if table else ()
    if first in OPEN and key and (first != "nodes" or key in (agent_nodes(root) or ())):
        return table, key, OPEN[first]
    if (table, key) not in FORM:
        raise Refused("{names} is no setting the plugin reads in %s (%s)" % (rel(root), ", ".join(NAMES)),
                      reason="setting outside the delivery settings form", names=["setting:%s" % name])
    return table, key, FORM[(table, key)]


def value(name, text, form):
    """The value `text` gives a setting, a TOML literal (`7`, `["a", "b"]`, `{ input = 1.0, ... }`) or, of a text
    setting, the text as it is; refused naming the value when it is not of the setting's type."""
    what, check = form
    try:
        found = tomllib.loads("v = %s\n" % text)["v"]
    except tomllib.TOMLDecodeError:
        found = None
    if check is _text and not isinstance(found, str) or check in BARE and found is None:
        found = text
    if found is None or not check(found):
        raise Refused("{names} is not %s, as %s is read" % (what, name),
                      reason="setting value outside the delivery settings form", names=["setting value:%s" % text])
    return found


def problems(text):
    """The settings of a settings file's text outside the form, each as `<table>.<key>` (empty when it conforms)."""
    data = tomllib.loads(text)
    out = []
    for key, v in data.items():
        if isinstance(v, dict) and key in TABLES:
            for sub, w in v.items():
                form = OPEN.get(key) or FORM.get(((key,), sub))
                if form is None or not form[1](w):
                    out.append("%s.%s" % (key, sub))
        elif ((), key) not in FORM or not FORM[((), key)][1](v):
            out.append(key)
    return out


def set_setting(root, name, text):
    table, key, form = setting(root, name)
    if text is None:
        raise Refused("{names} needs its value", reason="no setting value", names=["setting:%s" % name])
    found = value(name, text, form)
    path = Path(root) / rel(root)
    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    try:
        after = toml_edit.with_key(before, table, (key,), found)
    except (tomllib.TOMLDecodeError, ValueError) as why:
        raise Refused("%s: %s" % (rel(root), why)) from None
    shop_files.committed(root, [rel(root)], "work settings set: %s = %s" % (name, toml_edit.literal(found)),
                         lambda: (path.parent.mkdir(parents=True, exist_ok=True), path.write_text(after)))
    print("%s: %s = %s" % (rel(root), name, toml_edit.literal(found)))
    return 0


def cmd_settings(args):
    return set_setting(args.root, args.setting, args.value)


def add_parser(sub):
    p = sub.add_parser("settings", help="set a setting of .shop/delivery.toml in its own table, and commit it")
    cmds = p.add_subparsers(dest="settings_cmd", required=True)
    s = cmds.add_parser("set", help="set one setting of .shop/delivery.toml (%s) and commit it" % ", ".join(NAMES))
    s.add_argument("setting", help="the setting: %s" % ", ".join(NAMES))
    s.add_argument("value", nargs="?", help="its value as TOML (7, [\"a\", \"b\"]); a text setting's may be the bare text")


COMMANDS = {"settings": cmd_settings}
