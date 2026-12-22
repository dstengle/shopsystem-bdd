"""Handlers of the context checks of a shop run as a batch is submitted (reviews r48, r49, r51-r54, i1840, i1847) and of the refused submit
of one that breaks routed (batches r566, r567), each taking only a step of these scenarios (`mine`), first in its key's
chain. Over batches_world's batch, the scenario's repository is one bounded context of a shop: beside it, a shop file
lists the context folder `c1` by its context name, whose settings file holds one context check, which watches the file
the kept change of the scenario's item adds (`src/<item>.txt`), or, where the scenario has no such kept change, a file
nobody touches. The check's tests are a real pytest run of `c1`, each writing its name to a log outside the repository
(`LOG`); one that breaks fails while the watched file is there. A test the check does not have is in a file of `c1` its
test invocation leaves out.

The When of reviews runs `work batch review`; that of batches runs it once for each refused submit in a row
(batches_handlers_submit_refused's `before`), then `work batch route` of the last one's envelope. A second item in the
batch, whose kept change touches no watched file, is never repaired nor parked. The Thens read the log, the test runs
batch_timings keeps, the refusal and the route's requests."""
import json
import sys

import batch_driver
import batch_refusals
import batch_timings
from plumbing import layout, shop_layout, toml_edit

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
requested = sys.modules["vocab"].vocab4.requested
parts = F.parts
GROUPS = {"reviews": {"r48", "r49", "r51", "r52", "r53", "r54"}, "batches": {"r566", "r567"}}
BREAKING = "breaking scenario"
FOLDER = "c1"
NAMED = "pages"              # the context name the shop file lists the folder by
UNTOUCHED = "src/untouched.txt"
FILE = "checks/test_%s.py"   # the test file of each test, below the context folder
RUNS = "def test_%s():\n    open(%r, 'a').write('%s\\n')\n"
BREAKS = RUNS + "    assert not __import__('pathlib').Path(__file__).parents[2].joinpath(%r).exists(), 'broke here'\n"


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and bool(GROUPS.get(requested.capability(step.request.node), set()) & set(found.tags))


def world(step):
    return step.context.setdefault("context checks", {"has": [], "not": [], "breaks": [], "touched": False})


def first(template, term):
    """`four`, the handler put first in its key's chain, asked only of these scenarios' steps."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _kinds(step):
    return tuple(k for k, _ in parts(step))


for _kind in ("settings file", "context folder", "shop file", "context name", "context check", "worktree", "commit",
              "file", "test", "test run"):
    @first("GivenK", _kind)
    def given_thing(step):
        """`a shop file s1`, `a context check c2`, `a test t3`, ...: made by what the other Givens say of them."""


@first("GivenDoes", "has")
def has(step):
    """What the batch, the item, the task and the context check have; the context name is `NAMED`'s."""
    if "refused submit" in _kinds(step):
        return False
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) == ("batch", "task"):
        T.given(step, "task", n2)["batch"] = n1
    elif (k1, k2) == ("item", "task"):
        T.given(step, "task", n2).update(item=n1, status="done")
    elif (k1, k2) == ("context check", "test"):
        world(step)["has"].append(n2)
    else:
        assert (k1, k2) in (("batch", "worktree"), ("context folder", "context name"), ("task", "commit"),
                            ("batch", "test run")), step.text


@first("GivenDoesNot", "has")
def has_not(step):
    """`the context check c2 does not have the test t5`: in a file its test invocation leaves out."""
    assert _kinds(step) == ("context check", "test"), step.text
    world(step)["not"].append(parts(step)[1][1])


@first("GivenDoes", "holds")
def holds(step):
    """The shop file's context folder, its settings file, its context check, and the workspace's kept change."""
    return False if _kinds(step) == ("batch", "item") or "base merge" in _kinds(step) else None


@first("GivenDoes", "touch")
def touches(step):
    """`the kept change k1 touches the file f1`: the file the item's build adds."""
    world(step)["touched"] = True


@first("GivenDoes", "watch")
@first("GivenDoes", "select")
@first("GivenDoes", "submit")
def said(step):
    """`the context check c2 watches the file f1`: its setting names the file (`_shop`); `the test run t2 selects the
    test t3` (r49): the run the submit is not to keep; `the driver submits the batch b1`: what the When replies to."""


@first("GivenDoes", "fail")
def breaks(step):
    """`the test t2 breaks`: it fails while the watched file is there; `no test of the context check c2 breaks`, `no
    scenario breaks in a workspace of the batch b1`: none does."""
    kind, name = parts(step)[0]
    if kind == "test" and name:
        world(step)["breaks"].append(name)
    else:
        assert step.text.startswith("no "), step.text


def _shop(step):
    """The shop file, the context folder, its settings and its tests, written before the batch is made."""
    held, folder = world(step), step.repo / FOLDER
    items = [i for i in step.context.get("given", {}).get("item", {})] or [T.OWN_IN]
    held["file"] = "src/%s.txt" % B.ident(items[0])
    if not held["has"]:       # a scenario that names no test of the check
        held["has"].append("t0")
    log = held["log"] = T.outside(step) / "context-tests.log"
    for name in held["has"] + held["not"]:
        path = folder / (FILE % name)
        path.parent.mkdir(parents=True, exist_ok=True)
        form = held.get("forms", {}).get(name, BREAKS)     # one that succeeds alone (batches_handlers_context_checks_alone)
        path.write_text(form % (name, str(log), name, held["file"]) if name in held["breaks"] else RUNS % (
            name, str(log), name))
    settings = layout.default(folder).delivery
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(toml_edit.with_key("", ("context_checks",), ("page",), {
        "watches": [held["file"] if held["touched"] else UNTOUCHED],
        "tests": "python3 -m pytest -q -p no:cacheprovider %s" % " ".join(FILE % n for n in held["has"])}))
    shop_layout.file(step.repo).write_text(shop_layout.render({"own": ".", NAMED: FOLDER}))


def _made(step):
    step.context.setdefault("given", {})
    _shop(step)
    T.prepare(step)
    T.ensure_batch(step)
    world(step)["batch"] = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    world(step)["head"] = T.git(step, "rev-parse", world(step)["batch"])
    return world(step)["batch"]


@first("WhenRuns", "`work batch review`")
def submits(step):
    """`the person submits the batch b1`."""
    step.context["result"] = T.run_batch(step, "review", _made(step), "--json")


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason`: refused once
    for each refused submit in a row, then the last one routed."""
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        T.given(step, "item", name)
    B.write_item(step, T.OWN_IN, title="an item whose change no context check watches", status="in-batch")
    T.given(step, "item", T.OWN_IN)
    batch, before = _made(step), step.context.get("submit refused", {}).get("before", [])
    for _ in before or [None]:
        done = T.run_batch(step, "review", batch, "--json")
        assert done.returncode != 0, (step.text, done.stdout, done.stderr)
    errors = json.loads(done.stdout)["errors"]
    assert [e["reason"] for e in errors] == [BREAKING], (step.text, errors)
    world(step)["kept"] = batch_refusals.kept(step.repo, batch_refusals.submit_key(batch))
    assert world(step)["kept"]["count"] == max(len(before), 1), (step.text, world(step)["kept"])
    reply = T.outside(step) / "submit-watched.json"
    reply.write_text(done.stdout, encoding="utf-8")
    routed = T.run_batch(step, "route", batch, "--from", "batches.submit", "--outcome", "refused", "--reply", str(reply),
                         "--json")
    assert routed.returncode == 0, (step.text, routed.stdout, routed.stderr)
    world(step)["routed"] = json.loads(routed.stdout)["content"]


def _ran(step):
    """The names of the tests of the context check's folder that ran, as each wrote it."""
    log = world(step)["log"]
    return log.read_text().split() if log.is_file() else []


def _test_runs(step):
    """The batch's test runs kept that are of a context check."""
    return [e for e in batch_timings.of(step.repo, world(step)["batch"]) if e.get("context")]


def _named_test(name):
    return "%s/%s::test_%s" % (FOLDER, FILE % name, name)


def _done(step):
    assert step.context["result"].returncode == 0, (step.text, step.context["result"])


def keeps(step):
    """`the batches service keeps the test run t2`, `... the proposed change p1`: the submit done."""
    _done(step)
    if _kinds(step)[-1] == "test run":
        found = _test_runs(step)
        assert [(e["context"], e["kind"], e["passed"]) for e in found] == [(NAMED, "review", True)], (step.text, found)
    elif step.context.get("awaiting"):      # the base merge pushed (batches_handlers_base_merge)
        return False
    else:
        assert T.plan_field(step, "b1", "pull_request"), step.text


def keeps_not(step):
    """`the batches service does not keep the test run t2`: the batch submitted, with no test of the check run."""
    assert _kinds(step)[-1] == "test run", step.text
    _done(step)
    assert not _ran(step) and not _test_runs(step), (step.text, _ran(step), _test_runs(step))
    assert T.plan_field(step, "b1", "status") == "in-review", step.text


for _verb in requested.KEEPS:
    first("ThenDoes", _verb)(keeps)
    first("ThenDoesNot", _verb)(keeps_not)


@first("ThenDoes", "has")
def has_then(step):
    """`the batch b1 has the test run t2`, `... the proposed change p1`: kept under the batch; `the batch b1 has the
    batch brief b2`: the one the repair is given."""
    if _kinds(step)[-1] == "test run":
        assert _test_runs(step), step.text
    elif _kinds(step)[-1] == "batch brief":
        want = str(batch_driver.path(step.repo, world(step)["batch"]))
        assert all(r["batch brief"] == want for r in _requests(step, "implementers.repair", "batches#r566")), step.text
    elif step.context.get("awaiting"):
        return False
    else:
        assert T.plan_field(step, "b1", "pull_request"), step.text


@first("ThenDoes", "select")
@first("ThenDoesNot", "select")
def selects_then(step):
    """`the test run t2 selects the test t3`: it ran, once; `does not select the test t5`: it did not."""
    ran = _ran(step).count(parts(step)[1][1])
    assert ran == (1 if step.template == "ThenDoes" else 0), (step.text, _ran(step))


def _requests(step, operation, line):
    """The route's requests, each of `operation` and of the scenario's own line alone, the run not ended."""
    found = world(step)["routed"]
    assert found["ends"] is None and found["requests"], (step.text, found)
    assert all(r["operation"] == operation and r["lines"] == [line] for r in found["requests"]), (step.text, found)
    return found["requests"]


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1 with the file f1 and the test t2 and the batch brief b2`: that task alone, on its
    own branch, with the watched file it touches and the breaking test."""
    found = _requests(step, "implementers.repair", "batches#r566")
    task = step.names[0]
    assert [r["task"] for r in found] == [T.task_id(step, task)], (step.text, found)
    want = {"file": [world(step)["file"]], "branch": T.task_row(step, task)[1], "scenario": [],
            "test": [_named_test(world(step)["breaks"][0])]}
    assert {k: found[0][k] for k in want} == want, (step.text, want, {k: found[0][k] for k in want})


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: that item alone, at the batch's third refused submit in a row."""
    found = _requests(step, "batches.park", "batches#r567")
    assert [r["item"] for r in found] == [B.ident(step.names[-1])], (step.text, found)


@first("ThenDoes", "name")
def names(step):
    """`the batches service names the context name c2`, `... the test t1`, `... `breaking scenario``: the refusal's
    names and reason, the batch's branch where it was (U17); `the driver names the reason r2`: the park's question."""
    if "routed" in world(step):
        kept = world(step)["kept"]
        found = _requests(step, "batches.park", "batches#r567")
        assert kept["count"] == 3 and kept["reason"] and all(kept["reason"] in r["question"] for r in found), (
            step.text, kept, found)
        return
    done = step.context["result"]
    assert done.returncode == 1, (step.text, done.stdout, done.stderr)
    error = json.loads(done.stdout)["errors"][0]
    want = {"context name": "context name:%s" % NAMED,
            "test": "test:%s" % _named_test((world(step)["breaks"] or [None])[0])}.get(_kinds(step)[-1])
    if want is None:
        assert "`%s`" % error["reason"] in step.text and error["reason"] == BREAKING, (step.text, error)
    else:
        assert want in error["names"], (step.text, error)
    assert T.git(step, "rev-parse", world(step)["batch"]) == world(step)["head"], step.text
    was = T.given(step, "batch", "b1").get("status", "building")
    assert T.plan_field(step, "b1", "status") == was, step.text
