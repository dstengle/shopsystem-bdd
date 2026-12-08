"""Handlers of batches' transition line of a conflict between two task branches (r273, i1248): the later task repaired
with the file and the earlier task's branch when the submit is refused. Over batches_world's batch and
batches_handlers_branches' kept changes of `src/shared.txt`: the kept change the workspace holds (batches_handlers_settle's
`held`) is the earlier item's (`i92`), its task first in plan order, and the kept change that cites the scenario's item
the later task's. The When leaves the batch as the reply does, `work batch review` refused naming the conflicting file,
then runs `work batch advance --json`; the Thens bind the task and the branch the step returned (`the item i1 has the
task t1`, `the workspace w1 has the branch b2`) and read the repair, which batch.js dispatches to the task's
implementer with the file and the branch to merge."""
import json
import sys

import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g273"}
EARLIER = "i92"              # the earlier item, as batches_handlers_settle's and _conflict's
PATH = "src/shared.txt"      # batches_handlers_branches' shared file
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driven_conflict", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "submit")
def given_submit(step):
    """`the batches service submits the batch b1`: the request the When's reply is on."""
    if not mine(step):
        return False
    world(step)["request"] = step.term


def _earlier(step):
    """The earlier item in the batch, the kept change each workspace holds its own, and its task first in plan order;
    every task the scenario names is the later item's, the item a kept change cites."""
    given = step.context.setdefault("given", {})
    batch = next(iter(given.get("batch") or {"b1": {}}))
    B.write_item(step, EARLIER, title="an item whose change conflicts", status="in-batch")
    given.setdefault("item", {})[EARLIER] = {"batch": batch}
    for commit in step.context.get("settle", {}).get("held", {}).values():
        T.given(step, "commit", commit)["item"] = EARLIER
    later = next(c.get("item") for c in given["commit"].values() if c.get("item") != EARLIER)
    tasks = {"_%s" % EARLIER: {"batch": batch, "item": EARLIER, "status": "done"}}
    for name in T.named(step, "task"):
        tasks[name] = {"batch": batch, "item": later, "status": "done"}
    tasks.update(given.get("task", {}))
    given["task"] = tasks


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to submit the batch b1 with the `conflicting kept change` reason`: the
    batch made with both kept changes on their items' branches, `work batch review` refused, then the advance."""
    if not mine(step):
        return False
    T.prepare(step)
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
    _earlier(step)
    T.ensure_batch(step)
    batch_git.trees_dir(step.repo)
    n = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    refused = T.run_batch(step, "review", n)
    assert refused.returncode != 0, (step.text, refused.stdout)
    world(step)["refusal"] = refused.stdout + refused.stderr
    done = T.run_batch(step, "advance", n, "--json")
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["step"] = json.loads(done.stdout)["content"]


def _step(step):
    found = world(step).get("step")
    assert found is not None, step.text
    return found


@first("ThenDoes", "has")
def has(step):
    """`the item i1 has the task t1`: the step's task is the item's, the later one; `the workspace w1 has the branch
    b2`: the branch to merge is the branch of the earlier item, whose workspace holds the kept change."""
    if not mine(step):
        return False
    (k1, one), (k2, other) = parts(step)
    found, n = _step(step), T.batch_name(step, "b1")
    if (k1, k2) == ("item", "task"):
        assert found["task"] and found["task"]["item"] == B.ident(one), (step.text, found)
        assert found["task"]["task"] == T.task_id(step, other), (step.text, found)
        world(step).setdefault("bound", {})[other] = found["task"]["task"]
    else:
        assert one in step.context.get("settle", {}).get("held", {}), (step.text, one)
        want = "%s-%s" % (n, B.ident(EARLIER))
        assert found["merge branch"] == want, (step.text, want, found)
        world(step).setdefault("bound", {})[other] = want


def _dispatches(instruction, call):
    source = WORKFLOW.read_text(encoding="utf-8")
    return any("step.instruction === '%s'" % instruction in line for line in source.splitlines()
               if "await %s(step" % call in line)


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1 with the file f1 and the branch b2`: the submit refused naming the file the two
    branches conflict in, the advance returned `fix task` of the later task with the file (`files`) and the earlier
    task's branch (`merge branch`), which batch.js dispatches to the task's implementer to merge."""
    if not mine(step):
        return False
    found, bound = _step(step), world(step).get("bound", {})
    assert "%s conflicts" % PATH in world(step)["refusal"], (step.text, world(step)["refusal"])
    assert found["instruction"] == "fix task", (step.text, found)
    task, branch = step.names[0], step.names[-1]
    assert found["task"]["task"] == bound.get(task, T.task_id(step, task)), (step.text, found)
    assert found["files"] == [PATH], (step.text, found)
    assert found["merge branch"] and found["merge branch"] == bound.get(branch), (step.text, found, bound)
    assert _dispatches("fix task", "settle"), (step.text, "batch.js does not repair a task with a branch to merge")
