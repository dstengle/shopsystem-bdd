"""Handlers of batches' transition lines of the review flow (r267, r271, r288, r312, r555, r570, i1246, i1285,
i1316, i1342, i1630, i1820, i1842), and r339's and r342's Givens: a reply of a node (the batches service's submit or park, the reviews
service's review or conclusion, an implementer's correction) and the driver's next request.
The When leaves batches_world's batch as the reply does, through the batch's own commands (`work batch review` the
submit, `brief` and the reviewer's reply saved at its findings file the review, `reviewed` the conclusion, a commit
citing the finding the correction, `park` the park). Of a line batches.run's routing decisions
take (r267, r271, r312, r555, r570, decision 0193), it then runs `work batch route <batch> --from <node> --outcome done
--reply <file> --json`, the reply the node's own (the reviewer's reply, the conclusion's or the park's envelope, the
implementer's report), and the Thens read the route's requests, each of the scenario's own line (`routed`); of the
correction's status (r288), `work batch status --json`, the Then reading its review findings. The task of a corrected
finding is `running` where the Given says so, set in the plan once the review is concluded, as an amendment sets it (r570).
A correction refused with an open question: batches_handlers_open_finding. A submit refused: a kept change on the task's
branch that cites no item, `work batch review` refused naming it, then `work batch route` (r342, r339,
batches_handlers_route_review's When and Thens)."""
import json
import sys

import batch_git
import batch_plan

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"r267", "r271", "r288", "r312", "r339", "r342", "r555", "r570"}
QUESTION = "Which of the two readings does the finding mean?"
REQUESTS = ("submit", "review", "conclude", "correct", "park")
ROUTED = {"review": "reviews.review", "conclude": "reviews.conclude", "correct": "implementers.correct",
          "park": "batches.park"}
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
    if step.template == "GivenK_A" and step.text.startswith("the status of the review finding "):
        world(step).setdefault("status", {})[step.names[-1]] = step.values[-1].strip("`")


for _key in FACTS:
    first(*_key)(given_fact)


@first("GivenK_A", "task")
def given_task_status(step):
    """`the status of the task t1 is `running``: the status its batch is routed with, the batch reviewed before (r555,
    r570)."""
    if not mine(step) or not {"r555", "r570"} & _tags(step):
        return False
    world(step)["task"] = (step.names[-1], step.values[-1].strip("`"))
    return None


def _set_task(step, n):
    """The task the scenario gives a status has it in the plan, committed on the base, as `work batch amend` leaves it."""
    name, status = world(step)["task"]
    plan = batch_plan.find(step.repo, n)
    batch_plan.task(plan, T.task_id(step, name)).status = status
    (step.repo / batch_plan.rel_of(step.repo, n)).write_text(batch_plan.render(plan), encoding="utf-8")
    W.init(step.repo)


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _item(step):
    """The item the scenario names, else the batch's in-batch item the world gives."""
    named = [n for n in step.context["given"]["item"] if n in step.context.get("items", {})]
    return B.ident(named[0]) if named else B.ident(T.OWN_IN)


def _findings(step):
    """The review findings the scenario names, in order: the reviewer's `f<k>` is the k-th (r312); one where it names
    none."""
    return T.named(step, "review finding") or ["r1"]


def _fid(step, name):
    return "f%d" % (_findings(step).index(name) + 1)


def _reply(step, item):
    """pr-reviewer's reply: one `fix now` finding on the item for each review finding the scenario names."""
    return "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\n" + "".join(
        "### Important fix now: the reviewer's finding %s\n- item: %s\n- where: src/%s.txt\nWhat the reviewer found.\n\n"
        % (name, item, item) for name in _findings(step))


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
    reply = _reply(step, _item(step)) if findings else "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n"
    (step.repo / path).write_text(reply, encoding="utf-8")
    return step.repo / path


def _corrected(step, n, fid="f1"):
    """A commit on the finding's item's task branch citing the item and the finding, as its implementer makes it."""
    item = _item(step)
    tree = T.outside(step) / "correct"
    T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, item))
    T.git(step, "commit", "-q", "--allow-empty", "-m", "correct the finding", "--trailer", "Item: %s" % item,
          "--trailer", "Finding: %s" % fid, cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


def _shape(step):
    """The batch made, with each item the scenario names in it, and a kept change citing no item where a Given says."""
    step.context.setdefault("given", {})
    items = step.context["given"].setdefault("item", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        items.setdefault(name, {})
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
    reviews service completes the request to conclude the review r3`: the batch left as the reply leaves it, then the
    node run routed (`work batch route`, r267, r271, r312, r555, r570), else the batch read by `work batch status --json`."""
    if not mine(step):
        return False
    _shape(step)
    n, request = _batch(step), world(step).get("request")
    reply = None
    if request == "review":
        reply = _reviewed(step, n, findings=False)
    elif request in ("conclude", "correct"):
        _reviewed(step, n, findings=True)
        reply = T.outside(step) / "concluded.json"
        reply.write_text(_run(step, "reviewed", n, "--json").stdout, encoding="utf-8")
        for name, status in world(step).get("status", {}).items():     # a finding already corrected (r312)
            if status == "corrected":
                _corrected(step, n, _fid(step, name))
        if step.term == "complete" and request == "correct":
            if "status" not in world(step):      # else corrected above, as its Given says (r570)
                _corrected(step, n)
            if "task" in world(step):
                _set_task(step, n)
            reply = T.outside(step) / "corrected.json"
            reply.write_text(json.dumps({"report": "the finding corrected", "question": None}), encoding="utf-8")
    elif request == "park":
        reply = T.outside(step) / "parked.json"
        reply.write_text(_run(step, "park", n, _item(step), "--question", QUESTION, "--json").stdout, encoding="utf-8")
    elif request == "submit":
        refused = _run(step, "review", n, ok=step.term == "complete")
        if step.term == "refuse":
            world(step)["refusal"] = refused.stdout + refused.stderr
    if {"r267", "r271", "r312", "r555", "r570"} & _tags(step):
        found = {"correct": ["--finding", "f1"], "park": ["--item", _item(step)]}.get(request, [])
        done = _run(step, "route", n, "--from", ROUTED[request], "--outcome", "done", "--reply", str(reply), *found,
                    "--json")
        world(step).update(routed=json.loads(done.stdout)["content"], reply=str(reply))
        return None
    done = _run(step, "status", "--json", n)        # the batch as the reply left it (r288)
    world(step)["read"] = json.loads(done.stdout)["content"]["batch"]
    return None


def _tags(step):
    return set(sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags)


def routed(step, operation):
    """The route's requests of `operation`, each of the scenario's own line alone."""
    found = world(step).get("routed")
    assert found is not None, step.text
    line = "batches#%s" % next(t for t in _tags(step) if t.startswith("r"))
    held = [r for r in found["requests"] if r["operation"] == operation]
    assert held and all(r["lines"] == [line] and r["batch"] == _batch(step) for r in held), (step.text, found)
    return held


@first("ThenDoes", "conclude")
def concludes(step):
    """`the driver concludes the review r2`: the review returned, the route requested its conclusion with the batch and
    the reviewer's reply (r267)."""
    if not mine(step):
        return False
    held = routed(step, "reviews.conclude")
    assert [r["review"] for r in held] == [world(step)["reply"]], (step.text, held, world(step)["reply"])


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: once the finding's correction is committed, the route requested the batch's
    submit again, and no finish of a task that is done (r555)."""
    if not mine(step):
        return False
    assert len(routed(step, "batches.submit")) == len(world(step)["routed"]["requests"]) == 1, (
        step.text, world(step)["routed"])


@first("ThenDoes", "finish")
def finishes(step):
    """`the driver finishes the task t1`: its finding corrected, the route requested the finish of the task an amendment
    set running, and no submit, which its running task would refuse (r570)."""
    if not mine(step):
        return False
    held = routed(step, "batches.finish")
    assert [r["task"] for r in held] == [T.task_id(step, step.names[-1])], (step.text, held)
    assert len(world(step)["routed"]["requests"]) == 1, (step.text, world(step)["routed"])
    return None


@first("ThenDoes", "abandon")
def abandons(step):
    """`the driver abandons the batch b1`: once its last item is parked, the route requested the batch's abandon
    (r271)."""
    if not mine(step):
        return False
    assert len(routed(step, "batches.abandon")) == 1, (step.text, world(step)["routed"])


@first("ThenDoes", "set")
def sets_status(step):
    """`the batches service sets the status of the review finding r2 to `corrected``: once the correction is committed
    citing the finding, `work batch status` reads every review finding with its status, `f1` `corrected` (i1316)."""
    if not mine(step):
        return False
    found = world(step).get("read")
    assert found is not None, step.text
    found = {f["id"]: f for f in found["review findings"]}
    assert found.get("f1", {}).get("status") == step.values[-1].strip("`"), (step.text, found)
    assert found["f1"]["cites"] == [_item(step)], (step.text, found)
