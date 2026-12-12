"""Handlers of a run of a batch awaiting its merge (batches r354, i1399): the batch made `awaiting-merge` with its
pull request, the proposed change, as the batch a review concluded clean leaves, then run as the graph's entry is
routed (decision 0193), `work batch route <batch> --from batches.run --json`, and by `work batch run <batch> --json`.
The Thens read the route's end, done with no next request and naming the proposed change, r354 the entry's one exit
on a batch awaiting merge, and the run's response, done and naming the proposed change."""
import json
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g354"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("run_merged", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _run(step, command, *args):
    done = T.run_batch(step, command, *args)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done


@first("GivenDoes", "run")
def given_run(step):
    """`the person runs the batch b1`: the request the When makes, open when its reply comes."""
    if not mine(step):
        return False


def _awaiting(step, name):
    """The batch `name` `awaiting-merge`, its plan holding its pull request: the proposed change the run names."""
    n = T.batch_name(step, name)
    url = T.URL % 1
    plan = step.repo / T.plan_rel(step, name)
    held = plan.read_text(encoding="utf-8").splitlines(keepends=True)
    fields = {"status:": "status: awaiting-merge\n", "pull_request:": "pull_request: %s\n" % url}
    plan.write_text("".join(next((v for k, v in fields.items() if line.startswith(k)), line) for line in held),
                    encoding="utf-8")
    T.git(step, "add", "-A")
    T.git(step, "commit", "-q", "-m", "%s: -> awaiting-merge" % n)
    return url


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`: the run's entry routed, `work batch route <batch> --from batches.run --json`,
    and the batch run, `work batch run <batch> --json`."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    name = next(iter(step.context["given"]["batch"]))
    n = T.batch_name(step, name)
    world(step)["url"] = _awaiting(step, name)
    world(step)["routed"] = json.loads(_run(step, "route", n, "--from", "batches.run", "--json").stdout)
    world(step)["run"] = json.loads(_run(step, "run", n, "--json").stdout)
    return None


@first("ThenExitsOk", "`work`")     # the request pack's complete, re-keyed by requested.py to the run's command
def completes(step):
    """`the batches service completes the request to run the batch b1`: the route of the run's entry ended the run
    done, with no next request, r354 the entry's exit; `work batch run` answered done; the batch `awaiting-merge`."""
    if not mine(step):
        return False
    found = world(step).get("routed")
    assert found is not None, step.text
    assert found["outcome"] == "returned", (step.text, found)
    assert found["content"]["requests"] == [] and found["content"]["ends"]["outcome"] == "done", (step.text, found)
    lines = json.loads(_run(step, "route", "--lines", "--json").stdout)["content"]
    exits = {d["line"]: d["exit"] for d in lines if d["node"] == "batches.run" and d["exit"]}
    assert exits == {"batches#r354": "done", "batches#r422": "refused", "batches#r413": "refused"}, (   # none of r422
        step.text, exits)       # and r413 awaiting merge
    assert world(step)["run"]["outcome"] == "done", (step.text, world(step)["run"])
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "status") == "awaiting-merge", step.text


@first("ThenDoes", "name")
def names(step):
    """`the batches service names the proposed change p1`: the route's end names the batch's pull request, and so does
    the response of `work batch run`, the run the person makes."""
    if not mine(step):
        return False
    named = "proposed change:%s" % world(step)["url"]
    ends = world(step)["routed"]["content"]["ends"]
    assert named in ends.get("names", []), (step.text, ends)
    run = world(step)["run"]
    assert named in run["content"].get("names", []), (step.text, run["content"].get("names"))
