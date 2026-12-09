"""Handlers of batches' lines of a task's refused finishes in a row (r289, r290, i1330): a task whose finish is refused
at most twice in a row for one reason repaired, and the item of one refused a third time parked, naming the reason.
Each `the task t1 has the refused finish r2` is one refusal in a row of the task's finish, the last of them the When's:
batches_handlers_driven's When runs `work batch advance --json` once for each before it over its batch whose tests
fail (one reason), then once more. The repair is that module's Then; here the park and the reason it names, which
the advance takes itself (`park item`) and batch.js passes on in its result."""
import sys

import batch_refusals
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g289", "g290"}
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driven", {})       # batches_handlers_driven's, whose When reads it


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused finish")
@first("GivenK", "reason")
def introduced(step):
    """`a refused finish r2`, `a reason r2`: made by the When's refusals, which the task's `has` counts."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the refused finish r2`: one more refusal in a row of the task's finish; `the refused finish r1
    has the reason r2`: the reason of the latest, the When's, which the advance gives (batch_refusals' `reason`)."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("task", "refused finish"):
        world(step).setdefault("refused finishes", []).append(n2)
        return None
    if (k1, k2) == ("refused finish", "reason"):
        world(step)["reason"] = n2
        return None
    return False


def _reason(step):
    """The reason of the task's refusals in a row: that of each refused advance before the When's, one and the same."""
    earlier = world(step).get("earlier") or []
    assert earlier and all(s["instruction"] == "finish task" and s["refused"] for s in earlier), (step.text, earlier)
    found = {batch_refusals.reason(s["refused"], s.get("failed tests") or ()) for s in earlier}
    assert len(found) == 1 and next(iter(found)), (step.text, found)
    return found.pop()


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: after the task's two refusals repaired, the advance took `work batch park` of
    the item at the third, the item `needs-input` with the refusal's reason as its question."""
    if not mine(step):
        return False
    found = world(step)["step"]
    b = B.ident(step.names[-1])
    park = [t for t in found["steps taken"] if t.startswith("park item: shop work batch park %s %s " % (
        T.batch_name(step, next(iter(step.context["given"]["batch"]))), b))]
    assert park, (step.text, found)
    assert B.status_of(step, b) == "needs-input", (step.text, found)
    world(step)["park"] = park[0]


@first("ThenDoes", "name")
def names(step):
    """`the driver names the reason r2`: the park's question, the item's question, names the reason of the refusals,
    and batch.js passes each park the advance took on in its result."""
    if not mine(step):
        return False
    reason = _reason(step)
    assert reason in world(step).get("park", ""), (step.text, reason, world(step).get("park"))
    item = (step.repo / B.item_rel(step.context, "i1")).read_text()
    assert reason in item, (step.text, reason, item)
    source = WORKFLOW.read_text(encoding="utf-8")
    assert "startsWith('park item: ')" in source and "parked" in source, (
        step.text, "batch.js does not pass on the parks the advance took")
