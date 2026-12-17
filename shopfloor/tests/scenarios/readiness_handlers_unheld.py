"""items#r171's and r172's Givens (i1700), `local` handlers loaded after readiness_handlers_givens.py and so tried before
it, in the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service and its CLI adapter
contract): the item's `### cli adapter` block names the operation `notes.frobnicate` (r171 its operation table, r172
withheld), which the domain model does not hold and no model line of the item declares; beside it the item meets the
readiness bar as written (readiness_handlers_unexposed's REQUIREMENTS, its model line adding `notes.pin`, withheld), so
the operation is the one reason `work ready` refuses it. What `work ready` names the operation by (`SAYS`)."""
import sys

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
OPERATION = "notes.frobnicate"
TABLE = ('```toml\n[operations."%s"]\ncommand = "notes frobnicate"\n[operations."%s".parameters]\nnote = { positional '
         '= 1, example = "note-1" }\n```' % (OPERATION, OPERATION))


def _unexposed():
    """readiness_handlers_unexposed, the module of the fixture and of the requirements the item holds beside its block."""
    return next(m for m in sys.modules.values()
                if getattr(m, "__file__", "") and m.__file__.endswith("readiness_handlers_unexposed.py"))


def mine(step):
    """True when the step is of items' scenario of r171 or r172."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None \
        and bool({"r171", "r172"} & set(found.tags))


@W.local("GivenK")
def given_named(step):
    """`an operation o1`: named `notes.frobnicate`; `an operation table o1`: of it."""
    if not mine(step) or step.kind not in ("operation", "operation table"):
        return False
    _unexposed()._spec(step)
    if step.kind == "operation":
        step.context.setdefault("says", {})[step.names[0]] = OPERATION
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
@W.local("GivenNo")
def given_held(step):
    """`the item i1 holds the operation table o1` (r171) or `the operation o1` (r172): the item written with the
    requirements and a `### cli adapter` block withholding `notes.pin` and naming `notes.frobnicate`; that the domain
    model does not hold it and no model line of the item specifies it: so the fixture and the item are."""
    if not mine(step) or step.subject.startswith("the status "):
        return False
    if step.subject.startswith("the item ") and step.term in ("holds", "hold") and step.nps:
        unexposed = _unexposed()
        unexposed._spec(step)
        tabled = step.nps[0].startswith("the operation table ")
        block = "### cli adapter\n\nwithheld: [%s]" % ", ".join(
            [unexposed.OPERATION] + ([] if tabled else [OPERATION]))
        block += "\n\n" + TABLE if tabled else ""
        B.write_item(step, step.names[0], sections={"Requirements": unexposed.REQUIREMENTS + "\n\n" + block})
    return None
