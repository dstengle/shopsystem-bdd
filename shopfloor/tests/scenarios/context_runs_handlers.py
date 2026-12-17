"""Handlers of features/context-runs.feature (context-runs r1-r24, i1688, i1692; decision 0219), context.run's graph,
each taking only a step of a scenario of the capability (`mine`). Its operations are unexposed, so every When runs the
transaction `T` (the scenario's t1) through context_run in the test's process over stand-in ports (`Stand`), which keep
each request they take in order and answer each as the When says: the service and the request it names (`the
designers service fails the request to design ...`) refused or failed, every other one completed. Every other
transaction a Given says needs, or does not need, a transaction is run too, each over a stand-in of its own. The
designers return the design-decision `DECISION` (`DECISION-<t>` of another transaction); the context finds as its
upstream use cases one of each transaction a Given says it needs, which the transactions port opens as that
transaction, read first with the status a Given gives it (`delivered` without one) and `delivered` after. The shapers
return the item `i1`, which serves the transaction; each batch opened is `batch-<n>`, and its run delivers that item,
but the first run of one a Given says is not `delivered`, so that a run with it reaches a second batch. `the person
receives the transaction t1` receives it in place of a run. The Thens read the requests in order (each step's request
following the one before it) and the run's end, its transaction delivered or its refusal and what it names."""
import importlib
import re
import sys
from collections import Counter

from plumbing import plugin_home
from plumbing.shop_refused import Refused

W = sys.modules["shop_work_queue_world"]
T, DECISION, ITEM = "s1-1", "0301", "i1"
RESOLUTION = "notes#r1-r3 at 1.4.0"
NOT_DONE = ("refuses", "fails")
NAME = re.compile(r"\b([tdb]\d+)\b")


def scripts(name):
    """The plugin's module `name`, imported when a step runs, so an audit by an earlier plugin loads this file."""
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    return importlib.import_module(name)


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "context-runs"


def world(step):
    return step.context.setdefault("context run", {"late": False, "needs": {}, "statuses": {}, "bound": {}})


def ident(name):
    """The id a scenario's transaction runs as: `T` for t1, else its name."""
    return T if name == "t1" else name


def decision_of(ident_):
    return DECISION if ident_ == T else "%s-%s" % (DECISION, ident_)


class Stand:
    """Every stand-in port in one: each request kept in order as (request, *what it names), the one `failing` names
    refused; `needs` the transactions its run's transaction needs, `statuses` the first status each is read with."""

    def __init__(self, failing, late, needs=(), statuses=None):
        self.failing, self.late, self.calls, self.runs, self.transactions = failing, late, [], 0, self
        self.designers = self.shapers = self.batches = self.backlog = self.context = self
        self.needs, self.statuses, self.reads = list(needs), statuses or {}, Counter()

    def _take(self, request, *named):
        self.calls.append((request, *named))
        if request == self.failing:
            raise Refused("{names}: %s refused" % request, reason="%s refused" % request,
                          names=["%s:%s" % ("batch" if request in ("open", "run") else "transaction", named[0])])

    def pause(self):
        pass

    def answer(self, root, ident_, status):
        self._take("answer", ident_, status)
        return {"id": ident_, "status": status}

    def design(self, root, transaction):
        self._take("design", transaction["id"])
        return decision_of(transaction["id"])

    def find(self, root, transaction, decision):
        self._take("find", transaction["id"], decision)
        return [{"use_case": "uc-%s" % n, "context": "ctx-%s" % n} for n in self.needs]

    def open_transaction(self, root, _asker, _slice_id, use_case, context):
        self._take("open_transaction", use_case[3:], context)
        return {"id": use_case[3:], "status": "open"}

    def read_state(self, root, ident_):
        self.reads[ident_] += 1
        status = self.statuses.get(ident_, "delivered") if self.reads[ident_] == 1 else "delivered"
        self._take("read", ident_, status)
        return {"id": ident_, "status": status, "reason": "not so", "resolution": "up#r1 at 1.0.0"}

    def shape(self, root, transaction, decision):
        self._take("shape", transaction["id"], decision)
        return [ITEM]

    def open(self, root):
        self._take("open", "batch-%d" % (1 + sum(c[0] == "open" for c in self.calls)))
        return self.calls[-1][1]

    def run(self, root, batch):
        self._take("run", batch)
        self.runs += 1

    def serving(self, root, ident_):
        return [{"name": ITEM, "status": "delivered" if self.runs > (1 if self.late else 0) else "ready"}]

    def resolution(self, root, ident_):
        return RESOLUTION

    def deliver(self, root, ident_, resolution):
        self._take("deliver", ident_, resolution)
        return {"id": ident_, "status": "delivered", "resolution": resolution}


def given(step):
    """`the status of the item i1 is not `delivered``: its first batch run leaves it so; a transaction's status, what
    one needs or does not need: kept for the run; the rest the world itself."""
    if not mine(step):
        return False
    w, text, names = world(step), step.text, NAME.findall(step.text)
    if "the status of the item" in text and " not " in text:
        w["late"] = True
    elif "the status of the transaction" in text:
        w["statuses"][names[0]] = re.search(r"`(\w+)`", text).group(1)
    elif " needs no transaction" in text:
        w["needs"].setdefault(names[0], [])
    elif " not need " in text or " needs the transaction" in text:
        w["needs"].setdefault(names[0], []).extend(names[1:] if " needs " in text else [])
    return None


FAILING = {"to answer": "answer", "to design": "design", "to shape": "shape", "to open": "open", "to run the batch":
           "run", "to deliver": "deliver", "to find": "find"}


def _run(step, name, failing, w, text):
    """The transaction `name` run, or received, over a stand-in of its own; its stand, its end and its refusal."""
    stand = Stand(failing, w["late"], w["needs"].get(name, ()), w["statuses"])
    context_run = scripts("context_run")
    ports = context_run.Ports(transactions=stand, designers=stand, shapers=stand, batches=stand, backlog=stand,
                              context=stand, pause=stand.pause)
    try:
        ask = context_run.receive if " receives " in text else context_run.run
        return stand, ask(step.repo, ident(name), ports, said=w["said"].append), None
    except Refused as why:
        return stand, None, why


def requests(step):
    """Each transaction run, or received, its stand-in ports answering as the When says."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    failing = next((v for k, v in FAILING.items() if k in text), None) if any(
        " %s " % x in text for x in NOT_DONE) else None
    w["said"], w["runs"] = [], {}
    for name in ["t1", *sorted(n for n in w["needs"] if n != "t1")]:
        w["runs"][name] = _run(step, name, failing, w, text)
    w["stand"], w["ended"], w["refused"] = w["runs"]["t1"]
    return None


def _follows(calls, request, after):
    """Whether a request `request` (a tuple's head) comes right after one `after` names (None: first; a callable:
    the request before it is one it holds)."""
    for k, call in enumerate(calls):
        if call[:len(request)] != request:
            continue
        if after is None and k == 0 or k > 0 and (after(calls[k - 1]) if callable(after) else calls[k - 1][0] == after):
            return True
    return False


def _countered(call):
    return call[0] == "read" and call[2] == "countered"


def _gathered(call):
    return call[0] == "find" or call[0] == "read" and call[2] == "delivered"


def _upstream(step, w, text, names):
    """The Thens of a run's upstream transactions and of each transaction that needs one (r16-r24); None where
    `text` is none of them."""
    calls = {n: r[0].calls for n, r in w["runs"].items()}
    every = [c for cs in calls.values() for c in cs]
    if " finds the upstream use cases " in text:
        i = ident(names[0])
        assert _follows(calls[names[0]], ("find", i, decision_of(i)), "design"), calls
    elif " does not open the transaction " in text:
        assert not any(c[:2] == ("open_transaction", names[0]) for c in every), calls
    elif " opens the transaction " in text:
        assert _follows(every, ("open_transaction", names[0], "ctx-%s" % names[0]),
                        lambda c: c[0] in ("find", "open_transaction")), calls
    elif " reads the state of the transaction " in text:
        was = w["statuses"].get(names[0])
        after = (lambda c: c[:3] == ("read", names[0], was)) if was in ("open", "accepted") else (
            lambda c: c[:2] == ("open_transaction", names[0]))
        assert _follows(every, ("read", names[0]), after), calls
    elif " does not design the transaction " in text:
        assert not _follows(calls[names[0]], ("design", ident(names[0])), _countered), calls
    elif " designs the transaction " in text and "countered" in w["statuses"].values():
        assert _follows(calls[names[0]], ("design", ident(names[0])), _countered), calls
    elif " has the design-decision " in text:
        i = ident(names[0])
        assert ("design", i) in calls[names[0]], calls
        w["bound"][names[1]] = decision_of(i)
    elif " shapes the transaction " in text:
        i = ident(names[0])
        assert _follows(calls[names[0]], ("shape", i, w["bound"].get(names[1], decision_of(i))), _gathered), calls
    else:
        return False
    return None


def then(step):
    """The requests in order and the run's end, as each Then says (see the module)."""
    if not mine(step) or "stand" not in world(step):
        return False
    w, text = world(step), step.text
    if _upstream(step, w, text, NAME.findall(text)) is None:
        return None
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
for _template in ("ThenDoes", "ThenDoesNot", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
for _operation in ("context.run", "context.receive", "designers.design", "shapers.shape", "batches.open",
                   "batches.run", "context.find upstream use cases"):  # transactions.*: transactions_handlers claim them
    sys.modules["vocab"].handler("WhenRequests", _operation)(requests)     # claims `features vocab --check` sees
for _verb in ("answer", "design", "shape", "find"):
    sys.modules["vocab"].handler("ThenDoes", _verb)(then)
for _verb in ("open", "design"):
    sys.modules["vocab"].handler("ThenDoesNot", _verb)(then)
