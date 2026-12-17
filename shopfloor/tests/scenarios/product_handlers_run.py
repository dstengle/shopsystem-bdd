"""Handlers of features/product.feature's slice run (product r125-r133, r136-r141, r159-r163, i1689, i1697, i1694,
i1695; decisions 0219, 0220), product.run's graph, `local`s tried before product_handlers', taking only a step of a
scenario of their groups (`mine`). Its operations are unexposed, so the When runs product_run in the test's process
over a stand-in designers port (`Designers`: each slice it designs kept, the design failed where the When fails it), a
stand-in questions port (`Questions`: each slice it puts to the person kept), the slice `delegated` where a Given gives
it that mode or says the product service designs it, `involved` where a Given gives it that mode or says the product
service asks the person about it, else of no mode, a stand-in check (`Checks`: the
slice's check, refused naming the item `i1` where the When refuses it or completes or fails a report or a remedy, the
remedy failed where the When fails it) and a stand-in transactions port (`Port`) that keeps
each request it takes and answers each read of the state with the next status of its script: the status a Given gives
the transaction (`the status of the transaction t1 is `open``), then `delivered` after an `open` or an `accepted`
one, else `delivered` alone, with the resolution `RESOLUTION`; a read past its script fails the scenario, so a run
that reads on never hangs. The product file holds the slice `s1` of the job `keep-notes`, its use case name
`backlog.idea` and its bounded context `bounded-context/example.org/notes`, marked and open, committed. Every When
runs the slice (the completion of an open, a read or a close is one of its node runs), but `the product service closes
the slice s1 with the transaction t1`, which closes it with a delivered transaction. The Thens read the port's
requests in order, the run's end (its transaction, or its refusal and what it names) and the kept product file."""
import itertools
import sys
from pathlib import Path

import product_store
from plumbing.shop_refused import Refused

P = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/product_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
GROUPS = {"g%d" % n for n in [*range(125, 134), *range(136, 142), *range(159, 164)]}
DECISION = "0301"
SLICE, JOB, USE_CASE, CONTEXT = "s1", "keep-notes", "backlog.idea", "bounded-context/example.org/notes"
ITEM = "i1"
FAILS_CHECK = ("refuses the request to check", "request to report", "request to remedy")
RESOLUTION = "notes#r1-r3 at 1.4.0"
STATEMENT = "When a change is wanted, the developer wants it specified, so they can build it."
WAITING = ("open", "accepted")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "product" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("slice run", {"status": None})


class Port:
    """A stand-in transactions port: each request kept in order, each read answered from the script."""

    def __init__(self, statuses):
        self.statuses, self.calls = list(statuses), []

    def open_transaction(self, root, asker, slice_id, use_case, context):
        self.held = {"id": "%s-1" % slice_id, "status": "open", "asker": asker, "slice": slice_id,
                     "use_case": use_case, "context": context, "resolution": None}
        self.calls.append(("open", dict(self.held)))
        return dict(self.held)

    def read_state(self, root, ident):
        assert self.statuses, "the run read the state of %s past the port's script: %s" % (ident, self.calls)
        status = self.statuses.pop(0)
        found = {**self.held, "id": ident, "status": status,
                 "resolution": RESOLUTION if status == "delivered" else None}
        self.calls.append(("read", dict(found)))
        return found


class Checks:
    """A stand-in check of the slice, its defect's report and its item's remedy: each request kept in order, the check
    refused naming the item `ITEM` when `fails`, the remedy failed when `unremedied`."""

    def __init__(self, fails, unremedied):
        self.fails, self.unremedied, self.calls = fails, unremedied, []

    def check(self, root, ident, transaction):
        self.calls.append(("check", ident, transaction["id"]))
        if self.fails:
            raise Refused("{names}: its check fails: tests/scenarios/test_notes.py", reason="check failed",
                          names=["item:%s" % ITEM, "slice:%s" % ident])
        return ident

    def report(self, root, ident, item, _says):
        self.calls.append(("report", ident, item))

    def remedy(self, root, ident, item):
        self.calls.append(("remedy", ident, item))
        if self.unremedied:
            raise Refused("{names}: shapers.remedy failed: no reply", reason="shapers.remedy failed",
                          names=["item:%s" % item])
        return ["i2"]


class Designers:
    """A stand-in designers port: each slice it is asked to design kept, before or after the transactions port's
    requests (`port`), the design-decision `DECISION` given back, or the request failed naming the slice when
    `fails`."""

    def __init__(self, fails, port):
        self.fails, self.port, self.calls = fails, port, []

    def design_slice(self, root, ident, entry):
        self.calls.append((ident, entry.get("use_case"), entry.get("context"), len(self.port.calls)))
        if self.fails:
            raise Refused("{names}: designers.design slice failed: no reply", reason="designers.design slice failed",
                          names=["slice:%s" % ident])
        return DECISION


class Questions:
    """A stand-in questions port: each slice it is asked to put to the person kept, before or after the transactions
    port's requests (`port`), the person's answer kept as the design-decision `DECISION`."""

    def __init__(self, port):
        self.port, self.calls = port, []

    def ask_about_slice(self, root, ident, entry):
        self.calls.append((ident, entry.get("use_case"), entry.get("context"), len(self.port.calls)))
        return DECISION


def given(step):
    """Every Given of these groups: the status a Given gives the transaction and the mode a Given gives the slice
    kept, the rest the world itself (a slice the product service designs is `delegated`, one it asks the person
    about `involved`)."""
    if not mine(step):
        return False
    if "the status of the transaction" in step.text:
        world(step)["status"] = step.text.rsplit("`", 2)[-2]
    elif "the mode of the slice" in step.text:
        world(step)["mode"] = step.text.rsplit("`", 2)[-2]
    elif "designs the slice" in step.text:
        world(step)["mode"] = "delegated"
    elif "asks the person about the slice" in step.text:
        world(step)["mode"] = "involved"
    return None


def _product(step):
    mode = world(step).get("mode")
    product = {"id": "example.org", "actors": ["the developer"],
               "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}},
               "contexts": {CONTEXT: {"addresses": []}},
               "slices": {SLICE: {"job": JOB, "use_case": USE_CASE, "context": CONTEXT, "mark": "marked",
                                  "status": "open", **({"mode": mode} if mode else {})}}}
    (step.repo / P.REL).parent.mkdir(parents=True, exist_ok=True)
    (step.repo / P.REL).write_text(product_store.render(product), encoding="utf-8")
    step.context["head"] = W.init(step.repo)


def requests(step):
    """The slice run, or the slice closed with a delivered transaction."""
    if not mine(step):
        return False
    w = world(step)
    _product(step)
    status = w["status"]
    w["port"] = port = Port(([status] if status else []) + (["delivered"] if status in WAITING or not status else []))
    w["said"], w["waits"] = [], []
    w["checks"] = checks = Checks(any(x in step.text for x in FAILS_CHECK), "fails the request to remedy" in step.text)
    w["designers"] = designers = Designers("fails the request to design" in step.text, port)
    w["questions"] = questions = Questions(port)
    product_run = P.scripts("product_run")     # imported when run, so an audit by an earlier plugin loads this file
    w["closed"] = "closes the slice" in step.text
    try:
        if w["closed"]:
            w["transaction"] = {"id": "%s-1" % SLICE, "status": "delivered", "slice": SLICE, "resolution": RESOLUTION}
            w["ended"] = product_run.close(step.repo, SLICE, w["transaction"])
        else:
            w["ended"] = product_run.run(step.repo, SLICE, port=port, wait=w["waits"].append, said=w["said"].append,
                                         checks=checks, designers=designers, questions=questions)
        w["refused"] = None
    except Refused as why:
        w["refused"] = why
    return None


def _slice(step):
    return P.kept(step).get("slices", {}).get(SLICE, {})


def _reads_after(calls, status):
    """Whether a read of the transaction follows the request whose answer was `status` (the open, with None)."""
    for (kind, got), (after, again) in itertools.pairwise(calls):
        if (status is None and kind == "open" or status is not None and got["status"] == status) and (
                after == "read" and again["id"] == got["id"]):
            return True
    return False


def then(step):
    """The port's requests, the run's end and the kept product file, as each Then says (see the module)."""
    if not mine(step) or "port" not in world(step):
        return False
    w, text = world(step), step.text
    calls, refused = w["port"].calls, w["refused"]
    opened = calls[0][1] if calls and calls[0][0] == "open" else {}
    if text.startswith("the transaction t1 is for"):
        assert opened.get("slice") == SLICE, calls
    elif "has the use case name" in text:
        assert opened.get("use_case") == _slice(step).get("use_case") == USE_CASE, (calls, _slice(step))
    elif "has the bounded context" in text:
        assert opened.get("context") == _slice(step).get("context") == CONTEXT, (calls, _slice(step))
    elif "designs the slice" in text:       # before any request of the transactions port
        assert w["designers"].calls == [(SLICE, USE_CASE, CONTEXT, 0)], (w["designers"].calls, calls)
    elif "asks the person about the slice" in text:     # before any request of the transactions port, not designed
        assert w["questions"].calls == [(SLICE, USE_CASE, CONTEXT, 0)], (w["questions"].calls, calls)
        assert not w["designers"].calls, w["designers"].calls
    elif "opens the transaction" in text:
        assert (opened.get("slice"), opened.get("use_case"), opened.get("context")) == (SLICE, USE_CASE, CONTEXT), calls
        if w.get("mode") == "delegated":       # opened once the designers complete the design of the slice
            assert w["designers"].calls == [(SLICE, USE_CASE, CONTEXT, 0)], (w["designers"].calls, calls)
        if w.get("mode") == "involved":        # opened once the questions service completes asking the person
            assert w["questions"].calls == [(SLICE, USE_CASE, CONTEXT, 0)], (w["questions"].calls, calls)
    elif "reads the state" in text:
        assert _reads_after(calls, w["status"]), (w["status"], calls)
    elif "checks the slice" in text:
        assert ("check", SLICE, "%s-1" % SLICE) in w["checks"].calls and calls[-1][1]["status"] == "delivered", (
            w["checks"].calls, calls)
    elif "reports the defect" in text:
        assert ("report", SLICE, ITEM) in w["checks"].calls, w["checks"].calls
    elif "remedies the item" in text:
        assert w["checks"].calls[-2:] == [("report", SLICE, ITEM), ("remedy", SLICE, ITEM)], w["checks"].calls
    elif "names the item" in text:
        assert refused is not None and "item:%s" % ITEM in refused.names and ITEM in str(refused), refused
    elif "closes the slice" in text or "status of the slice s1 to `closed`" in text:
        assert refused is None and _slice(step).get("status") == "closed", (refused, P.kept(step))
        assert w["closed"] or w["checks"].calls[-1:] == [("check", SLICE, "%s-1" % SLICE)], w["checks"].calls
    elif "keeps the resolution" in text or "has the resolution" in text:
        assert _slice(step).get("resolution") == RESOLUTION, P.kept(step)
    elif "to run the slice" in text and "refuses" not in text:     # completes the request to run (exits successfully)
        assert refused is None and w["ended"] and w["ended"]["status"] == "delivered", (refused, w["ended"])
        assert _slice(step).get("status") == "closed", P.kept(step)
    elif "this request" in text:
        assert refused is None and P.git(step.repo, "show", "--name-only", "--format=", "HEAD").split() == [P.REL]
        assert P.git(step.repo, "rev-parse", "HEAD").strip() != step.context["head"]
    elif "refuses the request to run" in text:
        assert refused is not None and _slice(step).get("status") == "open", (refused, P.kept(step))
        if w["designers"].fails:        # the design failed: no transaction opened for the slice
            assert not calls, calls
    elif "names the slice" in text:
        assert refused is not None and "slice:%s" % SLICE in refused.names and SLICE in str(refused), refused
    elif "names the status of the transaction" in text:
        assert refused is not None and "status:%s" % w["status"] in refused.names, refused
        assert w["status"] in str(refused), refused
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
W.local("WhenHappens")(requests)
W.local("WhenRuns")(requests)
for _template in ("ThenDoes", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
sys.modules["vocab"].handler("WhenRequests", "product.run")(requests)     # claims `features vocab --check` sees
sys.modules["vocab"].handler("WhenRequests", "product.close slice")(requests)
sys.modules["vocab"].handler("WhenRequests", "product.check slice")(requests)
sys.modules["vocab"].handler("WhenRequests", "designers.design slice")(requests)
sys.modules["vocab"].handler("WhenRequests", "questions.ask about slice")(requests)
for _verb in ("open", "check", "ask"):     # design, report, remedy: context_runs_handlers_then claims them; W.local chains both
    sys.modules["vocab"].handler("ThenDoes", _verb)(then)
