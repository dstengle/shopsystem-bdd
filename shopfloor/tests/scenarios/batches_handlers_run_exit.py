"""Handlers of the batch run's exit lines (batches r337 and r287, i1266, i1285, i1316, i1381): the reply that ends the
run. A review concluded with no finding to fix now (the batch submitted, its review's brief written and the reviewer's
reply saved at its findings file, no finding in it, concluded by `work batch reviewed --json`) is routed (decision
0193): `work batch route <batch> --from reviews.conclude --outcome done --reply <file> --json`, the reply the
conclusion's envelope, and the Then reads the route's end, done, of r287's exit, with no next request. A batch
abandoned (`work batch abandon`) is run, `work batch run <batch> --json`, which then changes nothing (U17), and the
Then reads its response: refused, `batch abandoned`, the batch `abandoned`."""
import json
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g337", "g287"}
NONE = "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n"
FACTS = (("GivenK", "review"), ("GivenDoes", "has"), ("GivenNo", "review finding"))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("run_exit", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "conclude")
@first("GivenDoes", "abandon")
@first("GivenDoes", "run")
def given_request(step):
    """`the batches service concludes the review r1`, `the driver abandons the batch b1`, `the person runs the batch
    b1`: the requests open when the reply comes, the run's among them."""
    if not mine(step):
        return False
    world(step).setdefault("requests", []).append(step.term)


def given_fact(step):
    """`a review r1`, `the batch b1 has the review r1`, `no review finding in the review r1 whose triage is `fix now`
    exists`: the review the When's reply concludes, made there with no finding."""
    if not mine(step):
        return False


for _key in FACTS:
    first(*_key)(given_fact)


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _run(step, command, *args):
    done = T.run_batch(step, command, *args)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done


def _concluding(step, n):
    """The batch submitted, its review's brief written and the reviewer's reply, with no finding, at its findings
    file: the review the run concludes."""
    _run(step, "review", n)
    brief = step.repo / _run(step, "brief", n).stdout.strip().splitlines()[-1]
    path = next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                if line.startswith("Findings file: "))
    (step.repo / path).write_text(NONE, encoding="utf-8")
    reply = T.outside(step) / "concluded.json"
    reply.write_text(_run(step, "reviewed", n, "--json").stdout, encoding="utf-8")
    routed = _run(step, "route", n, "--from", "reviews.conclude", "--outcome", "done", "--reply", str(reply), "--json")
    world(step)["routed"] = json.loads(routed.stdout)


def _abandoning(step, n):
    """The batch abandoned by the driver's request (`work batch abandon`): the batch the run finds abandoned."""
    _run(step, "abandon", n)


@first("WhenHappens", "complete")
def replies(step):
    """`the reviews service completes the request to conclude the review r1`, `the batches service completes the
    request to abandon the batch b1`: the conclusion routed, or `work batch run --json` over the batch abandoned."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    n = _batch(step)
    if "conclude" in world(step).get("requests", ()):
        _concluding(step, n)
        return None
    _abandoning(step, n)
    done = T.run_batch(step, "run", n, "--json")      # its response read off its envelope, a refusal's exit aside
    world(step)["run"] = json.loads(done.stdout)
    return None


def _response(step):
    found = world(step).get("run")
    assert found is not None, step.text
    return found


@first("ThenExitsOk", "the batches service")     # the request pack's complete, re-keyed by requested.py
def completes(step):
    """`the batches service completes the request to run the batch b1`: the route of the concluded review ended the run
    done, with no next request, the only exit of the conclusion's done being r287's; the batch `awaiting-merge`."""
    if not mine(step):
        return False
    found = world(step).get("routed")
    assert found is not None, step.text
    assert found["outcome"] == "returned", (step.text, found)
    assert found["content"]["requests"] == [] and found["content"]["ends"]["outcome"] == "done", (step.text, found)
    lines = json.loads(_run(step, "route", "--lines", "--json").stdout)["content"]
    exits = [d["line"] for d in lines if d["node"] == "reviews.conclude" and d["outcome"] == "done" and d["exit"]]
    assert exits == ["batches#r287"], (step.text, exits)
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "status") == "awaiting-merge", step.text


@first("ThenDoes", "refuse")
def refuses(step):
    """`the batches service refuses the request to run the batch b1`: the run found the batch abandoned and answered
    refused, `batch abandoned`, naming the batch."""
    if not mine(step):
        return False
    found, n = _response(step), _batch(step)
    assert found["outcome"] == "refused", (step.text, found)
    assert found["errors"] == [{"reason": "batch abandoned", "names": ["batch:%s" % n]}], (step.text, found)
    assert found["content"]["status"] == "abandoned" and found["content"]["instruction"] == "stop", (step.text, found)
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "status") == "abandoned", step.text


@first("ThenDoes", "name")
def names(step):
    """`the batches service names `batch abandoned``: the run's refusal gives the reason, and the route of the abandon
    ends the run refused with it (r337)."""
    if not mine(step):
        return False
    reason = step.nps[0].strip("`")
    assert reason in [e["reason"] for e in _response(step)["errors"]], (step.text, _response(step))
    n = _batch(step)
    reply = T.outside(step) / "abandoned.json"
    reply.write_text(json.dumps({"outcome": "done", "errors": [], "content": {}}), encoding="utf-8")
    routed = json.loads(_run(step, "route", n, "--from", "batches.abandon", "--outcome", "done", "--reply", str(reply),
                             "--json").stdout)
    ends = routed["content"]["ends"]
    assert ends == {"outcome": "refused", "reason": reason}, (step.text, routed)
    lines = json.loads(_run(step, "route", "--lines", "--json").stdout)["content"]
    exits = [d["line"] for d in lines if d["node"] == "batches.abandon" and d["outcome"] == "done" and d["exit"]]
    assert exits == ["batches#r337"], (step.text, exits)
