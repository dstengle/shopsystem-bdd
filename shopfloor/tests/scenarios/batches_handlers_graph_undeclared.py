"""A ready item holding a group that joins an operation with no graph declaration, reopened at opening naming the group
and the operation (batches r377, i1263): beside readiness_world's codified spec, the item i1 holds the passing line in
its own group and the pair of work-queue's live group `g1` (the requirement group r1) and `queue.start` (the operation
o1, which the fixture declares no graph of) under its block's `graph:` line, as `work line --graph work-queue#g1
queue.start` writes it; that pair alone keeps it from meeting the bar. `work batch start`, and the Thens that the
line of its reopening names the group and the operation. The handlers are put first in their keys' chains and take
only the steps of r377's scenario."""
import sys

B, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
GROUP, OPERATION = "work-queue#g1", "queue.start"
NAMED = {"requirement group": GROUP, "operation": OPERATION}


def first(template, term):
    """`four` of batches, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and "r377" in found.tags


@first("GivenK", "operation")
@first("GivenK", "requirement group")
@first("GivenDoes", "join")
@first("GivenDoes", "joins")
@first("GivenDoesNot", "meet")
@first("GivenNo", "graph declaration")
@first("GivenDoes", "has")
def given_world(step):
    """an operation o1 with no graph declaration, a requirement group r1 that joins it, the item not meeting the bar:
    what the item's pair, written at `holds`, makes so."""
    return None if mine(step) else False


@first("GivenDoes", "holds")
@first("GivenDoes", "hold")
def holds(step):
    """the item i1 holds the requirement group r1: the item written with the passing line and the pair."""
    (k1, item), (k2, _) = parts(step)
    if not mine(step) or (k1, k2) != ("item", "requirement group"):
        return False
    R = sys.modules["shop_readiness_world"]
    R.codify(step)
    title = step.context.get("item_fields", {}).get(item, {}).get("title", "Title of %s" % item)
    block = R.block(title, R.PASSING).replace("\n\n####", "\n\ngraph: [g1 %s]\n\n####" % OPERATION, 1)
    B.write_item(step, item, sections={"Requirements": block})


@first("ThenDoes", "names")
@first("ThenDoes", "name")
def then_names(step):
    """the batches service names the requirement group r1 (the operation o1): the line `work batch start` printed of
    the item's reopening names it."""
    if not mine(step):
        return False
    k, _ = parts(step)[-1]
    done = step.context["result"]
    assert done.returncode == 0, (done.stdout, done.stderr)
    said = [line for line in done.stdout.splitlines() if line.startswith("%s " % B.ident("i1")) and "-> shaped" in line]
    assert said and NAMED[k] in said[0], (step.text, NAMED[k], done.stdout)
