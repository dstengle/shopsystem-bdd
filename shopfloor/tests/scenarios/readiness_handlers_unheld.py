"""items#r171's and r172's Givens (i1700), `local` handlers loaded after readiness_handlers_givens.py and so tried
before it, in the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service and its CLI
adapter contract): the item holds a notebook line the bar passes and a `### cli adapter` block that exposes (r171, an
operation table) or withholds (r172) the operation `notes.frobnicate` (the operation o2, or o1), which the domain
model does not hold and no model line of the item specifies. What `work ready` names the operation by (`SAYS`)."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

B = sys.modules["shop_backlog_world"]
W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
OPERATION = "notes.frobnicate"
LINE = ("### notebook\n\n#### [g10] An active note archived is retired\n- [r10] While a note is `active`, when the "
        "person archives the note, the notes service shall set the status of the note to `retired`.")
TABLE = ('```toml\n[operations."%s"]\ncommand = "notes frobnicate"\n[operations."%s".parameters]\nnote = { '
         'positional = 1 }\n```' % (OPERATION, OPERATION))
BLOCK = {"operation table": "### cli adapter\n\n" + TABLE,
         "operation": "### cli adapter\n\nwithheld: [%s]" % OPERATION}


def mine(step):
    """True when the step is of items' scenario of r171 or r172."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None \
        and bool({"r171", "r172"} & set(found.tags))


def _spec(step):
    """The fixture's spec over the repository's, once, its index naming the context `ex.com/prod/ctx`."""
    if step.context.get("unheld_spec"):
        return
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    lay.index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", lay.index.read_text(), count=1))
    step.context["unheld_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`an operation table o1`; `an operation o2`: named `notes.frobnicate`."""
    if not mine(step) or step.kind not in ("operation table", "operation"):
        return False
    _spec(step)
    if step.kind == "operation":
        step.context.setdefault("says", {})[step.names[0]] = OPERATION
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
@W.local("GivenNo")
def given_held(step):
    """`the item i1 holds the operation table o1` (or `the operation o1`): the item's notebook line and its cli adapter
    block exposing (or withholding) `notes.frobnicate`; the operation has the table, the domain model does not hold it
    and no model line of the item specifies it: so the fixture and the item are."""
    if not mine(step) or step.subject.startswith("the status "):
        return False
    if step.subject.startswith("the item ") and step.term in ("holds", "hold") and step.nps:
        kind = "operation table" if step.nps[0].startswith("the operation table ") else "operation"
        _spec(step)
        B.write_item(step, step.names[0], sections={"Requirements": LINE + "\n\n" + BLOCK[kind]})
    return None
