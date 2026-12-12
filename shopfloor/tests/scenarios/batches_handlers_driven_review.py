"""Handlers of batches' transition lines of the review flow (r266-r269, r271, r288, r312, r395, i1246, i1285, i1316,
i1342, i1483), and r339's and r342's Givens: a reply of a node (the batches service's submit, park or resume, the
reviews service's review or conclusion, an implementer's correction) and the driver's next request.
The When leaves batches_world's batch as the reply does, through the batch's own commands (`work batch review` the
submit, `brief` and the reviewer's reply saved at its findings file the review, `reviewed` the conclusion, a commit
citing the finding the correction, `park` the park, `resume` the resume of a batch whose review is concluded with its
findings). Of a line batches.run's routing decisions take (r267, r269, r312, r395, decision 0193), it then runs `work
batch route <batch> --from <node> --outcome done --reply <file> --json`, the reply the node's own (the reviewer's
reply, the conclusion's or the resume's envelope, the implementer's report), and the Thens read the route's requests,
each of the scenario's own line (`routed`); of the others, `work batch advance --json`, the Thens reading the requests
it took (`steps taken`), the step it returned, and how plugin/workflows/batch.js dispatches it.
A correction refused with an open question: batches_handlers_route_park. A submit refused: a kept change on the task's
branch that cites no item, `work batch review` refused naming it, then `work batch route` (r342, r339,
batches_handlers_route_review's When and Thens)."""
import json
import sys
from pathlib import Path

import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g266", "g267", "g269", "g271", "g288", "g312", "g339", "g342", "g395"}
QUESTION = "Which of the two readings does the finding mean?"
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"
REQUESTS = ("submit", "review", "conclude", "correct", "park", "resume")
ROUTED = {"review": "reviews.review", "conclude": "reviews.conclude", "correct": "implementers.correct",
          "resume": "batches.resume"}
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
    node run routed (`work batch route`, r267, r269, r312, r395), else `work batch advance --json`."""
    if not mine(step):
        return False
    _shape(step)
    n, request = _batch(step), world(step).get("request")
    reply = None
    if request == "review":
        reply = _reviewed(step, n, findings=False)
    elif request in ("conclude", "correct", "resume"):
        _reviewed(step, n, findings=True)
        reply = T.outside(step) / "concluded.json"
        reply.write_text(_run(step, "reviewed", n, "--json").stdout, encoding="utf-8")
        for name, status in world(step).get("status", {}).items():     # a finding already corrected (r312, r395)
            if status == "corrected":
                _corrected(step, n, _fid(step, name))
        if step.term == "complete" and request == "correct":
            _corrected(step, n)
            reply = T.outside(step) / "corrected.json"
            reply.write_text(json.dumps({"report": "the finding corrected", "question": None}), encoding="utf-8")
        if request == "resume":
            reply = T.outside(step) / "resumed.json"
            reply.write_text(_run(step, "resume", n, "--json").stdout, encoding="utf-8")
    elif request == "park":
        _run(step, "park", n, _item(step), "--question", QUESTION)
    elif request == "submit":
        refused = _run(step, "review", n, ok=step.term == "complete")
        if step.term == "refuse":
            world(step)["refusal"] = refused.stdout + refused.stderr
    if {"g267", "g269", "g312", "g395"} & _tags(step):
        found = ["--finding", "f1"] if request == "correct" else []
        done = _run(step, "route", n, "--from", ROUTED[request], "--outcome", "done", "--reply", str(reply), *found,
                    "--json")
        world(step).update(routed=json.loads(done.stdout)["content"], reply=str(reply))
        return None
    done = _run(step, "advance", n, "--json")
    world(step)["step"] = json.loads(done.stdout)["content"]
    return None


def _tags(step):
    return set(sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags)


def routed(step, operation):
    """The route's requests of `operation`, each of the scenario's own line alone."""
    found = world(step).get("routed")
    assert found is not None, step.text
    line = "batches#r%s" % next(t[1:] for t in _tags(step) if t.startswith("g"))
    held = [r for r in found["requests"] if r["operation"] == operation]
    assert held and all(r["lines"] == [line] and r["batch"] == _batch(step) for r in held), (step.text, found)
    return held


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
    """`the driver concludes the review r2`: the review returned, the route requested its conclusion with the batch and
    the reviewer's reply (r267); batch.js concludes a reply from the reviewer's transcript with `work batch
    reviewed`."""
    if not mine(step):
        return False
    held = routed(step, "reviews.conclude")
    assert [r["review"] for r in held] == [world(step)["reply"]], (step.text, held, world(step)["reply"])
    assert "work batch reviewed ${B} --reply" in _source(), (step.text, "batch.js concludes no review")


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: once the finding's correction is committed, the route requested the batch's
    submit again (r269)."""
    if not mine(step):
        return False
    assert len(routed(step, "batches.submit")) == 1, (step.text, world(step)["routed"])


@first("ThenDoes", "abandon")
def abandons(step):
    """`the driver abandons the batch b1`: once its last item is parked, the advance took `work batch abandon`, the
    batch `abandoned`."""
    if not mine(step):
        return False
    n = _batch(step)
    assert _taken(step, "abandon batch: shop work batch abandon %s" % n), (step.text, _step(step))
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "status") == "abandoned", step.text


@first("ThenDoes", "set")
def sets_status(step):
    """`the batches service sets the status of the review finding r2 to `corrected``: once the correction is committed
    citing the finding, the advance's step reads every review finding with its status, `f1` `corrected` (i1316)."""
    if not mine(step):
        return False
    found = {f["finding"]: f for f in _step(step)["review findings"]}
    assert found.get("f1", {}).get("status") == step.values[-1].strip("`"), (step.text, found)
    assert found["f1"]["item"] == _item(step), (step.text, found)
