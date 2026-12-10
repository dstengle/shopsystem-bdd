"""Handlers of a batch's review brief in the review flow (batches r283-r285, i1288; r326, i1368): the driver briefs a batch in review
(`work batch brief <batch> --json`, the brief written for the batch branch's head in its next review folder), the
driver briefs a batch once its submit completes, and reviews its proposed change once its brief is written; a batch
in review that the person runs (`work batch run`) is briefed, as `work batch route` routes the run's entry. The
batch in review is batches_world's batch built `building` with its tasks done and submitted by `work batch review`,
so that its pull request is the proposed change and its branch is pushed; the driver is the batch workflow,
plugin/workflows/batch.js, over `work batch advance --json`, whose requests the Thens read off its `steps taken` and
the step it returned."""
import json
import sys
from pathlib import Path

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g283", "g284", "g285", "g326"}
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def mine(step, *groups):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(
        set(groups or GROUPS) & set(found.tags))


def world(step):
    return step.context.setdefault("driven_brief", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "head")
def given_made(step):
    """`a head h1`: the batch branch's newest commit, which the submit pushes."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has_head(step):
    """`the batch b1 has the head h1`: its branch's head, as the submit leaves it."""
    if not mine(step) or [k for k, _ in parts(step)] != ["batch", "head"]:
        return False


@first("GivenDoes", "submit")
@first("GivenDoes", "brief")
def given_request(step):
    """`the batches service submits the batch b1`, `the driver briefs the batch b1`: the request the When's reply is
    on."""
    if not mine(step, "g284", "g285"):
        return False
    world(step)["request"] = step.term


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _run(step, command, *args):
    done = T.run_batch(step, command, *args)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done


def _submitted(step):
    """The batch made `building`, its tasks done, and submitted by `work batch review`, which opens its pull request;
    its name."""
    step.context.setdefault("given", {})
    for found in step.context["given"].get("batch", {}).values():
        if found.get("status") == "in-review":
            found["status"] = "building"
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        step.context["given"].setdefault("item", {}).setdefault(name, {})
    T.prepare(step)
    T.ensure_batch(step)
    T.batch_git.trees_dir(step.repo)
    n = _batch(step)
    _run(step, "review", n)
    return n


@first("WhenRuns", "`work batch brief`")
def briefs(step):
    """`the driver briefs the batch b1`: `work batch brief <batch> --json` on the batch in review, its content the
    path of the review brief it wrote."""
    if not mine(step, "g283"):
        return False
    n = _submitted(step)
    said = json.loads(_run(step, "brief", n, "--json").stdout)
    assert said["outcome"] == "done", said
    world(step)["brief"] = step.repo / str(said["content"]).strip().splitlines()[-1]


@first("WhenHappens", "complete")
def replies(step):
    """`the batches service completes the request to submit the batch b1 and returns a proposed change p1`, `... to
    brief the batch b1 and returns a review brief r2`: the batch submitted (and briefed), then `work batch advance
    --json`."""
    if not mine(step, "g284", "g285"):
        return False
    n = _submitted(step)
    if world(step).get("request") == "brief":
        world(step)["brief"] = step.repo / _run(step, "brief", n).stdout.strip().splitlines()[-1]
    world(step)["step"] = json.loads(_run(step, "advance", n, "--json").stdout)["content"]


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`, the batch in review: `work batch run <batch> --json`, its step kept; the run's
    entry routed (`work batch route --from batches.run`) just before."""
    if not mine(step, "g326"):
        return False
    n = _submitted(step)
    world(step)["routed"] = json.loads(_run(step, "route", n, "--from", "batches.run", "--json").stdout)["content"]
    world(step)["step"] = json.loads(_run(step, "run", n, "--json").stdout)["content"]


@first("ThenDoes", "brief")
def run_briefs(step):
    """`the driver briefs the batch b1`, of a run of the batch in review: the run's first request was `work batch
    brief`, its brief for the batch branch's head, and `work batch route` routes the run's entry to the brief (r326)."""
    if not mine(step, "g326"):
        return False
    found, n = _step(step), _batch(step)
    assert found["steps taken"][:1] == ["review change: shop work batch brief %s" % n], (step.text, found)
    brief = Path(found["review folder"] or "") / "brief.md"
    assert brief.is_file() and "\nHead: %s\n" % _head(step) in brief.read_text(encoding="utf-8"), (step.text, found)
    routed = world(step)["routed"]["requests"]
    assert [(r["operation"], r["batch"], r["lines"]) for r in routed] == [
        ("batches.brief", n, ["batches#r326"])], (step.text, routed)


def _step(step):
    found = world(step).get("step")
    assert found is not None, step.text
    return found


def _brief(step):
    found = world(step).get("brief")
    assert found is not None and Path(found).is_file(), (step.text, found)
    return Path(found)


def _head(step):
    return T.git(step, "rev-parse", _batch(step)).strip()


def _dispatches(instruction, call):
    """Whether batch.js's loop dispatches the step `instruction` to its function `call`."""
    return any("step.instruction === '%s'" % instruction in line for line in WORKFLOW.read_text(
        encoding="utf-8").splitlines() if "await %s(step" % call in line)


@first("ThenDoes", "brief")
def then_briefs(step):
    """`the driver briefs the batch b1`: once the submit opened the pull request, the advance took `work batch brief`,
    its brief for the batch branch's head, before it returned `review change`."""
    if not mine(step, "g284"):
        return False
    found, n = _step(step), _batch(step)
    assert "review change: shop work batch brief %s" % n in found["steps taken"], (step.text, found)
    brief = Path(found["review folder"] or "") / "brief.md"
    assert brief.is_file() and "\nHead: %s\n" % _head(step) in brief.read_text(encoding="utf-8"), (step.text, found)


@first("ThenDoes", "review")
def then_reviews(step):
    """`the driver reviews the proposed change p1`: the brief written, the advance returned `review change` with the
    folder of that brief, written no other, which batch.js dispatches to pr-reviewer."""
    if not mine(step, "g285"):
        return False
    found = _step(step)
    assert found["instruction"] == "review change", (step.text, found)
    assert not [t for t in found["steps taken"] if " shop work batch brief " in t], (step.text, found)
    assert Path(found["review folder"]) / "brief.md" == _brief(step), (step.text, found)
    assert _dispatches("review change", "review"), (step.text, "batch.js does not review a proposed change")


@first("ThenDoes", "has")
def then_has(step):
    """`the batch b1 has the proposed change p1` (`the pull request p1`, as the CLI's handlers say it): its pull request, which the submit opened; `the batch b1 has the
    review folder r1`: the folder of the brief, the batch's next review's (`<batch>-review-<k>`)."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) in (("batch", "proposed change"), ("batch", "pull request")):
        assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request"), step.text
    elif (k1, k2) == ("batch", "review folder"):
        assert _brief(step).parent.name.startswith("%s-review-" % _batch(step)), (step.text, _brief(step))
    else:
        return False


@first("ThenDoes", "keep")
def then_keeps(step):
    """`the batches service keeps the review folder r1`: the folder of the brief, which holds it."""
    if not mine(step, "g283") or parts(step)[-1][0] != "review folder":
        return False
    assert _brief(step).parent.is_dir(), step.text


@first("ThenPrints", "`work`")
def then_returns(step):
    """`the batches service returns the review brief r2`: the brief's path, its response's content."""
    if not mine(step, "g283") or parts(step)[-1][0] != "review brief":
        return False
    assert _brief(step).name == "brief.md", step.text


@first("ThenDoes", "for")
def then_for_head(step):
    """`the review brief r2 is for the head h1`: its `Head:` the batch branch's newest commit."""
    if not mine(step, "g283"):
        return False
    assert "\nHead: %s\n" % _head(step) in _brief(step).read_text(encoding="utf-8"), step.text


@first("ThenDoes", "holds")
def then_holds(step):
    """`the review folder r1 holds the review brief r2`: its `brief.md`, of the batch."""
    if not mine(step, "g283") or [k for k, _ in parts(step)] != ["review folder", "review brief"]:
        return False
    assert "\nBatch: %s\n" % _batch(step) in _brief(step).read_text(encoding="utf-8"), step.text
