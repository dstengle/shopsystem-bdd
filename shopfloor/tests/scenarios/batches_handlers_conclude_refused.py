"""Handlers of batches' lines of the refused concludes `work batch reviewed` keeps and of the mend a first one leads
to (r381, r382, r451-r454, i1428, i1494), first in their keys' chains: the batches service, not a driver, keeps a batch's refused conclude with its reason (r381), a conclude
done keeps none (r382), and a conclude refused for a reply outside the findings form twice in a row has the batch's
proposed change reviewed again (r452). The batch is batches_world's, submitted by `work batch review` and
briefed by `work batch brief`; each `the batch b1 has the refused conclude r1` is one refusal in a row of its conclude,
`work batch reviewed` over a reply outside the findings form saved at the brief's findings file, and of r452 the last
of them the When's, whose envelope `work batch route <batch> --from reviews.conclude --outcome refused --reply <file>`
routes. Of r382 the When's conclude reads a clean reply. Of r451 the reply holds a finding a slip, its item line naming
the slip (`- item: s1 Abandon`), and the first refusal's route requests the mend. Of r453 and r454 that mend is the
request the When's reply is on, routed as done, its reply the mended findings file, or as failed."""
import json
import sys

import batch_findings
import batch_git
import batch_refusals

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g381", "g382", "g451", "g452", "g453", "g454"}
MENDS = {"g453", "g454"}
OUTSIDE = '## Verdict\n\nThe verdict.\n\n## Findings\n\n### Minor observation: a note\n- item: b1 Abandon\n- where: -\n'
SLIPPED = "### Minor observation: a note\n- item: %s Abandon\n- where: -\n"
CLEAN = "## Verdict\n\nThe verdict.\n\n## Findings\n\nNone.\n"
requested = sys.modules["vocab"].vocab4.requested


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("conclude refused", {"before": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused conclude")
@first("GivenK", "review")
@first("GivenK", "review folder")
@first("GivenK", "reply")
@first("GivenK", "findings file")
@first("GivenK", "slip")
@first("GivenDoes", "conclude")
@first("GivenDoes", "mend")
def given_made(step):
    """`a refused conclude r1`, `a review r2`, `the batches service concludes the review r2`: made by the batch's
    `work batch reviewed`, refused or done, that the When runs; `a review folder r1`, `a reply r2`, `a findings file
    f1`: the ones `work batch brief` makes and the When fills; `the driver mends the review r2`: the When's."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the batch b1 has the refused conclude r1`: one refused `work batch reviewed` of the batch in a row; `the batch
    b1 has the review r2`: the review its conclude is of."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("batch", "refused conclude"):
        world(step)["before"].append(n2)
        return None
    return None if (k1, k2) in (("batch", "review"), ("batch", "review folder")) else False


@first("GivenDoes", "hold")
@first("GivenDoes", "holds")
def holds(step):
    """`the reply r2 holds the slip s1`: a finding of the reply whose item line slips; the findings file holds the
    reply and the review folder the findings file, as the brief places them."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("reply", "slip"):
        world(step).setdefault("slips", []).append(n2)
        return None
    return None if (k1, k2) in (("findings file", "reply"), ("review folder", "findings file")) else False


@first("GivenDoesNot", "hold")
@first("GivenDoesNot", "holds")
def holds_not(step):
    """`the reply r2 does not hold the slip s3`: no finding of the reply is written for it."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    return None if (k1, k2) == ("reply", "slip") and n2 not in world(step)["slips"] else False


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _key(step):
    return batch_refusals.conclude_key(_batch(step))


def _run(step, *args, ok=True):
    done = T.run_batch(step, *args)
    assert (done.returncode == 0) == ok, (step.text, args, done.stdout, done.stderr)
    return done


def _briefed(step):
    """The batch submitted and briefed, its pull request open; the findings file its brief names."""
    step.context.setdefault("given", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        step.context["given"].setdefault("item", {}).setdefault(name, {})
    T.prepare(step)
    T.ensure_batch(step)
    batch_git.trees_dir(step.repo)
    n = _batch(step)
    _run(step, "review", n)
    brief = step.repo / _run(step, "brief", n).stdout.strip().splitlines()[-1]
    return step.repo / next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                            if line.startswith("Findings file: "))


@first("WhenHappens", "complete")
@first("WhenHappens", "refuse")
@first("WhenHappens", "fail")
def replies(step):
    """`the reviews service refuses (completes) the request to conclude the review r2`: `work batch reviewed` of the
    batch, refused over a reply outside the findings form once for each refusal in a row before the When's, then the
    When's own, refused over it again or done over a clean reply; of r452, its refusal routed."""
    if not mine(step):
        return False
    findings, n, w = _briefed(step), _batch(step), world(step)
    w["findings"] = findings
    findings.write_text(OUTSIDE if not w.get("slips") else CLEAN.replace("None.", "\n".join(
        SLIPPED % s for s in w["slips"])), encoding="utf-8")
    if MENDS & _tags(step):
        return _mended(step, findings, n, w)
    earlier = w["before"][:-1] if {"g451", "g452"} & _tags(step) else w["before"]
    for _ in earlier:
        _run(step, "reviewed", n, ok=False)
    w["kept before"] = batch_refusals.kept(step.repo, _key(step))
    assert w["kept before"]["count"] == len(earlier), (step.text, w["kept before"])
    if step.term == "complete":
        findings.write_text(CLEAN, encoding="utf-8")
    done = _run(step, "reviewed", n, "--json", ok=step.term == "complete")
    w["envelope"] = json.loads(done.stdout)
    if {"g451", "g452"} & _tags(step):
        w["routed"] = _refusal_routed(step, n, done)
    return None


def _route(step, n, node, outcome, reply=None):
    given = ["--reply", str(reply)] if reply else []
    return json.loads(_run(step, "route", n, "--from", node, "--outcome", outcome, *given, "--json").stdout)["content"]


def _refusal_routed(step, n, done):
    """The route of the refused conclude `done`, its reply the envelope it printed."""
    reply = T.outside(step) / "concluded.json"
    reply.write_text(done.stdout, encoding="utf-8")
    return _route(step, n, "reviews.conclude", "refused", reply)


def _mended(step, findings, n, w):
    """The first conclude refused, its route requesting the mend, and the mend's own reply routed."""
    [mend] = _refusal_routed(step, n, _run(step, "reviewed", n, "--json", ok=False))["requests"]
    assert mend["operation"] == "reviews.mend", (step.text, mend)
    if step.term == "fail":
        w["routed"] = _route(step, n, "reviews.mend", "failed")
        return
    findings.write_text(CLEAN, encoding="utf-8")
    w["routed"] = _route(step, n, "reviews.mend", "done", findings)


def _tags(step):
    return set(requested.scenario(step.request.node).tags)


def _kept(step):
    found = batch_refusals.kept(step.repo, _key(step))
    assert found["count"] >= 1, (step.text, found, world(step)["envelope"])
    return found


for _verb in requested.KEEPS:
    @first("ThenDoes", _verb)
    def keeps(step):
        """`the batches service keeps the refused conclude r3`: a refused conclude of the batch kept, one."""
        if not mine(step):
            return False
        assert _kept(step)["count"] == 1, (step.text, _kept(step))

    @first("ThenDoesNot", _verb)
    def keeps_not(step):
        """`the batches service does not keep the refused conclude r4`: the batch's refused concludes before the
        conclude done were kept, one for each, and none is kept after it."""
        if not mine(step):
            return False
        assert world(step)["kept before"]["count"] >= 1, (step.text, world(step)["kept before"])
        assert batch_refusals.kept(step.repo, _key(step))["count"] == 0, (step.text, batch_refusals.kept(
            step.repo, _key(step)))


@first("ThenDoes", "has")
def has_then(step):
    """`the batch b1 has the refused conclude r3`: kept under the batch's key; `the refused conclude r3 has the reason
    r4`: the reason `work batch reviewed` refused with; `the batch b1 has the proposed change p1`: its pull request,
    the change the route reviews again."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) == ("batch", "refused conclude"):
        _kept(step)
        assert _key(step).startswith(T.batch_name(step, step.names[0]) + "-"), (step.text, _key(step))
        return None
    if (k1, k2) == ("refused conclude", "reason"):
        said = [e["reason"] for e in world(step)["envelope"]["errors"]]
        assert said == [batch_findings.OUTSIDE] and _kept(step)["reason"] == said[0], (step.text, said, _kept(step))
        return None
    if (k1, k2) in (("batch", "proposed change"), ("batch", "pull request")):
        assert T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request"), step.text
        return None
    return False


@first("ThenDoes", "review")
def reviews(step):
    """`the driver reviews the proposed change p1`: the route of the refused conclude requested the review of the
    batch's pull request again, of the scenario's line alone, on the brief already written."""
    if not mine(step):
        return False
    held = world(step)["routed"]["requests"]
    want = T.plan_field(step, next(iter(step.context["given"]["batch"])), "pull_request")
    assert [(r["operation"], r["batch"], r["change"], r["lines"]) for r in held] == [
        ("reviews.review", _batch(step), want, _line(step))], (step.text, held, want)
    assert [r["review brief"] for r in held] == [str(_brief(step))], (step.text, held)


def _line(step):
    return ["batches#r%s" % next(t[1:] for t in _tags(step) if t.startswith("g"))]


def _brief(step):
    return (world(step)["findings"].parent / "brief.md").resolve()


def _mends(step):
    """The slips of the one mend the route requested, of the scenario's line alone: of the batch's review, whose reply
    is in the findings file, on its brief."""
    held = world(step)["routed"]["requests"]
    assert [(r["operation"], r["batch"], r["review"], r["review brief"], r["lines"]) for r in held] == [
        ("reviews.mend", _batch(step), str(world(step)["findings"].resolve()), str(_brief(step)), _line(step))], (
            step.text, held)
    return held[0]["slip"]


@first("ThenDoes", "mend")
def mends(step):
    """`the driver mends the review r4 with the slip s1`: the mend requested is told the slip of the finding written
    for it, one of as many as the reply holds."""
    if not mine(step):
        return False
    told = _mends(step)
    assert len([t for t in told if "%s Abandon" % step.names[1] in t]) == 1, (step.text, told)
    assert len(told) == len(world(step)["slips"]), (step.text, told)


@first("ThenDoesNot", "mend")
def mends_not(step):
    """`the driver does not mend the review r4 with the slip s3`: the mend is told of no slip the reply does not
    hold."""
    if not mine(step):
        return False
    told = _mends(step)
    assert told and not [t for t in told if step.names[1] in t], (step.text, told)


@first("ThenDoes", "conclude")
def concludes(step):
    """`the driver concludes the review r3`: the route of the mend done requested the conclusion of the batch's review,
    the mended reply."""
    if not mine(step):
        return False
    held = world(step)["routed"]["requests"]
    assert [(r["operation"], r["batch"], r["review"], r["lines"]) for r in held] == [
        ("reviews.conclude", _batch(step), str(world(step)["findings"]), _line(step))], (step.text, held)
