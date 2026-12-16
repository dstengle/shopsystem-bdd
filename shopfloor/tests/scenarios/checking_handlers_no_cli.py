"""Handlers of checking's scenario of a bounded context with no command line (r225, i1668), each a
`work_queue_world.local` that takes only a step of that scenario (`mine`). The world is the domain-model fixture's spec
and features (tests/scripts/fixtures/domain-model/: the notes service and its CLI adapter contract), its index file
saying `cli: absent`, and the contract without the table of `notes.archive` (the operation o1), which the domain model
holds: in a context with a command line `spec check` fails it by v_a1 (and v_a3, its program not being here), in one
with none the adapter rules do not apply. The When runs `spec check`; the Then reads its exit."""
import re
import shutil
import sys

import adapter_tables
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
OPERATION = "notes.archive"


def mine(step):
    """True when the step is of checking's scenario of r225."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "checking" and found is not None and "r225" in found.tags


def world(step):
    return step.context.setdefault("no_cli", {"cli": "present"})


def given(step):
    """`the cli of this bounded context is `absent``: the index file's field; the operation o1, the domain model
    holding it and no adapter contract holding its table: the world as the When writes it."""
    if not mine(step):
        return False
    if step.text.startswith("the cli of ") and step.values:
        world(step)["cli"] = step.values[0].strip("`")
    else:
        world(step)


def build(step):
    """The fixture's spec and features, the index's `cli:` as the Given says, notes.archive's table taken out."""
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    text = lay.index.read_text()
    lay.index.write_text(re.sub(r"(?m)^language: ", "cli: %s\nlanguage: " % world(step)["cli"], text, count=1))
    contract = lay.adapter_contracts / "cli.toml"
    held = contract.read_text()
    assert adapter_tables.table(held, OPERATION), held
    contract.write_text(adapter_tables.without(held, OPERATION))


def runs(step):
    """`the person validates this specification`: `spec check` on the world."""
    if not mine(step) or step.term != "`spec check`":
        return False
    build(step)
    step.context["result"] = step.run("spec", "check")


def then_completes(step):
    """`the specification service completes this request`: `spec check` finds nothing."""
    if not mine(step) or "result" not in step.context:
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenNo"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_completes)
