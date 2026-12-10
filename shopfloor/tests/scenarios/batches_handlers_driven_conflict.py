"""Handlers of batches' transition line of a conflict between two task branches (r311, i1248, i1342): every task of the
later item repaired with the file and the earlier task's branch when the submit is refused. Over batches_world's batch and
batches_handlers_branches' kept changes of `src/shared.txt`: the kept change the workspace holds (batches_handlers_settle's
`held`) is the earlier item's (`i92`), its task first in plan order, and the kept change that cites the scenario's item
the later task's. The When leaves the batch as the reply does, `work batch review --json` refused naming the
conflicting file, then routes the refused submit (decision 0193), `work batch route <batch> --from batches.submit
--outcome refused --reply <file> --json`, the reply the refusal's envelope; the Thens bind the earlier item's task
branch (`the workspace w1 has the branch b2`) and read the route's repair of each task of the item, of r311, with the
file and that branch, and that batch.js dispatches a repair to each task's implementer."""
import json
import sys

import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g311"}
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
    batch made with both kept changes on their items' branches, `work batch review --json` refused, then the refused
    submit routed with its envelope."""
    if not mine(step):
        return False
    T.prepare(step)
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
    _earlier(step)
    T.ensure_batch(step)
    batch_git.trees_dir(step.repo)
    n = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    refused = T.run_batch(step, "review", n, "--json")
    assert refused.returncode != 0, (step.text, refused.stdout)
    world(step)["refusal"] = refused.stdout + refused.stderr
    reply = T.outside(step) / "submit-conflicting.json"
    reply.write_text(refused.stdout, encoding="utf-8")
    done = T.run_batch(step, "route", n, "--from", "batches.submit", "--outcome", "refused", "--reply", str(reply),
                       "--json")
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["routed"] = json.loads(done.stdout)["content"]


def _repairs(step):
    """The route's requests to repair, each of r311 alone."""
    found = world(step).get("routed")
    assert found is not None, step.text
    held = [r for r in found["requests"] if r["operation"] == "implementers.repair"]
    assert held and all(r["lines"] == ["batches#r311"] for r in held), (step.text, found)
    return held


@first("ThenDoes", "has")
def has(step):
    """`the workspace w1 has the branch b2`: b2 bound to the branch of the earlier item, whose workspace holds the kept
    change, the earlier task's in the batch's plan."""
    if not mine(step):
        return False
    one, other = parts(step)[0][1], parts(step)[1][1]
    n = T.batch_name(step, "b1")
    assert one in step.context.get("settle", {}).get("held", {}), (step.text, one)
    want = "%s-%s" % (n, B.ident(EARLIER))
    assert T.task_row(step, "_%s" % EARLIER)[1] == want, (step.text, want)
    world(step).setdefault("bound", {})[other] = want


def _dispatches(instruction, call):
    source = WORKFLOW.read_text(encoding="utf-8")
    return any("step.instruction === '%s'" % instruction in line for line in source.splitlines()
               if "await %s(step" % call in line)


def fans_out(call):
    """Whether batch.js's function `call` dispatches one agent for each task of the step (`step.tasks`) in parallel."""
    source = WORKFLOW.read_text(encoding="utf-8")
    body = source.split("async function %s(step)" % call, 1)[-1].split("\n}\n", 1)[0]
    return "parallel(" in body and "step.tasks" in body


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1 with the file f1 and the branch b2`: the submit refused naming the file the two
    branches conflict in, the route requested a repair of every task of the later item (r311), each with the file and
    the earlier task's branch, which batch.js dispatches to each task's implementer to merge."""
    if not mine(step):
        return False
    held, bound = _repairs(step), world(step).get("bound", {})
    assert "%s conflicts" % PATH in world(step)["refusal"], (step.text, world(step)["refusal"])
    task, branch = step.names[0], step.names[-1]
    found = [r for r in held if r["task"] == T.task_id(step, task)]
    assert found and all(r["file"] == [PATH] and r["branch"] == bound.get(branch) and bound.get(branch)
                         for r in found), (step.text, held, bound)
    assert _dispatches("fix task", "settle"), (step.text, "batch.js does not repair a task with a branch to merge")
    assert fans_out("settle"), (step.text, "batch.js does not repair every task of the step")
