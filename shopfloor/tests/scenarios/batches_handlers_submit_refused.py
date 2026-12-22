"""Handlers of batches' lines of the refused submits `work batch review` keeps (r511, i1361, i1736) and the Givens of a
batch's refused submits in a row (r339, r341-r343): the batches service, not a driver, keeps a batch's refused submit
with its reason, so any driver reads the count. Of r511 the When runs `work batch review` itself, no driver, over a
batch whose tests fail while the checks of its next review brief run beside them, and the Thens read what batch_refusals
keeps of the batch's submit and that no review folder of the batch holds a brief or a check's run. Of r339 and r341-r343 each `the batch b1
has the refused submit r2` is one refusal in a row of the batch's submit, the last of them the When's: `earlier` runs
`work batch review`, refused for the When's own reason, once for each before it."""
import sys

import batch_refusals
import batch_rerun

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
KEPT = {"r511"}
IN_A_ROW = {"r339", "r341", "r342", "r343", "r351", "r359", "r360", "r373", "r460", "r461", "r566",
            "r567"}
FAILING = '[batch]\ntests = "python3 -c \\"raise SystemExit(1)\\""\n'
requested = sys.modules["vocab"].vocab4.requested


def _tags(step):
    found = requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("/batches.feature"):
        return set()
    return set(found.tags)


def mine(step, groups=KEPT):
    return bool(groups & _tags(step))


def world(step):
    return step.context.setdefault("submit refused", {"before": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "review brief")
@first("GivenK", "head")
def given_brief(step):
    """`a review brief r4`, `a head h1`: the brief a refused submit could keep, and the batch branch's head."""
    if not mine(step):
        return False


@first("GivenDoes", "for")
def brief_for(step):
    """`the review brief r4 is for the head h1`: what a brief the refused submit kept would be for. None is written
    before the When, whose refusal changes nothing (U17)."""
    if not mine(step):
        return False


@first("GivenK", "refused submit")
@first("GivenK", "reason")
def introduced(step):
    """`a refused submit r2`, `a reason r2`: made by the refused `work batch review` the batch's `has` stands for."""
    if not mine(step, KEPT | IN_A_ROW):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the batch b1 has the refused submit r2`: one more refused `work batch review` of the batch in a row, the last
    the When's; `the refused submit r1 has the reason r2`: the reason of the latest, the When's."""
    if mine(step) and [k for k, _ in parts(step)] == ["batch", "head"]:
        return None
    if not mine(step, IN_A_ROW):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("batch", "refused submit"):
        world(step)["before"].append(n2)
        return None
    if (k1, k2) == ("refused submit", "reason"):
        world(step)["reason"] = n2
        return None
    return False


def key(step):
    return batch_refusals.submit_key(T.batch_name(step, next(iter(step.context["given"]["batch"]))))


def earlier(step, batch):
    """`work batch review` of the batch `batch` refused once for each of its refused submits in a row before the
    When's, each kept by the review itself."""
    for _ in world(step)["before"][1:]:
        done = T.run_batch(step, "review", batch, "--json")
        assert done.returncode != 0, (step.text, done.stdout, done.stderr)
    found = batch_refusals.kept(step.repo, batch_refusals.submit_key(batch))
    assert found["count"] == max(len(world(step)["before"]) - 1, 0), (step.text, found)


@first("GivenDoes", "submit")
def submitting(step):
    """`the batches service submits the batch b1`: the request the When's reply is on."""
    if not mine(step):
        return False


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to submit the batch b1`: `work batch review` of the batch, run by no
    driver, refused over tests that fail."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    step.context["delivery"] = FAILING
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    done = T.run_batch(step, "review", batch)
    assert done.returncode != 0, (step.text, done.stdout, done.stderr)
    world(step)["done"] = done


def _kept(step):
    found = batch_refusals.kept(step.repo, key(step))
    assert found["count"] >= 1, (step.text, found, world(step)["done"].stdout, world(step)["done"].stderr)
    return found


for _verb in requested.KEEPS:
    @first("ThenDoes", _verb)
    def keeps(step):
        """`the batches service keeps the refused submit r2`: a refused submit of the batch kept, one."""
        if not mine(step):
            return False
        assert _kept(step)["count"] == 1, (step.text, _kept(step))


@first("ThenDoes", "has")
def has_then(step):
    """`the batch b1 has the refused submit r2`: kept under the batch's key; `the refused submit r2 has the reason r3`:
    the reason of the refusal `work batch review` printed (batch_refusals' `reason`), with the tests it failed."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    found = _kept(step)
    if (k1, k2) == ("batch", "refused submit"):
        assert key(step).startswith(T.batch_name(step, step.names[0]) + "-"), (step.text, key(step))
        return None
    if (k1, k2) == ("refused submit", "reason"):
        done = world(step)["done"]
        said = done.stderr[done.stderr.index("work batch review:"):] if "work batch review:" in done.stderr else (
            done.stdout)
        batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
        why = batch_refusals.reason(said, batch_rerun.kept(step.repo, batch))
        assert found["reason"] and found["reason"] == why, (step.text, found, why)
        return None
    return False


for _verb in requested.KEEPS:
    @first("ThenDoesNot", _verb)
    def keeps_no_brief(step):
        """`the batches service does not keep the review brief r4`: no review folder of the batch holds a brief, nor the
        run of one's check, which `work batch review` makes beside its tests."""
        if not mine(step) or parts(step)[-1][0] != "review brief":
            return False
        batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
        held = list(T.batch_git.trees_path(step.repo).glob("%s-review-*/*" % batch))
        assert not held, (step.text, held)
