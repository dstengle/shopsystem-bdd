"""drafting r148's world (i1665), taken by readiness's handlers: a group of the fixture's work-queue that restates a
0.29 id and has no requirement (a scaffold group as the 1.0.0 upgrade leaves one: its `Restates:` line and the old
line as an HTML comment), and `work line --retires work-queue#r1@0.29 <line>` run on a shaped item. Its Givens, When
and Thens are `local` handlers tried before readiness's own (this module sorts after theirs), each returning False on
a step of no scenario that says a group restates an id. The world modules are readiness's handlers', loaded before."""
import re
import sys

from plumbing import layout

W, B, R = (sys.modules[name] for name in ("shop_work_queue_world", "shop_backlog_world", "shop_readiness_world"))
local = W.local

GROUP, TITLE, OLD = "g5", "r1@0.29", "work-queue#r1@0.29"
SCAFFOLD = "### [%s] %s\nRestates: r1@0.29.\n<!-- r1@0.29: The old line of work start. -->\n\n" % (GROUP, TITLE)


def _restating(step):
    return R.mine(step) and "restating" in step.context


@local("GivenDoes")
def given_restates(step):
    """the requirement group r1 restates the requirement id r2; the requirement group r1 has no requirement; the
    capability c1 has the requirement group r1 (the fixture's work-queue, which the When writes the group into)."""
    if not R.mine(step):
        return False
    if step.term in ("restate", "restates") and step.subject.startswith("the requirement group "):
        step.context["restating"] = {"group": step.names[0], "id": step.names[-1]}
        step.context.setdefault("says", {}).update({step.names[0]: GROUP, step.names[-1]: OLD})
        return None
    if step.term == "has" and step.subject.startswith("the requirement group ") and step.nps == ["no requirement"]:
        step.context["empty"] = step.names[0]
        return None
    if step.term == "has" and step.subject.startswith("the capability ") and step.nps[0].startswith(
            "the requirement group "):
        return None
    return False


@local("WhenRuns")
def when_drafts(step):
    """`work line i1 --retires work-queue#r1@0.29 <line>`, the fixture's work-queue given the scaffold group g5."""
    if not _restating(step):
        return False
    assert step.context.get("empty") == step.context["restating"]["group"], "no Given said the group is empty"
    R.codify(step)
    path = layout.located(step.repo).capability(R.CAPABILITY)
    path.write_text(path.read_text().replace("## Not yet", SCAFFOLD + "## Not yet", 1))
    item = step.names[0]
    B.write_item(step, item, status="shaped")
    step.context["line"] = {"item": item, "options": dict(step.options), "restating": GROUP, "written": R.LINE}
    B.run_work(step, "line", B.ident(item), "--retires", OLD, R.LINE, **R.NO_INPUT)
    return None


def _group(step):
    """The item's group g5 in its block for work-queue, as text, the run having passed."""
    done = step.context["result"]
    assert done.returncode == 0, (done.stdout, done.stderr)
    rel = B.bind_written(step, step.context["line"]["item"])
    held = (step.repo / rel).read_text().split("\n## Requirements\n", 1)[1]
    block = held.split("### %s\n" % R.CAPABILITY, 1)[1]
    assert len(re.findall(r"(?m)^#### \[%s\] " % GROUP, block)) == 1, block
    assert "retired:" not in block, block       # a 0.29 id is no live requirement: nothing retired
    return block.split("#### [%s] %s\n" % (GROUP, TITLE), 1)[1].split("\n####", 1)[0]


@local("ThenDoes")
def then_restating(step):
    """holds the requirement r3 (the line under a fresh id, printed), the requirement group r1 has it (under g5's
    heading, titled as the scaffold group), keeps the requirement group r1 (g5 held once, nothing retired)."""
    if not _restating(step) or step.term not in ("holds", "has", "keep"):
        return False
    group = _group(step)
    if step.term in ("holds", "has"):
        found = re.search(r"(?m)^- \[(r[1-9]\d*)\] %s$" % re.escape(R.LINE), group)
        assert found, group
        assert "%s#%s" % (R.CAPABILITY, found.group(1)) in step.context["result"].stdout, step.context["result"].stdout
    return None
