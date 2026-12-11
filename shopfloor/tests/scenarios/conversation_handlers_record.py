"""conversation's record context (b1042, quotes r5, directives r8), beside conversation_handlers.py: the scenario's
repository is the shop folder the session works in, its shop file `shop.toml` naming the record context, a bounded
context of its own in the folder of its name (its index file), as its `record` and listing it under `[contexts]`
(plumbing/shop_layout's `render`). The shop folder is made before the When's `work quote` or `work directive` runs from
it (`before_run`); the quote and the directive the run writes are read in the record context's shop directory
(`prefix`), and the Then `the record context r1 holds the quote q1` (`... the directive d1`) checks the file is there.

Each handler takes a step only in a scenario with a record context (`mine`)."""
import hashlib
import importlib.util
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
B, W, local, talk = C.B, C.W, C.local, C.talk


def mine(step):
    return any(" record context " in " %s " % text for text in W.scenario_texts(step))


def world(step):
    return talk(step).setdefault("record", {"shop": None, "context": None, "records": None})


@local("GivenK")
def given_instance(step):
    """`a shop folder s2` (the scenario's repository), `a record context r1` (a folder of its name in it)."""
    if not mine(step) or step.kind not in ("shop folder", "record context"):
        return False
    world(step)["shop" if step.kind == "shop folder" else "context"] = step.names[0]
    return None


@local("GivenDoes")
def given_does(step):
    """`the session s1 works in the shop folder s2` (the run starts in it), `the record context r1 records the shop
    folder s2` (the shop file of the shop folder names it its record): the shop folder made before the run."""
    if not mine(step) or step.term not in ("work", "record"):
        return False
    if step.term == "record":
        world(step)["records"] = step.names[0]
        step.context.setdefault("before_run", []).append(made)
    return None


def made(step):
    """The record context's folder, its index file, and the shop file naming it the record, committed."""
    name = world(step)["records"]
    index = _own("layout").default(step.repo / name).index
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text("---\nid: bounded-context/ex.com/prod/%s\n---\n# %s\n" % (name, name))
    shop_layout = _own("shop_layout")
    shop_layout.file(step.repo).write_text(shop_layout.render({name: name}, record=name))
    step.context["head"] = W.init(step.repo)


def prefix(step):
    """The record context's folder as a path prefix of the files the run writes (`r1/`), '' in no such scenario."""
    found = talk(step).get("record", {}).get("records")
    return "%s/" % found if found else ""


@local("ThenDoes")
def holds(step):
    """`the record context r1 holds the quote q1` (`... the directive d1`): its file in the record context's shop
    directory, its quotes or its directives."""
    if not mine(step) or step.term != "holds" or not step.text.startswith("the record context "):
        return False
    context, kept = step.names
    if kept in talk(step)["quotes"]:
        rel = talk(step)["quotes"][kept]
        want = "quotes"
    else:
        rel = directives().rel(kept, step)
        want = "directives"
    laid = _own("layout").located(step.repo / context)
    assert (step.repo / rel).resolve().parent == getattr(laid, want).resolve(), (step.text, rel)
    assert (step.repo / rel).is_file(), (step.text, rel)
    return None


def directives():
    return sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "conversation_handlers_directives.py")
                                                           .encode()).hexdigest()[:12]]
