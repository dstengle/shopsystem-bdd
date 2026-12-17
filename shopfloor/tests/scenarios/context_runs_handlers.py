"""Handlers of features/context-runs.feature (context-runs r1-r15, i1688; decision 0219), context.run's graph, each
taking only a step of a scenario of the capability (`mine`). Its operations are unexposed, so every When runs the
transaction `T` through context_run in the test's process over stand-in ports (`Stand`), which keep each request they
take in order and answer each as the When says: the service and the request it names (`the designers service fails
the request to design ...`) refused or failed, every other one completed. The designers return the design-decision
`DECISION`; the shapers the item `i1`, which serves the transaction; each batch opened is `batch-<n>`, and its run
delivers that item, but the first run of one a Given says is not `delivered`, so that a run with it reaches a second
batch. `the person receives the transaction t1` receives it in place of a run. The Thens read the requests in order
(each step's request following the one before it) and the run's end, its transaction delivered or its refusal and
what it names."""
import importlib
import sys

from plumbing import plugin_home
from plumbing.shop_refused import Refused

W = sys.modules["shop_work_queue_world"]
T, DECISION, ITEM = "s1-1", "0301", "i1"
RESOLUTION = "notes#r1-r3 at 1.4.0"
NOT_DONE = ("refuses", "fails")


def scripts(name):
    """The plugin's module `name`, imported when a step runs, so an audit by an earlier plugin loads this file."""
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    return importlib.import_module(name)


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "context-runs"


def world(step):
    return step.context.setdefault("context run", {"late": False})


class Stand:
    """Every stand-in port in one: each request kept in order as (request, *what it names), the one `failing` names
    refused."""

    def __init__(self, failing, late):
        self.failing, self.late, self.calls, self.runs, self.transactions = failing, late, [], 0, self
        self.designers = self.shapers = self.batches = self.backlog = self

    def _take(self, request, *named):
        self.calls.append((request, *named))
        if request == self.failing:
            raise Refused("{names}: %s refused" % request, reason="%s refused" % request,
                          names=["%s:%s" % ("batch" if request in ("open", "run") else "transaction", named[0])])

    def answer(self, root, ident, status):
        self._take("answer", ident, status)
        return {"id": ident, "status": status}

    def design(self, root, transaction):
        self._take("design", transaction["id"])
        return DECISION

    def shape(self, root, transaction, decision):
        self._take("shape", transaction["id"], decision)
        return [ITEM]

    def open(self, root):
        self._take("open", "batch-%d" % (1 + sum(c[0] == "open" for c in self.calls)))
        return self.calls[-1][1]

    def run(self, root, batch):
        self._take("run", batch)
        self.runs += 1

    def serving(self, root, ident):
        return [{"name": ITEM, "status": "delivered" if self.runs > (1 if self.late else 0) else "ready"}]

    def resolution(self, root, ident):
        return RESOLUTION

    def deliver(self, root, ident, resolution):
        self._take("deliver", ident, resolution)
        return {"id": ident, "status": "delivered", "resolution": resolution}


def given(step):
    """`the status of the item i1 is not `delivered``: its first batch run leaves it so; the rest the world itself."""
    if not mine(step):
        return False
    if "the status of the item" in step.text and " not " in step.text:
        world(step)["late"] = True
    return None


FAILING = {"to answer": "answer", "to design": "design", "to shape": "shape", "to open": "open", "to run the batch":
           "run", "to deliver": "deliver"}


def requests(step):
    """The transaction run, or received, its stand-in ports answering as the When says."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    failing = next((v for k, v in FAILING.items() if k in text), None) if any(
        " %s " % x in text for x in NOT_DONE) else None
    w["stand"] = stand = Stand(failing, w["late"])
    w["said"] = []
    context_run = scripts("context_run")
    ports = context_run.Ports(stand, stand, stand, stand, stand)
    try:
        ask = context_run.receive if " receives " in text else context_run.run
        w["ended"], w["refused"] = ask(step.repo, T, ports, said=w["said"].append), None
    except Refused as why:
        w["ended"], w["refused"] = None, why
    return None


def _follows(calls, request, after):
    """Whether a request `request` (a tuple's head) comes right after one `after` names (None: first)."""
    for k, call in enumerate(calls):
        if call[:len(request)] == request and (after is None and k == 0 or k > 0 and calls[k - 1][0] == after):
            return True
    return False


def then(step):
    """The requests in order and the run's end, as each Then says (see the module)."""
    if not mine(step) or "stand" not in world(step):
        return False
    w, text = world(step), step.text
    calls, refused, ended = w["stand"].calls, w["refused"], w["ended"]
    if "refuses the request to run" in text:
        assert refused is not None and calls[-1][0] == w["stand"].failing, (refused, calls)
    elif "names the transaction" in text:
        assert refused is not None and "transaction:%s" % T in refused.names and T in str(refused), refused
    elif "names the batch" in text:
        assert refused is not None and "batch:batch-1" in refused.names and "batch-1" in str(refused), refused
    elif "answers the transaction" in text:
        assert _follows(calls, ("answer", T, "accepted"), None), calls
    elif "designs the transaction" in text:
        assert _follows(calls, ("design", T), "answer"), calls
    elif "shapes the transaction" in text:
        assert _follows(calls, ("shape", T, DECISION), "design"), calls
    elif "opens the batch b1" in text:
        assert _follows(calls, ("open", "batch-1"), "shape"), calls
    elif "opens the batch b2" in text:
        assert _follows(calls, ("open", "batch-2"), "run"), calls
    elif "runs the batch" in text:
        assert _follows(calls, ("run", "batch-1"), "open"), calls
    elif "delivers the transaction" in text:
        assert _follows(calls, ("deliver", T, RESOLUTION), "run") and calls[-1][0] == "deliver", calls
    elif "runs the transaction" in text:     # received, then run through its first step
        assert _follows(calls, ("answer", T, "accepted"), None), calls
    elif " completes " in text or "exits successfully" in text:      # the request to run, re-keyed, or this one
        assert refused is None and ended == {"id": T, "status": "delivered", "resolution": RESOLUTION}, (
            refused, ended, calls)
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
for _template in ("WhenRequests", "WhenHappens", "WhenDoes"):
    W.local(_template)(requests)
for _template in ("ThenDoes", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
for _operation in ("context.run", "context.receive", "designers.design", "shapers.shape", "batches.open",
                   "batches.run"):     # transactions.answer and .deliver: transactions_handlers_answer claims them
    sys.modules["vocab"].handler("WhenRequests", _operation)(requests)     # claims `features vocab --check` sees
for _verb in ("answer", "design", "shape"):
    sys.modules["vocab"].handler("ThenDoes", _verb)(then)
