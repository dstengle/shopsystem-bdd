"""Handlers of a batch's review brief in the review flow (batches r284, r285, i1288; r326, i1368; r512, i1736): the driver briefs a
batch in review (`work batch brief <batch> --json`, the brief written for the batch branch's head in its next review
folder), the driver briefs a batch once its submit completes, and reviews its proposed change once its brief is
written; a batch in review that the person runs (`work batch run`, its graph's agents batches_handlers_stand_in's,
i1639) is briefed, as `work batch route` routes the run's entry. The batch in review is batches_world's batch built `building` with its tasks done and submitted by `work batch review
--json`, so that its pull request is the proposed change and its branch is pushed. A submit or a brief completed is
routed (decision 0193): `work batch route <batch> --from batches.submit|batches.brief --outcome done --reply <file>
--json`, the reply the submit's or the brief's own envelope, and the Thens read the route's request of the scenario's
own line (r284, r285). Of r512 the settings' `[review] checks` hold a lint check beside another check, and the Then reads
the brief's `## Runs`: the other check's run and no lint check's."""
import json
import sys
from pathlib import Path

import batch_driving
import batch_findings

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
DECIDED = ("r575", "r576", "r577")     # the brief's design-decisions, read by batches_handlers_decisions (i1861)
GROUPS = {"r512", "r284", "r285", "r326", *DECIDED}


def mine(step, *groups):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(
        set(groups or GROUPS) & set(found.tags))


LINT = "tools check"
CHECKS = ("python3 {scripts}/shop %s --base {forked_from}" % LINT, "python3 -c pass")     # a lint check, and one that is none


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


@first("GivenK", "lint check")
def given_lint(step):
    """`a lint check l1`: the settings file gives one among the checks a review brief runs."""
    if not mine(step, "r512"):
        return False
    step.context["delivery"] = "%s\n[review]\nchecks = %s\n" % (
        step.context.get("delivery", T.DELIVERY), json.dumps(list(CHECKS)))


@first("GivenDoes", "holds")
def given_holds(step):
    """`the review brief r2 holds the lint check l1`: what the brief would hold, run as the settings give it."""
    if not mine(step, "r512") or [k for k, _ in parts(step)] != ["review brief", "lint check"]:
        return False


@first("GivenDoes", "submit")
@first("GivenDoes", "brief")
def given_request(step):
    """`the batches service submits the batch b1`, `the driver briefs the batch b1`: the request the When's reply is
    on."""
    if not mine(step, "r284", "r285"):
        return False
    world(step)["request"] = step.term


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _run(step, command, *args):
    done = T.run_batch(step, command, *args)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done


def _submitted(step):
    """The batch made `building`, its tasks done, and submitted by `work batch review --json`, which opens its pull
    request, its envelope kept (`submitted`); its name."""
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
    world(step)["submitted"] = _run(step, "review", n, "--json").stdout
    return n


@first("WhenRuns", "`work batch brief`")
def briefs(step):
    """`the driver briefs the batch b1`: `work batch brief <batch> --json` on the batch in review, its content the
    path of the review brief it wrote."""
    if not mine(step, "r512", *DECIDED):
        return False
    n = _submitted(step)
    said = json.loads(_run(step, "brief", n, "--json").stdout)
    assert said["outcome"] == "done", said
    world(step)["brief"] = step.repo / str(said["content"]).strip().splitlines()[-1]


@first("WhenHappens", "complete")
def replies(step):
    """`the batches service completes the request to submit the batch b1 and returns a proposed change p1`, `... to
    brief the batch b1 and returns a review brief r2`: the batch submitted (and briefed), then the node run routed
    with the node's envelope its reply."""
    if not mine(step, "r284", "r285"):
        return False
    n, w = _submitted(step), world(step)
    envelope = w["submitted"]
    if w.get("request") == "brief":
        envelope = _run(step, "brief", n, "--json").stdout
        w["brief"] = step.repo / str(json.loads(envelope)["content"]).strip().splitlines()[-1]
    reply = T.outside(step) / ("%s.json" % w.get("request"))
    reply.write_text(envelope, encoding="utf-8")
    node = "batches.%s" % w.get("request")
    w["routed"] = json.loads(_run(step, "route", n, "--from", node, "--outcome", "done", "--reply", str(reply),
                                  "--json").stdout)["content"]


def _routed(step, operation, line):
    """The route's one request, of `operation` and the line `line` alone, for the batch."""
    found = world(step).get("routed")
    assert found is not None, step.text
    held = found["requests"]
    assert [(r["operation"], r["batch"], r["lines"]) for r in held] == [(operation, _batch(step), [line])], (
        step.text, found)
    return held[0]


def stand_in():
    """batches_handlers_stand_in, the stand-in `claude` of the run's graph."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_stand_in.py"))


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`, the batch in review: `work batch run <batch> --json`, the agents of its graph
    batches_handlers_stand_in's, the folder of its next review kept first; the run's entry routed (`work batch route
    --from batches.run`) just before."""
    if not mine(step, "r326"):
        return False
    n = _submitted(step)
    world(step)["routed"] = json.loads(_run(step, "route", n, "--from", "batches.run", "--json").stdout)["content"]
    _run(step, "end", batch_driving.holder(step.repo, n)["name"])     # the entry's hold (r415)
    world(step)["folder"] = batch_findings.scratch(step.repo, n, len(batch_findings.reviews(step.repo, n)) + 1)
    step.context["env"] = dict(step.context.get("env", {}), **stand_in().env(step, T.outside(step), n))
    world(step)["run"] = _run(step, "run", n, "--json")


@first("ThenDoes", "brief")
def run_briefs(step):
    """`the driver briefs the batch b1`, of a run of the batch in review: the run's graph wrote the brief of its next
    review for the batch branch's head, and `work batch route` routes the run's entry to the brief (r326)."""
    if not mine(step, "r326"):
        return False
    n, done = _batch(step), world(step).get("run")
    assert done is not None and stand_in().asked(T.outside(step)), (step.text, done and (done.stdout, done.stderr))
    brief = Path(world(step)["folder"]) / "brief.md"
    assert brief.is_file() and "\nHead: %s\n" % _head(step) in brief.read_text(encoding="utf-8"), (step.text, brief)
    routed = world(step)["routed"]["requests"]
    assert [(r["operation"], r["batch"], r["lines"]) for r in routed] == [
        ("batches.brief", n, ["batches#r326"])], (step.text, routed)


def _brief(step):
    found = world(step).get("brief")
    assert found is not None and Path(found).is_file(), (step.text, found)
    return Path(found)


def _head(step):
    return T.git(step, "rev-parse", _batch(step)).strip()


@first("ThenDoes", "brief")
def then_briefs(step):
    """`the driver briefs the batch b1`: once the submit opened the pull request, the route requested the batch's
    brief (r284)."""
    if not mine(step, "r284"):
        return False
    assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request"), step.text
    _routed(step, "batches.brief", "batches#r284")


@first("ThenDoes", "review")
def then_reviews(step):
    """`the driver reviews the proposed change p1`: the brief written, the route requested the review of the batch's
    pull request (r285)."""
    if not mine(step, "r285"):
        return False
    found = _routed(step, "reviews.review", "batches#r285")
    want = T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request")
    assert want and found["change"] == want, (step.text, found, want)
    assert _brief(step).is_file(), step.text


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
    if not mine(step, "r512") or parts(step)[-1][0] != "review folder":
        return False
    assert _brief(step).parent.is_dir(), step.text


@first("ThenPrints", "`work`")
def then_returns(step):
    """`the batches service returns the review brief r2`: the brief's path, its response's content."""
    if not mine(step, "r512") or parts(step)[-1][0] != "review brief":
        return False
    assert _brief(step).name == "brief.md", step.text


@first("ThenDoes", "for")
def then_for_head(step):
    """`the review brief r2 is for the head h1`: its `Head:` the batch branch's newest commit."""
    if not mine(step, "r512"):
        return False
    assert "\nHead: %s\n" % _head(step) in _brief(step).read_text(encoding="utf-8"), step.text


@first("ThenDoes", "holds")
def then_holds(step):
    """`the review folder r1 holds the review brief r2`: its `brief.md`, of the batch."""
    if not mine(step, "r512") or [k for k, _ in parts(step)] != ["review folder", "review brief"]:
        return False
    assert "\nBatch: %s\n" % _batch(step) in _brief(step).read_text(encoding="utf-8"), step.text


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    @first("ThenDoesNot", _verb)
    def then_no_lint(step):
        """`the batches service does not keep the lint check l1`: the brief's runs hold the settings' other check and no
        lint check."""
        if not mine(step, "r512") or parts(step)[-1][0] != "lint check":
            return False
        runs = _brief(step).read_text(encoding="utf-8").split("\n## Runs\n", 1)[1].split("\n## ", 1)[0]
        assert "### `%s`" % CHECKS[1] in runs and LINT not in runs, (step.text, runs)
