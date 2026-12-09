"""Handlers of the batch run's exit lines (batches r276 and r287, i1266, i1285, i1316): the reply that ends `work batch run`.
The run is `work batch run <batch> --json` over batches_world's batch as the reply leaves it: a review concluded with no finding
to fix now (the batch submitted, its review's brief written and the reviewer's reply saved at its findings file, no
finding in it, which the run concludes), or the batch abandoned (`work batch abandon`, before the run, which then changes
nothing, U17). The Thens read the run's response: done with the batch `awaiting-merge`, or refused, `batch abandoned`,
the batch `abandoned`."""
import json
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g276", "g287"}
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


def _abandoning(step, n):
    """The batch abandoned by the driver's request (`work batch abandon`): the batch the run finds abandoned."""
    _run(step, "abandon", n)


@first("WhenHappens", "complete")
def replies(step):
    """`the reviews service completes the request to conclude the review r1`, `the batches service completes the
    request to abandon the batch b1`: `work batch run --json` over the batch the reply ends."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    n = _batch(step)
    (_concluding if "conclude" in world(step).get("requests", ()) else _abandoning)(step, n)
    done = T.run_batch(step, "run", n, "--json")      # its response read off its envelope, a refusal's exit aside
    world(step)["run"] = json.loads(done.stdout)


def _response(step):
    found = world(step).get("run")
    assert found is not None, step.text
    return found


@first("ThenExitsOk", "the batches service")     # the request pack's complete, re-keyed by requested.py
def completes(step):
    """`the batches service completes the request to run the batch b1`: the run concluded the review and answered
    done, the batch `awaiting-merge`."""
    if not mine(step):
        return False
    found, n = _response(step), _batch(step)
    assert found["outcome"] == "done", (step.text, found)
    taken = found["content"]["steps taken"]
    assert any(t.startswith("review change: shop work batch reviewed %s" % n) for t in taken), (step.text, taken)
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
