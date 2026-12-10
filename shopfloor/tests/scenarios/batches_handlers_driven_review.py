"""Handlers of batches' transition lines of the review flow (r266-r272, r286 and r288, i1246, i1285, i1316): a reply of a node
(the batches service's submit or park, the reviews service's review or conclusion, an implementer's correction) and the driver's next request.
The driver is the batch workflow, plugin/workflows/batch.js, over `work batch advance --json`: the When leaves
batches_world's batch as the reply does, through the batch's own commands (`work batch review` the submit, `brief`
and the reviewer's reply saved at its findings file the review, `reviewed` the conclusion, a commit citing the
finding the correction, `park` the park), then runs the advance; the Thens read the requests it took (`steps taken`)
and the step it returned, and how the workflow dispatches that step. A correction refused with an open question: the
implementer's question passed to the advance as the finding's item's (`--question <item> <text>`). A submit refused:
a kept change on the task's branch that cites no item, `work batch review` refused naming it."""
import json
import re
import sys
from pathlib import Path

import batch_git
from plumbing import layout, plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g266", "g267", "g269", "g270", "g271", "g288", "g310", "g312"}
OTHER = "i94"                # r310's item whose task's workspace holds no uncited kept change
QUESTION = "Which of the two readings does the finding mean?"
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"
REQUESTS = ("submit", "review", "conclude", "correct", "park")
FACTS = (("GivenDoes", "hold"), ("GivenDoes", "has"), ("GivenDoes", "on"), ("GivenDoes", "cite"),
         ("GivenK", "pull request"), ("GivenK", "review"), ("GivenK", "review finding"), ("GivenK", "workspace"),
         ("GivenK_A", "review finding"), ("GivenK_A", "item"))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driven_review", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def given_request(step):
    """`the batches service submits the batch b1`, `the driver corrects the review finding r2`: the request the
    When's reply is on."""
    if not mine(step):
        return False
    world(step)["request"] = step.term


for _term in REQUESTS:
    first("GivenDoes", _term)(given_request)


def given_fact(step):
    """The review, its finding and its triage, the proposed change, the workspace and its kept change, the item's
    status and what holds or cites what: the world the When's reply leaves, made there."""
    if not mine(step):
        return False
    if step.text.endswith(" cites no item in the batch b1"):
        T.given(step, "commit", parts(step)[0][1])["uncited"] = True


for _key in FACTS:
    first(*_key)(given_fact)


@first("GivenDoesNot", "holds")
def given_unheld(step):
    """`the workspace w4 does not hold the kept change k1`: the workspace's task is of another item, whose branch holds
    only kept changes that cite it."""
    if not mine(step):
        return False
    world(step).setdefault("unheld", []).append(parts(step)[0][1])


def _of_workspace(step, workspace):
    """The task the scenario gives the workspace `workspace` (`the task t4 has the workspace w4`)."""
    texts = " ".join(W.scenario_texts(step))
    return next(m.group(1) for m in re.finditer(r"the task (\w+) has the workspace (\w+)", texts)
                if m.group(2) == workspace)


def _unheld(step, items):
    """Each task whose workspace holds no kept change citing no item made a task of `OTHER`, the world's own in-batch
    item `OWN_IN` kept for the rest (r310)."""
    if not world(step).get("unheld"):
        return
    for name, title in ((T.OWN_IN, "an item the world builds"), (OTHER, "an item whose kept changes cite it")):
        B.write_item(step, name, title=title, status="in-batch")
        items.setdefault(name, {})
    for workspace in world(step)["unheld"]:
        T.given(step, "task", _of_workspace(step, workspace))["item"] = OTHER


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _item(step):
    """The item the scenario names, else the batch's in-batch item the world gives."""
    named = [n for n in step.context["given"]["item"] if n in step.context.get("items", {})]
    return B.ident(named[0]) if named else B.ident(T.OWN_IN)


def _reply(item):
    """pr-reviewer's reply: one `fix now` finding on the item."""
    return ("## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\n### Important fix now: the reviewer's finding\n"
            "- item: %s\n- where: src/%s.txt\nWhat the reviewer found.\n" % (item, item))


def _run(step, command, *args, ok=True):
    done = T.run_batch(step, command, *args)
    assert (done.returncode == 0) == ok, (command, done.stdout, done.stderr)
    return done


def _reviewed(step, n, findings):
    """The submit, its review's brief and the reviewer's reply saved at the brief's findings file."""
    _run(step, "review", n)
    brief = step.repo / _run(step, "brief", n).stdout.strip().splitlines()[-1]
    path = next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                if line.startswith("Findings file: "))
    reply = _reply(_item(step)) if findings else "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n"
    (step.repo / path).write_text(reply, encoding="utf-8")


def _corrected(step, n):
    """A commit on the finding's item's task branch citing the item and the finding, as its implementer makes it."""
    item = _item(step)
    tree = T.outside(step) / "correct"
    T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, item))
    T.git(step, "commit", "-q", "--allow-empty", "-m", "correct the finding", "--trailer", "Item: %s" % item,
          "--trailer", "Finding: f1", cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


def _shape(step):
    """The batch made, with each item the scenario names in it, and a kept change citing no item where a Given says."""
    step.context.setdefault("given", {})
    items = step.context["given"].setdefault("item", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        items.setdefault(name, {})
    _unheld(step, items)
    for found in step.context["given"].get("commit", {}).values():     # batches_handlers_settle's kept change
        if found.get("uncited"):
            found.setdefault("item", next(iter(items), T.OWN_IN))
    T.prepare(step)
    T.ensure_batch(step)
    batch_git.trees_dir(step.repo)


@first("WhenHappens", "complete")
@first("WhenHappens", "refuse")
def replies(step):
    """`the batches service completes the request to submit the batch b1 and returns a proposed change p1`, `the
    implementers service refuses the request to correct the review finding r2 with the `open question` reason`: the
    batch left as the reply leaves it, then `work batch advance --json`."""
    if not mine(step):
        return False
    _shape(step)
    n, request, asked = _batch(step), world(step).get("request"), []
    if request == "review":
        _reviewed(step, n, findings=False)
    elif request in ("conclude", "correct"):
        _reviewed(step, n, findings=True)
        _run(step, "reviewed", n)
        if step.term == "complete" and request == "correct":
            _corrected(step, n)
        elif step.term == "refuse":
            asked = ["--question", _item(step), QUESTION]
    elif request == "park":
        _run(step, "park", n, _item(step), "--question", QUESTION)
    elif request == "submit":
        refused = _run(step, "review", n, ok=step.term == "complete")
        if step.term == "refuse":
            world(step)["refusal"] = refused.stdout + refused.stderr
    done = _run(step, "advance", n, "--json", *asked)
    world(step)["step"] = json.loads(done.stdout)["content"]


def _step(step):
    found = world(step).get("step")
    assert found is not None, step.text
    return found


def _taken(step, prefix):
    return [t for t in _step(step)["steps taken"] if t.startswith(prefix)]


def _source():
    return WORKFLOW.read_text(encoding="utf-8")


def _dispatches(instruction, call):
    """Whether batch.js's loop dispatches the step `instruction` to its function `call`."""
    return any("step.instruction === '%s'" % instruction in line for line in _source().splitlines()
               if "await %s(step" % call in line)


def _lay(step):
    return layout.located(step.repo)


@first("ThenDoes", "review")
def reviews(step):
    """`the driver reviews the proposed change p1`: once the submit opened the pull request, the advance wrote the
    review's brief at the batch branch's head and returned `review change`, which batch.js dispatches to pr-reviewer."""
    if not mine(step):
        return False
    found, n = _step(step), _batch(step)
    assert _taken(step, "review change: shop work batch brief %s" % n), (step.text, found)
    assert found["instruction"] == "review change", (step.text, found)
    brief = found["review folder"] and Path(found["review folder"]) / "brief.md"
    head = T.git(step, "rev-parse", n).strip()
    assert brief and "\nHead: %s\n" % head in brief.read_text(encoding="utf-8"), (step.text, found)
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request"), (step.text, found)
    assert _dispatches("review change", "review"), (step.text, "batch.js does not review a proposed change")


@first("ThenDoes", "conclude")
def concludes(step):
    """`the driver concludes the review r2`: the advance took `work batch reviewed` of the reviewer's reply, the review
    kept in the batch's folder; batch.js concludes a reply from the reviewer's transcript alike."""
    if not mine(step):
        return False
    n = _batch(step)
    assert _taken(step, "review change: shop work batch reviewed %s" % n), (step.text, _step(step))
    assert (_lay(step).batches / n.split("-")[1] / "review-1.md").is_file(), (step.text, _step(step))
    assert "work batch reviewed ${B} --reply" in _source(), (step.text, "batch.js concludes no review")


@first("ThenDoes", "correct")
def corrects(step):
    """`the driver corrects the review finding r2`: the advance returned `fix finding` with the finding, `f1` on its
    item, which batch.js dispatches to an implementer as a correction."""
    if not mine(step):
        return False
    found = _step(step)
    assert found["instruction"] == "fix finding", (step.text, found)
    assert found["review finding"]["finding"] == "f1" and found["review finding"]["item"] == _item(step), (
        step.text, found)
    assert _dispatches("fix finding", "fix"), (step.text, "batch.js does not correct a finding")


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: once the finding's correction is committed, the advance took `work batch
    review` of the batch again."""
    if not mine(step):
        return False
    assert _taken(step, "submit batch: shop work batch review %s" % _batch(step)), (step.text, _step(step))


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: the advance took `work batch park` of the finding's item with the implementer's
    question, the item `needs-input`; batch.js passes a corrector's question to the advance."""
    if not mine(step):
        return False
    b = _item(step)
    assert _taken(step, "park item: shop work batch park %s %s" % (_batch(step), b)), (step.text, _step(step))
    assert B.status_of(step, b) == "needs-input", (step.text, _step(step))
    assert QUESTION in (_lay(step).backlog / ("%s.md" % b)).read_text(encoding="utf-8"), step.text
    assert "questions = await fix(step)" in _source(), (step.text, "batch.js passes no corrector's question")


@first("ThenDoes", "abandon")
def abandons(step):
    """`the driver abandons the batch b1`: once its last item is parked, the advance took `work batch abandon`, the
    batch `abandoned`."""
    if not mine(step):
        return False
    n = _batch(step)
    assert _taken(step, "abandon batch: shop work batch abandon %s" % n), (step.text, _step(step))
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "status") == "abandoned", step.text


def _repaired(step):
    """The ids of the tasks the step's `fix task` repairs, each with its kept change named in the refusal (r310)."""
    found = _step(step)
    assert "cites no item" in world(step).get("refusal", ""), (step.text, world(step))
    assert found["instruction"] == "fix task" and found["kept change"], (step.text, found)
    for task in found["tasks"]:
        assert task["kept change"][:7] in world(step)["refusal"], (step.text, found, world(step)["refusal"])
    return [t["task"] for t in found["tasks"]]


def _fans_out(call):
    """Whether batch.js's function `call` dispatches one agent for each task of the step (`step.tasks`) in parallel."""
    body = _source().split("async function %s(step)" % call, 1)[-1].split("\n}\n", 1)[0]
    return "parallel(" in body and "step.tasks" in body


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t2`: the submit refused naming the kept change that cites no item, the advance
    returned `fix task` fanned out over every task whose workspace holds one (`tasks`, each with its `kept change`),
    which batch.js dispatches to each task's implementer."""
    if not mine(step):
        return False
    assert T.task_id(step, step.names[-1]) in _repaired(step), (step.text, _step(step))
    assert _dispatches("fix task", "settle"), (step.text, "batch.js does not repair a task's kept change")
    assert _fans_out("settle"), (step.text, "batch.js does not repair every task of the step")


@first("ThenDoesNot", "repair")
def repairs_not(step):
    """`the driver does not repair the task t4`: the task whose workspace holds no such kept change is not among the
    step's tasks."""
    if not mine(step):
        return False
    assert T.task_id(step, step.names[-1]) not in _repaired(step), (step.text, _step(step))


@first("ThenDoes", "set")
def sets_status(step):
    """`the batches service sets the status of the review finding r2 to `corrected``: once the correction is committed
    citing the finding, the advance's step reads every review finding with its status, `f1` `corrected` (i1316)."""
    if not mine(step):
        return False
    found = {f["finding"]: f for f in _step(step)["review findings"]}
    assert found.get("f1", {}).get("status") == step.values[-1].strip("`"), (step.text, found)
    assert found["f1"]["item"] == _item(step), (step.text, found)
