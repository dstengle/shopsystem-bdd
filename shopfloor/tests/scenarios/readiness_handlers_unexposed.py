"""items#r167's and r168's Givens (i1431, i1668), `local` handlers loaded after readiness_handlers_givens.py and so
tried before it, in the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service and its
CLI adapter contract): the item's model line adds the operation `notes.pin` (the operation o1), which the domain model
does not hold, beside a notebook line that pins a note, and the item holds no `### cli adapter` block, so it neither
exposes nor withholds the operation; the index file's `cli:` as the Given says (`present` r167, `absent` r168), and in
r168 the item meeting the readiness bar as written. What `work ready` names the operation by (`SAYS`)."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
OPERATION = "notes.pin"
REQUIREMENTS = ("### notebook\n\n#### [g10] An active note pinned is kept\n- [r10] While a note is `active`, when the "
                "person pins the note, the notes service shall keep the note.\n\n### notes model\n\n```model\nservice "
                "notes\n  operation pin(note)  outcomes: done\n```\n\n- **pin** (verb, action) → operation notes.pin. "
                "Forms: pins, pinned. Frame: <actor> pins <note>.")


def mine(step):
    """True when the step is of items' scenario of r167 or r168."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None \
        and bool({"r167", "r168"} & set(found.tags))


def _spec(step):
    """The fixture's spec over the repository's, once, its index naming the context `ex.com/prod/ctx`."""
    if step.context.get("unexposed_spec"):
        return
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    lay.index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", lay.index.read_text(), count=1))
    step.context["unexposed_spec"] = True


@W.local("GivenK_A")
def given_cli(step):
    """`the cli of this bounded context is `absent``: the index file's `cli:` field says it."""
    if not mine(step) or not step.text.startswith("the cli of ") or not step.values:
        return False
    _spec(step)
    index = layout.located(step.repo).index
    text = re.sub(r"(?m)^cli: .*\n", "", index.read_text())
    index.write_text(re.sub(r"(?m)^(id: .*)$", r"\1\ncli: %s" % step.values[0].strip("`"), text, count=1))
    return None


@W.local("GivenK")
def given_named(step):
    """`a model line m1`; `an operation o1`: named `notes.pin`."""
    if not mine(step) or step.kind not in ("model line", "operation"):
        return False
    _spec(step)
    if step.kind == "operation":
        step.context.setdefault("says", {})[step.names[0]] = OPERATION
    return None


@W.local("GivenDoes")
@W.local("GivenDoesNot")
@W.local("GivenNo")
def given_held(step):
    """`the item i1 holds the model line m1`: the item's REQUIREMENTS, its model line adding `notes.pin` and no
    adapter block; the model line specifies the operation, the domain model does not hold it, the item holds no
    operation table of it and does not hold it, and it meets the readiness bar: so the fixture and REQUIREMENTS are."""
    if not mine(step) or step.subject.startswith("the status "):
        return False
    if step.subject.startswith("the item ") and step.term in ("holds", "hold") and step.nps \
            and step.nps[0].startswith("the model line "):
        _spec(step)
        B.write_item(step, step.names[0], sections={"Requirements": REQUIREMENTS})
    return None
