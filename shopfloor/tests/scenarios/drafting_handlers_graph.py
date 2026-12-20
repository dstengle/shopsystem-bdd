"""drafting's requirement group joined to an operation's graph (r138, i1260): in readiness_world's codified spec, the
requirement group r1 work-queue's live `g1` and the operation o1 `queue.start`; `work line <item> --graph
work-queue#g1 queue.start` run on the item, written at the When with no lines; and the Thens read the item as
committed: its block of work-queue holding the pair under its `graph:` line. Of r140 (i1263), the requirement group
r1 `work-queue#g9`, which neither work-queue nor the item holds, the same command refused: the Thens of the refusal
(an error exit, no usage error, the item as it was, nothing committed) and the group it names. Each a `local`
handler that takes a step of r138's or r140's scenario (`mine`) and returns False on any other."""
import re
import sys

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
R = sys.modules["shop_readiness_world"]
local = W.local
GROUP, OPERATION = "g%d" % 1, "queue.start"     # the fixture's group ids, which the groups upgrade leaves (i1776)
ABSENT = "g%d" % 9      # a group neither the capability nor the item holds (r140)
PAIR = "graph: [%s %s]" % (GROUP, OPERATION)


def _tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return set(found.tags) if sys.modules["vocab"].origin(step.request.node) == "drafting" and found else set()


def mine(step):
    """True when the step is of drafting's scenario of r138 or r140."""
    return bool({"r138", "r140"} & _tags(step))


def refused(step):
    """True when the step is of drafting's scenario of r140."""
    return "r140" in _tags(step)


@local("GivenK")
@local("GivenDoesNot")
@local("GivenDoes")
def given_named(step):
    """a requirement group, an operation, an item, and of r140 that no capability nor the item holds the group: what
    the When writes."""
    return None if mine(step) else False


@local("WhenRuns")
@local("WhenRequests")
def join(step):
    """`work line <item> --graph work-queue#g1 queue.start` (of r140 `work-queue#g9`; the request re-keyed by the
    CLI contract)."""
    if not mine(step):
        return False
    item = step.context["joined"] = re.search(r"\bthe item (i\d+)", " ".join(W.scenario_texts(step))).group(1)
    R.codify(step)
    step.context["before"] = B.write_item(step, item, status="shaped").read_text()
    group = ABSENT if refused(step) else GROUP
    B.run_work(step, "line", B.ident(item), "--graph", "%s#%s" % (R.CAPABILITY, group), OPERATION, **R.NO_INPUT)
    return None


@local("ThenDoes")
def kept(step):
    """the requirement group r1 joins the operation o1, the item i1 holds the requirement group r1, the drafting
    service keeps the item i1: the item's block of work-queue, as committed, says the pair."""
    if not mine(step):
        return False
    if refused(step):
        return _refused(step)
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    rel = step.context["items"][step.context["joined"]]
    text = W.git(step.repo, "show", "HEAD:%s" % rel)
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    found = re.search(r"(?ms)^### %s\n(.*?)(?=^### |\Z)" % re.escape(R.CAPABILITY), text)
    assert found is not None and PAIR in found.group(1).split("\n"), (step.text, text)
    return None


def _refused(step):
    """r140: refuses this request (an error exit, no usage error, the item as it was, nothing committed); names the
    requirement group r1, `work-queue#g9`, in what `work` printed."""
    done = step.context["result"]
    if step.term in ("refuses", "refuse"):
        rel = step.context["items"][step.context["joined"]]
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert (step.repo / rel).read_text() == step.context["before"], step.text
        assert W.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"], step.text
        return None
    if step.term in ("names", "name") and "requirement group" in step.text:
        said = done.stdout + done.stderr
        assert "%s#%s" % (R.CAPABILITY, ABSENT) in said, (step.text, said)
        return None
    return False
