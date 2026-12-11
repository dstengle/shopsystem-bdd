"""items#r131's and r132's Givens (i1426), `local` handlers loaded after readiness_handlers_givens.py and so tried
before it, in the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service): the item
holds a group of notebook, `g10`, that joins no operation, its one line acting on a node of a declared graph. Of r131
the notes module declares the graph of `notes.add` (the graph declaration g1), held by notebook's `g1`, whose `r1`
requests `notes.file` (the requirement r4 and the replied operation r3), and the item's line replies to a refusal of
`notes.file` and requests `notes.archive` (the operation o1); of r132 the module declares the graph of
`notes.archive` (g1, of the operation o2) and the item's line completes a request to archive a note (the operation
outcome o1). What `work ready` names the group and the graph declaration by (`SAYS`)."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
CAPABILITY, MEMBER, FENCE = "notebook", "### [g1] A note added is filed\n", "```model\n"
# {requirement id: (the operation its graph is declared of, whether notebook's g1 joins it, the item's line)}
WORLDS = {
    "r131": ("notes.add", True, ("If the notes service refuses the request to file a note, then the notes service "
                                 "shall archive the note.")),
    "r132": ("notes.archive", False, ("While a note is `active`, when the person archives the note, "
                                      "the notes service shall complete the request.")),
}
GROUP = "%s#g10" % CAPABILITY


def mine(step):
    """The requirement id of items' scenario of r131 or r132 the step is of, else None."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    if requested.capability(step.request.node) != "items" or found is None:
        return None
    return next((t for t in found.tags if t in WORLDS), None)


def _spec(step, rid):
    """The fixture's spec over the repository's, once: the graph of its world's operation declared in the notes
    module, and notebook's g1 joining it in r131's world."""
    if step.context.get("graph_spec"):
        return
    import spec_modules
    operation, joined, _ = WORLDS[rid]
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    lay.index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", lay.index.read_text(), count=1))
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert FENCE in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(FENCE, FENCE + "graph %s\n\n" % operation, 1))
    if joined:
        path = lay.capability(CAPABILITY)
        assert MEMBER in path.read_text(), path.read_text()
        path.write_text(path.read_text().replace(MEMBER, MEMBER + "graph: %s\n" % operation))
    step.context["graph_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a graph declaration g1`: named `graph <operation>`; `a requirement group r1`: the item's group; any other
    thing of the world (a requirement, an operation, a replied operation, an operation outcome) its world says."""
    rid = mine(step)
    if rid is None or step.kind == "item":
        return False
    _spec(step, rid)
    says = step.context.setdefault("says", {})
    if step.kind == "graph declaration":
        says[step.names[0]] = "graph %s" % WORLDS[rid][0]
    elif step.kind == "requirement group":
        says[step.names[0]] = GROUP
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
@W.local("GivenNo")
def given_held(step):
    """`the item i1 holds the requirement group r1`: the item's block of notebook, g10 holding the world's line; every
    other relation of the world (joins no operation, has, requests, holds, reaches) its world says."""
    rid = mine(step)
    if rid is None or step.subject.startswith(("the status ",)):
        return False
    if step.subject.startswith("the item ") and step.term in ("holds", "hold"):
        _spec(step, rid)
        text = "### %s\n\n#### [g10] A note acted on in a graph\n- [r10] %s" % (CAPABILITY, WORLDS[rid][2])
        B.write_item(step, step.names[0], sections={"Requirements": text})
    return None
