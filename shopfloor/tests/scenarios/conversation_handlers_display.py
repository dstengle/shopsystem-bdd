"""items r103-r105 (b870), beside conversation_handlers.py: a message that mentions an item (`See b1 for it.`) or a
batch (`See batch-1 for it.`), the item written titled `Title of i1` when it exists and the batch holding it, displayed
with `work display --message`; and the Thens on what it printed: the message as written with each title beside its
id, a title no item has (`A title of no item`) not printed, and the message unchanged. The titles t1 and t2 a Given
gives the item are its one title, whichever names it. Items r113 and r116 (b17): a context request (`See q1 for it.`,
written by conversation_handlers_requests) and a requirement (`See widgets#r2 for it.`, its group written into the
capability file `widgets` titled with its group title). Items r118 and r119 (b1176): a message holding a code block or
a code span with an item's id in it (`shop work show b1`), the id left as written."""
import hashlib
import importlib.util
import re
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
four = sys.modules["shop_world_four"].four
B, W = C.B, C.W
OTHER = "A title of no item"
CAPABILITY = "widgets"      # the capability file a requirement group is written into
CODE = {"code span": "Run `shop work show %s` for it.", "code block": "Run this:\n```\nshop work show %s\n```\nfor it."}
LONG = "Title of %s, long enough that a session displays it cut short beside the id of its item"


def shown(step):
    """What the scenario keeps of the display: each message's mentions, the items that do not exist."""
    return step.context.setdefault("display", {"mentions": {}, "absent": set()})


def _ours(step):
    """A step of a scenario in which a session displays a message."""
    if "display" not in step.context and any(" displays the message " in t for t in W.scenario_texts(step)):
        shown(step)
    return "display" in step.context


@four("GivenDoes", "mention", "items")
def mentions(step):
    """`the message m1 mentions the item i1` (the batch b1)."""
    if not _ours(step) or " mentions the " not in step.text:
        return False
    shown(step)["mentions"][step.names[0]] = step.nps[0] if step.nps else step.text.split(" mentions ")[1]
    return None


@four("GivenK", "requirement", "items")
@four("GivenK", "requirement group", "items")
@four("GivenK", "group title", "items")
@four("GivenK", "first mention", "items")
@four("GivenK", "short title", "items")
@four("GivenK", "item id", "items")
@four("GivenK", "code block", "items")
@four("GivenK", "code span", "items")
def made(step):
    """`a first mention f1`, `a short title s2`, `an item id i2`: made by what the Givens say of it."""
    return None if _ours(step) else False


@four("GivenDoes", "has", "items")
@four("GivenDoesNot", "has", "items")
def has_title(step):
    """`the item i1 has the title t1` (does not have the title t3): t1 is its title, t3 another; `the item i1 has the
    first mention f1` (the short title s2, the item id i2): the item the first mention, short title or id is of."""
    if not _ours(step):
        return False
    if re.search(r" has the (requirement|group title) ", step.text):
        group = shown(step).setdefault("groups", {}).setdefault(step.names[0], {})
        group["title" if " group title " in step.text else "line"] = step.names[-1]
        if " group title " in step.text:
            shown(step).setdefault("titles", {})[step.names[-1]] = "Title of %s" % step.names[-1]
        return None
    if " the title " in step.text:
        shown(step).setdefault("titles", {})[step.names[-1]] = OTHER if " not " in step.text else "Title of i1"
        return None
    if not re.search(r" has the (first mention|short title|item id) ", step.text):
        return False
    shown(step).setdefault("of", {})[step.names[-1]] = step.names[0]
    shown(step).setdefault("owner", {})[step.names[-1]] = " ".join(sys.modules["shop_world_four"].parts(step)[0])
    return None


@four("GivenDoes", "holds", "items")
@four("GivenDoes", "follow", "items")
@four("GivenDoes", "exist", "items")
@four("GivenDoesNot", "exist", "items")
def held(step):
    """`the batch b1 holds the item i1`, `the item i1 exists` (does not exist), `the short title s2 follows the first
    mention f1`: the display's When writes them; `the message m1 holds the first mention f1`: the message mentions the
    item the first mention is of (`the item i1 has the first mention f1`), twice."""
    if not _ours(step):
        return False
    code = re.search(r" holds the (code block|code span) ", step.text)
    if code:        # the message mentions the item i1 only inside its code
        shown(step)["mentions"][step.names[0]] = "the item i1"
        shown(step)["code"] = (code.group(1), step.names[1])
        return None
    if " holds the first mention " in step.text:
        shown(step)["mentions"][step.names[0]] = "the %s" % shown(step)["owner"][step.names[1]]
        shown(step)["twice"] = True
    return None


def message(step, name):
    """The message's text: `See <id> for it.`, the id of the item or the batch it mentions; ` Then <id> again.` after
    it when the message holds a first mention of the item."""
    thing = shown(step)["mentions"][name]
    number = int(re.sub(r"^\D+", "", thing.split()[-1]))
    ident = "batch-%d" % number if "batch" in thing else _ident(thing)
    if "code" in shown(step):
        return CODE[shown(step)["code"][0]] % ident
    if thing.startswith("the requirement "):
        ident = "%s#r%d" % (CAPABILITY, number)
    return "See %s for it.%s" % (ident, " Then %s again." % ident if shown(step).get("twice") else "")


def _ident(thing):
    """The id a message mentions the thing by: an item's file name (`b1`), a context request's (`q1`)."""
    name = thing.split()[-1]
    return R().ident(name) if "context request" in thing else B.ident(name)


def R():
    return sys.modules["shop_names_requests"]       # conversation_handlers_requests


def _batch(step, name, items):
    batch_plan = C.batch_plan
    number = int(re.sub(r"^\D+", "", name))
    tasks = [batch_plan.Task("t%d" % at, B.ident(item), "pending", "batch-%d-%s" % (number, B.ident(item)))
             for at, item in enumerate(items, 1)]
    found = batch_plan.Batch("batch-%d" % number, "batch/ex.com/prod/ctx/batch-%d" % number, "building", "main",
                             "0" * 40, "batch-%d" % number, None, tasks)
    path = step.repo / batch_plan.rel_of(step.repo, found.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(batch_plan.render(found))


def _capability(step):
    """The capability file of each requirement group the Givens give: its group `### [g<n>] Title of <group title>`
    holding its requirement `- [r<n>] ...`, the requirement's number the scenario's."""
    groups = shown(step).get("groups", {})
    if not groups:
        return
    text = ["---", "kind: capability", "---", "", "# Widgets", ""]
    for at, (name, group) in enumerate(sorted(groups.items()), 1):
        text += ["### [g%d] %s" % (at, shown(step)["titles"].get(group.get("title"), "A group of %s" % name)),
                 "- [r%s] The widget service shall return a widget." % re.sub(r"^\D+", "", group["line"]), ""]
    path = _own("layout").located(step.repo).capability(CAPABILITY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(text))


@four("WhenRuns", "`work display`", "items")
def display(step):
    """The session displays the message: every item the scenario names written (titled `Title of i1`, or LONG when the
    scenario speaks of a short title) unless a Given says it does not exist, each batch holding the items the Givens
    say it holds, then `work display --message <text>`."""
    if not _ours(step):
        return False
    texts = W.scenario_texts(step)
    items = sorted({n for t in texts for n in re.findall(r"\bthe item (i\d+)\b", t)}
                   | {m.split()[-1] for m in shown(step)["mentions"].values() if m.startswith("the item ")})
    gone = {n for t in texts for n in re.findall(r"\bthe item (i\d+) does not exist\b", t)}
    for name in items:
        if name not in gone:
            title = LONG % name if any("short title" in t for t in texts) else "Title of %s" % name
            B.write_item(step, name, title=title, status="shaped")
        elif B.item_rel(step.context, name):        # an item an earlier Given wrote: taken out again
            (step.repo / B.item_rel(step.context, name)).unlink(missing_ok=True)
            step.context["items"].pop(name)
    for name in sorted({n for t in texts for n in re.findall(r"\bthe context request (c\d+)\b", t)}):
        R().request(step, name, LONG % name if any("short title" in t for t in texts) else "Title of %s" % name)
    for name in sorted({n for t in texts for n in re.findall(r"\bthe batch (b\d+)\b", t)}):
        held = [n for t in texts for n in re.findall(r"\bthe batch %s holds the item (i\d+)\b" % name, t)]
        shown(step).setdefault("held", {})[name] = held
        _batch(step, name, held)
    _capability(step)
    said = next(n for n in step.names if n in shown(step)["mentions"])
    shown(step)["said"] = message(step, said)
    B.index(step)       # run as backlog_world's run_work, without its writing every item the scenario names
    step.context["head"] = W.init(step.repo)
    step.context["result"] = step.run("work", "display", "--message", shown(step)["said"])
    return None


def _printed(step):
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    return done.stdout


@four("ThenPrints", "`work`", "items")
@four("ThenPrintsNot", "`work`", "items")
def printed(step):
    """`work` prints the message m1 (its id kept, the words around it too) or the title t1; not the title t3."""
    if not _ours(step) or "said" not in shown(step):
        return False
    out, name = _printed(step), step.names[-1]
    if re.search(r" short title of the (item|context request) ", step.text) or " the item id " in step.text or " number of items " in step.text:
        return _counted(step, out, name)
    if name in shown(step)["mentions"] and "code" in shown(step):
        assert out.rstrip("\n") == shown(step)["said"], (step.text, out)
        return None
    if name in shown(step)["mentions"]:
        want = shown(step)["said"].split(" for it.")[0]
        assert out.startswith(want) and "for it." in out, (step.text, out)
        return None
    title = shown(step)["titles"][name]
    assert (title in out) == (step.template == "ThenPrints"), (step.text, out)
    return None


def _counted(step, out, name):
    """`work` prints one short title of the item i1 that follows the first mention f1 (LONG cut to 59 characters and
    an ellipsis, right after the item's id at its first mention, its later mention bare), the item id i2 (the id of the
    item i1 has it, beside the batch's id), the number of items in the batch b1 (`3 items`)."""
    if " number of items " in step.text:
        assert "%d items" % len(shown(step)["held"][name]) in out, (step.text, out)
        return
    if " the item id " in step.text:
        assert re.search(r"\(.*\b%s\b.*\)" % B.ident(shown(step)["of"][name]), out), (step.text, out)
        return
    item = step.names[0]
    short = (LONG % item)[:59] + "\u2026"
    ident = _ident(step.text.split(" that follows ")[0])
    assert out.count(short) == 1 and LONG % item not in out, (step.text, out)
    assert out.startswith('See %s "%s" for it.' % (ident, short)), (step.text, out)
    assert "Then %s again." % ident in out, (step.text, out)


@four("ThenDoesNot", "change", "items")
@four("ThenDoesNot", "rewrite", "items")
def unchanged(step):
    """`work` does not change the message m1: it printed the message as written, and changed no file."""
    if not _ours(step) or "said" not in shown(step):
        return False
    if step.names[-1] in shown(step).get("code", ()):     # the code as written: the item's id with no title beside it
        code = re.search(r"`[^`]+`|```\n.*?\n```", shown(step)["said"], re.DOTALL).group(0)
        assert code in _printed(step) and "Title of i1" not in _printed(step), (step.text, _printed(step))
        return None
    assert _printed(step).splitlines()[0] == shown(step)["said"], (step.text, _printed(step))
    return None
