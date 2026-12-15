"""items r144 and r145 (i1616), beside conversation_handlers.py: the item that overflows the names limit, the names
limit of items (`Title of i<n>`, of its status and rated above the scenario's own) written before it in the backlog's
rank order, and one that does not, the only open item; and the Then that the SessionStart hook named the names
listing, the plugin's `shop` by its scripts path with `work names`. conversation_handlers' `names_hook` writes the
overflowing items (`overflowing`)."""
import hashlib
import importlib.util
import shlex
import sys
from pathlib import Path

S = sys.modules["vocab"]


def _own(name):
    """The plugin's plumbing module `name` of this checkout, whichever `plumbing` the run imported first."""
    key = "shop_plumbing_%s" % name
    if key not in sys.modules:
        spec = importlib.util.spec_from_file_location(key, S.SCRIPTS / "plumbing" / ("%s.py" % name))
        sys.modules[key] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules[key])
    return sys.modules[key]


HERE = Path(__spec__.origin).resolve().parent     # this file's folder, whose files vocab.load_handlers named (i1440)
C = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "conversation_handlers.py").encode()).hexdigest()[:12]]
sys.modules["shop_names_world"] = sys.modules[__name__]
local, talk = C.local, C.talk
LIMIT = 50      # the names limit (spec/vocabulary/tracking.md)
FIRST = 101     # the first item written before an overflowing one: `i101`, file b101


@local("GivenDoes")
@local("GivenDoesNot")
def overflows(step):
    """`the item i1 overflows the names limit` and its negation: kept until the session starts."""
    if step.term != "overflow":
        return False
    talk(step).setdefault("overflows", {})[step.names[0]] = step.template == "GivenDoes"
    return None


def overflowing(step, items):
    """When an item of `items` overflows the names limit: LIMIT items of its status (shaped when no Given gives one),
    rated above the scenario's (D15's medium ratings), so each comes before it in the backlog's rank order."""
    over = [name for name in items if talk(step).get("overflows", {}).get(name)]
    if not over:
        return
    status = step.context.get("item_fields", {}).get(over[0], {}).get("status") or "shaped"
    for n in range(FIRST, FIRST + LIMIT):
        C.B.write_item(step, "i%d" % n, status=status, value="high-value", urgency="high-urgency", size="small")


@local("ThenPrints")
def names_listing(step):
    """`work` notifies the session of the names listing: a line of the hook's output names what prints it."""
    if not step.context.get("conversation") or "the names listing" not in step.nps[:1]:
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    command = "python3 %s work names" % shlex.quote(str(C.plugin_home.script("shop")))
    assert command in done.stdout, (step.text, command, done.stdout)
    return None
