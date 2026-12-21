"""items' Givens of an item's requirement that relates a thing to itself or compares a value with itself (r190, r191;
i1810), `local` handlers loaded after readiness_handlers_givens.py and so tried before it, in the domain-model fixture's
spec (tests/scripts/fixtures/domain-model/: the notes service) with a note's relations to a note and a tag's name: the
item's one line, notebook's r10, says three such clauses (s1, s2, s3), whose words `work ready` names each by, and one
of two things (s4), which it does not name (`WORLDS`)."""
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
CAPABILITY = "notebook"
CARRIES = "  relations: carries → tag (many)\n"
RELATED = ("follows", "cites", "mirrors")
TERMS = "".join("- **%s** (verb, state) → relation note.%s. Forms: %s, %s. Frame: <from> %s <to>.\n" % (
    verb, said, said, past, said) for verb, said, past in (
        ("follow", "follows", "followed"), ("cite", "cites", "cited"), ("mirror", "mirrors", "mirrored")))
NAME = "- **name** (attribute) → attribute tag.name.\n"
# {requirement id: the clauses of the item's line, by the name the scenario gives each}
WORLDS = {
    "r190": {"s1": "a note follows the note", "s2": "the note cites the note", "s3": "the note does not mirror the note",
             "s4": "the note carries a tag"},
    "r191": {"s1": "the status of a note is the same as the status of the note",
             "s2": "the priority of the note is the same as the priority of the note",
             "s3": "the name of a tag is the same as the name of the tag", "s4": "the note carries the tag"},
}


def mine(step):
    """The requirement id of items' scenario of r190 or r191 the step is of, else None."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    if requested.capability(step.request.node) != "items" or found is None:
        return None
    return next((t for t in found.tags if t in WORLDS), None)


def _spec(step):
    """The fixture's spec over the repository's, once, with the relations and the terms the lines use."""
    if step.context.get("self_spec"):
        return
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    import spec_modules
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert CARRIES in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(CARRIES, CARRIES + "".join(
        "  relations: %s → note (many)\n" % said for said in RELATED), 1))
    words = next(p for p in lay.spec.glob("vocabulary/*.md") if p.stem == "notes")
    words.write_text(words.read_text().rstrip("\n") + "\n" + TERMS + NAME)
    step.context["self_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a requirement r1`: the item's line; `a self-relation s1`: the words of its clause."""
    rid = mine(step)
    if rid is None or step.kind == "item":
        return False
    _spec(step)
    name = step.names[0]
    step.context.setdefault("says", {})[name] = "%s#r10" % CAPABILITY if step.kind == "requirement" else WORLDS[rid][name]
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given_held(step):
    """`the item i1 holds the requirement r1`: the item written with its line; the item meets the readiness bar, and the
    requirement has a self-relation or not: so the line is."""
    rid = mine(step)
    if rid is None or step.term not in ("holds", "hold", "has", "have", "meets", "meet"):
        return False
    if step.term in ("holds", "hold"):
        text = "### %s\n\n#### [r10] A note of itself\nWhile %s, when the person archives the note, the notes service " \
               "shall keep the note." % (CAPABILITY, " and ".join(WORLDS[rid].values()))
        B.write_item(step, step.names[0], sections={"Requirements": text})
    return None
