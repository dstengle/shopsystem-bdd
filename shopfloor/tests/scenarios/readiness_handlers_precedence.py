"""items#r135-r138's Givens (i1522), `local` handlers loaded after readiness_handlers_givens.py and so tried before it,
in the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service): each requirement of the
scenario a line of notebook on the archiving of a note (`WORLDS`), one the Givens say the item holds in the item's
block, any other a live one of notebook. The line r2 keeps an active note that carries a tag, and the If lines r1, r3
and r4 refuse the request: in r135 and r136 each in some of r2's states (they override it), in r137 and r138 in its
every state (they cover it), each by another condition, so that no other check of the bar refuses the item.
The line r5 is of another trigger in the first two, and in the last two an If line over r2 in some of its states only.
`work ready` names each line by its requirement id, kept under `says`."""
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
CAPABILITY = "notebook"
REFUSE = ", if the person archives the note, then the notes service shall refuse the request."
KEPT = ("While a note is `active` and the note carries a tag, when the person archives the note, the notes service shall "
        "keep the note.")
OVERRIDING = {
    "r1": "While a note is `active` and the note carries a tag and the priority of the note is `high`" + REFUSE,
    "r2": KEPT,
    "r3": "While the priority of a note is `high`" + REFUSE,
    "r4": "While the priority of a note is `low`" + REFUSE,
    "r5": "While a note is `draft`, when the person labels the note with a tag, the notes service shall keep the note.",
}
COVERING = {
    "r1": "While a note is `active`" + REFUSE,
    "r2": KEPT,
    "r3": "While a note carries a tag" + REFUSE,
    "r4": "While a note is not `draft`" + REFUSE,
    "r5": "While the priority of a note is `high`" + REFUSE,
}
OF = ("r1", "r3", "r4", "r5")
# {requirement id: (its lines, the ones the item holds)}
WORLDS = {"r135": (OVERRIDING, ("r2",)), "r136": (OVERRIDING, OF), "r137": (COVERING, ("r2",)), "r138": (COVERING, OF)}


def mine(step):
    """The requirement id of items' scenario of r135-r138 the step is of, else None."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    if requested.capability(step.request.node) != "items" or found is None:
        return None
    return next((t for t in found.tags if t in WORLDS), None)


def _groups(lines, names, level, first):
    """The groups of the lines `names`, each its own, its ids numbered from `first` by the line's own number."""
    return "\n\n".join("%s [g%d] The line %s of the scenario\n- [r%d] %s" % (
        level, first + int(n[1:]), n, first + int(n[1:]), lines[n]) for n in names)


def _world(step, rid):
    """The fixture's spec over the repository's, once, with the scenario's live lines in notebook, and what `work
    ready` names each line by: a live line numbered from 20, an item's from 30, past every live one."""
    if step.context.get("precedence_spec"):
        return
    lines, held = WORLDS[rid]
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    path = lay.capability(CAPABILITY)
    path.write_text(path.read_text().rstrip("\n") + "\n\n" + _groups(
        lines, [n for n in lines if n not in held], "###", 20) + "\n")
    step.context.setdefault("says", {}).update(
        {n: "%s#r%d" % (CAPABILITY, (30 if n in held else 20) + int(n[1:])) for n in lines})
    step.context["precedence_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a requirement r1`: the world laid, which says what each requirement is."""
    rid = mine(step)
    if rid is None or step.kind != "requirement":
        return False
    _world(step, rid)
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given_held(step):
    """`the item i1 holds the requirement r2`: the item written with its lines, r2 one of them; `the requirement r1
    overrides (covers) the requirement r2`, or does not, and the item meets the readiness bar: so the lines are."""
    rid = mine(step)
    if rid is None or step.term not in ("holds", "hold", "overrides", "override", "covers", "cover", "meets", "meet"):
        return False
    if step.term in ("holds", "hold"):
        lines, held = WORLDS[rid]
        assert step.names[-1] in held, step.text
        text = "### %s\n\n%s" % (CAPABILITY, _groups(lines, held, "####", 30))
        B.write_item(step, step.names[0], sections={"Requirements": text})
    return None


@W.local("ThenDoesNot")
def then_unnamed(step):
    """`the backlog service does not name the requirement r5`: what the run printed does not hold its id."""
    if mine(step) is None or step.term != "name":
        return False
    done, word = step.context["result"], step.context["says"][step.names[-1]]
    assert word not in done.stdout + done.stderr, (step.text, word, done.stdout, done.stderr)
    if mine(step) in ("r137", "r138"):      # refused for the covered line alone
        assert len([x for x in done.stderr.splitlines() if x.startswith("  ")]) == 1, done.stderr
    return None
