"""An item picked whose ids collide with its capability's keeps what it holds beside its lines once `work batch
start`'s pick renumbers them (batches r190, r191, r206, b764, b790), `work_queue_world.local`s each taking only a step of a scenario
of one of their groups (`mine`). A scenario's world is its group's (`WORLDS`), written before `work batch start`
(batches_world's BEFORE_START), so the Givens record nothing: the item i1 `ready`, its group and requirement ids `g1`
and `r1`, which its capability holds already (applying_handlers_model's `colliding`), beside a term of the context's own
pack `household` (g190, applying_handlers_pieces' block, readiness_world's passing line in work-queue), a table of
`notes.archive` (g191, notebook's line on the domain-model fixture, whose notes model holds the operation, as an item's
cli adapter block of an operation no model holds is not ready (items r171), and whose contract holds another table of
it before) or the term `the person` moved from shared to notes (g206, notebook's line). The Thens read the item's task branch, its workspace's (b874): the item's line applied under an id the pick gave it, in place
of `r1`, which the capability keeps, and what the item holds beside it (the pack's term under its `## Glossary`, the
contract's one table of `notes.archive`, notes' layer holding the term and shared's not)."""
import re
import sys
import tomllib
from pathlib import Path

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
parts = F.parts
requested = sys.modules["vocab"].vocab4.requested     # KEEPS: the spellings of keep
CONTRACT, PACK = "spec/adapters/cli.toml", "spec/packs/household.md"
NOTES, SHARED = "spec/vocabulary/notes.md", "spec/vocabulary/shared.md"
MOVED = "### moves\n\n- term `the person → actor the person` from shared to notes"
GROUPS = ("r190", "r191", "r206")


def _module(name):
    """An applying handler module, loaded after this one by the conftest's glob."""
    return next(m for m in list(sys.modules.values()) if (getattr(m, "__file__", None) or "").endswith("/" + name))


def _model():
    return _module("applying_handlers_model.py")


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "batches":
        return None
    return next((t for t in found.tags if t in GROUPS), None)


def _passing():
    R = sys.modules["shop_readiness_world"]
    return R.block("Title of i1", R.PASSING)


def _block(step, tag):
    """The item's `## Requirements`, under colliding ids, beside the domain-model fixture of g191 and g206: g191's
    notebook line and its table of the operation, which notes' model holds (items r171, i1700) and the fixture's
    contract holds another table of; g206's line and its term moved."""
    M = _model()
    if tag == "r190":
        pieces = _module("applying_handlers_pieces.py")
        return M.colliding(_passing() + "\n\n### %s pack\n\n%s" % (pieces.PACK, pieces.TERM))
    M.A.fixture(step)
    if tag == "r191":
        return M.colliding(M.NOTEBOOK % ("### cli adapter\n\n```toml\n%s\n```" % M.table("o1")))
    return M.colliding(M.NOTEBOOK % MOVED)


def build(step):
    """Before `work batch start`: the group's item i1, `ready`, written over the codified spec."""
    tag = group(step)
    if tag is None:
        return
    sys.modules["shop_readiness_world"].codify(step)
    sys.modules["shop_backlog_world"].write_item(step, "i1", status="ready",
                                                 sections={"Requirements": _block(step, tag)})


T.BEFORE_START.append(build)


# Each Given of these groups that reaches `given` (a Given a handler keyed by its kind takes first, "the item i1 meets
# this readiness bar", never does), by its template, its verb or attribute and the kinds of its things, as
# features/batches.feature says it: `build` writes what they describe, so each is only checked.
_SHARED = {("GivenK", "item", ()), ("GivenK_A", "status", ("item",)), ("GivenK", "capability", ()),
           ("GivenK", "batch", ()), ("GivenDoes", "holds", ("item", "requirement id")),
           ("GivenDoes", "holds", ("capability", "requirement id"))}
GIVENS = {"r190": _SHARED | {("GivenK", "term", ()), ("GivenK", "pack", ()), ("GivenDoes", "has", ("pack", "term")),
                             ("GivenDoes", "holds", ("item", "term"))},
          "r191": _SHARED | {("GivenK", "operation table", ()), ("GivenDoes", "holds", ("item", "operation table"))},
          "r206": _SHARED | {("GivenK", "term", ()), ("GivenK", "element", ()), ("GivenK", "module", ()),
                             ("GivenDoes", "mean", ("term", "element")), ("GivenDoes", "move", ("item", "term")),
                             ("GivenDoes", "holds", ("module", "element"))}}


def given(step):
    """A Given of these groups: what `build` writes before the When; one its group's entry of `GIVENS` does not hold
    refused, naming the step."""
    tag = group(step)
    if tag is None:
        return False
    key = (step.template, step.attribute or step.term, tuple(k for k, _ in parts(step)))
    if key not in GIVENS[tag]:
        raise AssertionError("batches_handlers_renumbered takes no Given %s of %s: %s" % (key, tag, step.text))


def _branch(step, rel):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    branches = T.git(step, "branch", "--list", "batch-*-b1", "--format=%(refname:short)").split()
    assert branches, (step.text, done.stdout, done.stderr)
    return T.git(step, "show", "%s:%s" % (branches[0], rel))


def renumbered(step, tag):
    """The item's line laid once on the batch's branch under an id other than `r1`, which the capability keeps."""
    R = sys.modules["shop_readiness_world"]
    capability, line = (("notebook", _model().NOTEBOOK.split("[r10] ")[1].split("\n")[1]) if tag != "r190"
                        else (R.CAPABILITY, R.PASSING))
    text = _branch(step, "spec/capabilities/%s.md" % capability)
    ids = re.findall(r"(?m)^### \[(r\d+)\] .*\n%s$" % re.escape(line), text)
    assert len(ids) == 1 and ids != ["r1"] and re.search(r"(?m)^### \[r1\] ", text), (ids, text)


def _pack(step):
    pieces = _module("applying_handlers_pieces.py")
    text = _branch(step, PACK)
    assert "## Glossary" in text and text.index("## Glossary") < text.index(pieces.TERM), text


def _contract(step):
    M = _model()
    text = _branch(step, CONTRACT)
    operation = tomllib.loads(text)["operations"][M.OPERATION]          # annotated by the lay with its lines
    note = operation["parameters"]["note"]
    assert operation["command"] == "notes archive" and note["positional"] == 1, text
    assert note["example"] == "o1" and text.count('[operations."%s"]' % M.OPERATION) == 1, text


def _module_term(step):
    target, source = _branch(step, NOTES).split("\n"), _branch(step, SHARED).split("\n")
    person = _model().PERSON
    assert target.count(person) == 1 and person not in source, (target, source)


# Each Then of these groups by its verb and the kinds of its things: what it reads.
THENS = {("keep", "pack"): _pack,
         ("has", ("pack", "term")): _pack,
         ("keep", "adapter contract"): _contract,
         ("holds", ("adapter contract", "operation table")): _contract,
         ("keep", "module"): _module_term,
         ("holds", ("module", "term")): _module_term}


def then(step):
    """The Thens of these groups: the item's line renumbered, and the Then's own check (`THENS`); a Then of no entry
    refused."""
    tag = group(step)
    if tag is None or "result" not in step.context:
        return False
    verb = "keep" if step.term in requested.KEEPS else {"have": "has", "hold": "holds"}.get(step.term, step.term)
    kinds = tuple(k for k, _ in parts(step))
    key = (verb, kinds[-1]) if verb == "keep" else (verb, kinds)     # a keep's subject re-keyed to its program
    if step.template != "ThenDoes" or key not in THENS:
        raise AssertionError("batches_handlers_renumbered takes no Then %s %s: %s" % (step.template, key, step.text))
    renumbered(step, tag)
    THENS[key](step)


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
for _template in ("ThenDoes", "ThenDoesNot"):
    W.local(_template)(then)
