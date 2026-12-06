"""items r103-r105 (b870), beside conversation_handlers.py: a message that mentions an item (`See b1 for it.`) or a
batch (`See batch-1 for it.`), the item written titled `Title of i1` when it exists and the batch holding it, displayed
with `work display --message`; and the Thens on what it printed: the message as written with each title beside its
id, a title no item has (`A title of no item`) not printed, and the message unchanged. The titles t1 and t2 a Given
gives the item are its one title, whichever names it."""
import hashlib
import importlib.util
import re
import sys

S = sys.modules["vocab"]


def _own(name):
    """The plugin's plumbing module `name` of this checkout, whichever `plumbing` the run imported first."""
    key = "shop_plumbing_%s" % name
    if key not in sys.modules:
        spec = importlib.util.spec_from_file_location(key, S.SCRIPTS / "plumbing" / ("%s.py" % name))
        sys.modules[key] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules[key])
    return sys.modules[key]


HERE = _own("layout").located(_own("plugin_home").PLACE).scenarios
C = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "conversation_handlers.py").encode()).hexdigest()[:12]]
four = sys.modules["shop_world_four"].four
B, W = C.B, C.W
OTHER = "A title of no item"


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


@four("GivenDoes", "has", "items")
@four("GivenDoesNot", "has", "items")
def has_title(step):
    """`the item i1 has the title t1` (does not have the title t3): t1 is its title, t3 another."""
    if not _ours(step) or " the title " not in step.text:
        return False
    shown(step).setdefault("titles", {})[step.names[-1]] = OTHER if " not " in step.text else "Title of i1"
    return None


@four("GivenDoes", "holds", "items")
@four("GivenDoes", "exist", "items")
@four("GivenDoesNot", "exist", "items")
def held(step):
    """`the batch b1 holds the item i1`, `the item i1 exists` (does not exist): the display's When writes them."""
    if not _ours(step):
        return False
    return None


def message(step, name):
    """The message's text: `See <id> for it.`, the id of the item or the batch it mentions."""
    thing = shown(step)["mentions"][name]
    number = int(re.sub(r"^\D+", "", thing.split()[-1]))
    return "See %s for it." % ("batch-%d" % number if "batch" in thing else B.ident(thing.split()[-1]))


def _batch(step, name, item):
    batch_plan = C.batch_plan
    number = int(re.sub(r"^\D+", "", name))
    task = batch_plan.Task("t1", B.ident(item), "pending", "batch-%d-%s" % (number, B.ident(item)))
    found = batch_plan.Batch("batch-%d" % number, "batch/ex.com/prod/ctx/batch-%d" % number, "building", "main",
                             "0" * 40, "batch-%d" % number, None, [task])
    path = step.repo / batch_plan.rel_of(step.repo, found.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(batch_plan.render(found))


@four("WhenRuns", "`work display`", "items")
def display(step):
    """The session displays the message: every item the scenario names written (titled `Title of i1`) unless a Given
    says it does not exist, each batch holding the first, then `work display --message <text>`."""
    if not _ours(step):
        return False
    texts = W.scenario_texts(step)
    items = sorted({n for t in texts for n in re.findall(r"\bthe item (i\d+)\b", t)})
    gone = {n for t in texts for n in re.findall(r"\bthe item (i\d+) does not exist\b", t)}
    for name in items:
        if name not in gone:
            B.write_item(step, name, title="Title of %s" % name, status="shaped")
        elif B.item_rel(step.context, name):        # an item an earlier Given wrote: taken out again
            (step.repo / B.item_rel(step.context, name)).unlink(missing_ok=True)
            step.context["items"].pop(name)
    for name in sorted({n for t in texts for n in re.findall(r"\bthe batch (b\d+)\b", t)}):
        _batch(step, name, items[0])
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
    if name in shown(step)["mentions"]:
        want = shown(step)["said"].split(" for it.")[0]
        assert out.startswith(want) and "for it." in out, (step.text, out)
        return None
    title = shown(step)["titles"][name]
    assert (title in out) == (step.template == "ThenPrints"), (step.text, out)
    return None


@four("ThenDoesNot", "change", "items")
@four("ThenDoesNot", "rewrite", "items")
def unchanged(step):
    """`work` does not change the message m1: it printed the message as written, and changed no file."""
    if not _ours(step) or "said" not in shown(step):
        return False
    assert _printed(step).splitlines()[0] == shown(step)["said"], (step.text, _printed(step))
    return None
