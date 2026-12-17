"""Handlers of features/product.feature's slice run (product r125-r133, i1689; decision 0219), product.run's graph,
`local`s tried before product_handlers', taking only a step of a scenario of their groups (`mine`). Its operations are
unexposed, so the When runs product_run in the test's process over a stand-in transactions port (`Port`) that keeps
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
GROUPS = {"g%d" % n for n in range(125, 134)}
SLICE, JOB, USE_CASE, CONTEXT = "s1", "keep-notes", "backlog.idea", "bounded-context/example.org/notes"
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


def given(step):
    """Every Given of these groups: the status a Given gives the transaction kept, the rest the world itself."""
    if not mine(step):
        return False
    if "the status of the transaction" in step.text:
        world(step)["status"] = step.text.rsplit("`", 2)[-2]
    return None


def _product(step):
    product = {"id": "example.org", "actors": ["the developer"],
               "jobs": {JOB: {"actors": ["the developer"], "statement": STATEMENT, "needs": []}},
               "contexts": {CONTEXT: {"addresses": []}},
               "slices": {SLICE: {"job": JOB, "use_case": USE_CASE, "context": CONTEXT, "mark": "marked",
                                  "status": "open"}}}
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
    product_run = P.scripts("product_run")     # imported when run, so an audit by an earlier plugin loads this file
    try:
        if "closes the slice" in step.text:
            w["transaction"] = {"id": "%s-1" % SLICE, "status": "delivered", "slice": SLICE, "resolution": RESOLUTION}
            w["ended"] = product_run.close(step.repo, SLICE, w["transaction"])
        else:
            w["ended"] = product_run.run(step.repo, SLICE, port=port, wait=w["waits"].append, said=w["said"].append)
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
    elif "opens the transaction" in text:
        assert (opened.get("slice"), opened.get("use_case"), opened.get("context")) == (SLICE, USE_CASE, CONTEXT), calls
    elif "reads the state" in text:
        assert _reads_after(calls, w["status"]), (w["status"], calls)
    elif "closes the slice" in text or "status of the slice s1 to `closed`" in text:
        assert refused is None and _slice(step).get("status") == "closed", (refused, P.kept(step))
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
for _template in ("ThenDoes", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
sys.modules["vocab"].handler("WhenRequests", "product.run")(requests)     # claims `features vocab --check` sees
sys.modules["vocab"].handler("WhenRequests", "product.close slice")(requests)
sys.modules["vocab"].handler("ThenDoes", "open")(then)
