"""The Givens and Whens of features/context-runs.feature (context-runs r1-r41, i1688, i1692, i1693, i1705; decision
0219), context.run's graph, each taking only a step of a scenario of the capability (`mine`); its Thens are
context_runs_handlers_then's. Its operations are unexposed, so every When runs the transaction `T` (the scenario's
t1) through context_run in the test's process over stand-in ports (`Stand`), which keep each request they take in order and answer each as the When says: the service and the request it names (`the
designers service fails the request to design ...`) refused or failed, every other one completed. Every other
transaction a Given says needs, or does not need, a transaction is run too, each over a stand-in of its own. The
designers return the design-decision `DECISION` (`DECISION-<t>` of another transaction), which names the external
dependency `e1` its bounded context does not hold where Givens say both, or say the context service asks the person
about the transaction: the questions service is then asked and returns `ANSWERED` (`ANSWERED-<t>`), else told; the
context finds as its
upstream use cases one of each transaction a Given says it needs, which the transactions port opens as that
transaction, read first twice with the status a Given gives it (`accepted` for one with a test double or not of a
status a Given names, `delivered` without one) and `delivered` after; each port stubbed is `double-<t>`. The shapers
return the item `i1`, which serves the transaction; each batch opened is `batch-<n>`, and its run delivers that item,
but the first run of one a Given says is not `delivered`, so that a run with it reaches a second batch. A transaction
a Given integrates, or whose item a Given reports a defect in or remedies, needs the upstream transaction `u1`, so its
run integrates it; one whose item has a defect, or whose integration a When refuses, is refused its first integration
naming the item `i1`. `the mailbox watcher receives the transaction t1` receives it in place of a run (r40), with the
mode the When gives it, else none (r42, r43; its mode steps context_runs_handlers_mode's); a context
run a Given says holds a transaction is kept by context_runs with the status a Given gives it before the When (r41)."""
import importlib
import re
import sys
from collections import Counter

from plumbing import plugin_home
from plumbing.shop_refused import Refused

W = sys.modules["shop_work_queue_world"]
T, DECISION, ANSWERED, ITEM = "s1-1", "0301", "0302", "i1"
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
    return step.context.setdefault("context run", {"late": False, "needs": {}, "statuses": {}, "bound": {},
                                                   "doubled": set(), "defective": False, "held": {},
                                                   "named": False, "unheld": False})


def ident(name):
    """The id a scenario's transaction runs as: `T` for t1, else its name."""
    return T if name == "t1" else name


def decision_of(ident_):
    return DECISION if ident_ == T else "%s-%s" % (DECISION, ident_)


def answered_of(ident_):
    """The design-decision the questions service returns, the person's answer about the transaction `ident_`."""
    return ANSWERED if ident_ == T else "%s-%s" % (ANSWERED, ident_)


def asks(w):
    """Whether the design-decision of each run names an external dependency its bounded context does not hold (r49)."""
    return w["named"] and w["unheld"]


class Stand:
    """Every stand-in port in one: each request kept in order as (request, *what it names), the one `failing` names
    refused; `needs` the transactions its run's transaction needs, `statuses` the first status each is read with,
    `unheld` the external dependencies a design-decision names that the bounded context does not hold."""

    def __init__(self, failing, late, needs=(), statuses=None, defective=False, unheld=()):
        self.failing, self.late, self.calls, self.runs, self.transactions = failing, late, [], 0, self
        self.designers = self.shapers = self.batches = self.backlog = self.context = self.measurement = self
        self.questions, self.not_held = self, list(unheld)
        self.needs, self.statuses, self.reads = list(needs), statuses or {}, Counter()
        self.defective = defective or failing == "integrate"

    def _take(self, request, *named):
        self.calls.append((request, *named))
        if request == self.failing and request != "integrate":
            kind = "batch" if request in ("open", "run") else "item" if request == "remedy" else "transaction"
            raise Refused("{names}: %s refused" % request, reason="%s refused" % request,
                          names=["%s:%s" % (kind, named[0])])

    def pause(self):
        pass

    def answer(self, root, ident_, status):
        self._take("answer", ident_, status)
        return {"id": ident_, "status": status}

    def design(self, root, transaction):
        self._take("design", transaction["id"])
        return decision_of(transaction["id"])

    def unheld(self, root, transaction, decision):
        return list(self.not_held)

    def ask(self, root, transaction, decision, unheld):
        self._take("ask", transaction["id"], decision)
        return answered_of(transaction["id"])

    def tell(self, root, transaction, decision):
        self._take("tell", transaction["id"], decision)

    def find(self, root, transaction, decision):
        self._take("find", transaction["id"], decision)
        return [{"use_case": "uc-%s" % n, "context": "ctx-%s" % n} for n in self.needs]

    def open_transaction(self, root, _asker, _slice_id, use_case, context):
        self._take("open_transaction", use_case[3:], context)
        return {"id": use_case[3:], "status": "open"}

    def read_state(self, root, ident_):
        self.reads[ident_] += 1
        status = self.statuses.get(ident_, "delivered") if self.reads[ident_] <= 2 else "delivered"
        self._take("read", ident_, status)
        return {"id": ident_, "status": status, "reason": "not so", "resolution": "up#r1 at 1.0.0"}

    def stub(self, root, ident_):
        self._take("stub", ident_)
        return "double-%s" % ident_

    def integrate(self, root, transaction):
        """The transaction integrated; refused naming the item `ITEM` the first time where the item is defective."""
        self._take("integrate", transaction["id"])
        if self.defective and sum(c[0] == "integrate" for c in self.calls) == 1:
            raise Refused("{names}: integrate refused", reason="integrate refused", names=["item:%s" % ITEM])
        return transaction

    def report(self, root, item, _says):
        self._take("report", item)
        return "defect-1"

    def remedy(self, root, item):
        self._take("remedy", item)
        return item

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
    run = re.search(r"\bcontext run (c\d+)", text)
    if run and " holds the transaction " in text:      # kept, its status the one a Given gives it, when the When runs
        w["held"].setdefault(run.group(1), {})["transaction"] = names[0]
    elif run and "the status of the context run" in text:
        w["held"].setdefault(run.group(1), {})["status"] = re.search(r"`(\w+)`", text).group(1)
    elif " does not hold the external dependency " in text:     # with one its design-decision names, put to the person
        w["unheld"] = True
    elif " names the external dependency " in text:
        w["named"] = True
    elif " asks the person about the transaction " in text:      # its design-decision names one, not held (r49)
        w["named"] = w["unheld"] = True
    elif "the status of the item" in text and " not " in text:
        w["late"] = True
    elif "the status of the transaction" in text:
        status = re.search(r"`(\w+)`", text).group(1)
        w["statuses"][names[0]] = ("delivered" if status == "accepted" else "accepted") if " not " in text else status
    elif " has the test double " in text:      # stubbed once read accepted, unless a Given says otherwise
        w["statuses"].setdefault(names[0], "accepted")
        w["doubled"].add(names[0])
    elif " integrates the transaction " in text or " reports the defect " in text or " remedies the item " in text:
        w["needs"].setdefault("t1", []).append("u1")    # integrated: t1 needs an upstream transaction
        w["defective"] = w["defective"] or " integrates " not in text
    elif " needs no transaction" in text:
        w["needs"].setdefault(names[0], [])
    elif " not need " in text or " needs the transaction" in text:
        w["needs"].setdefault(names[0], []).extend(names[1:] if " needs " in text else [])
    return None


FAILING = {"to answer": "answer", "to design": "design", "to shape": "shape", "to open": "open", "to run the batch":
           "run", "to deliver": "deliver", "to find": "find", "to integrate": "integrate", "to remedy": "remedy"}


def _run(step, name, failing, w, text):
    """The transaction `name` run, or received, over a stand-in of its own; its stand, its end and its refusal."""
    stand = Stand(failing, w["late"], w["needs"].get(name, ()), w["statuses"], w["defective"],
                  ["e1"] if asks(w) else ())
    context_run = scripts("context_run")
    ports = context_run.Ports(transactions=stand, designers=stand, shapers=stand, batches=stand, backlog=stand,
                              context=stand, measurement=stand, pause=stand.pause, questions=stand)
    mode = re.search(r" with the mode `(\w+)`", text)     # received with a mode (r43), else without one (r42)
    try:
        if " receives " in text:
            return stand, context_run.receive(step.repo, ident(name), ports, said=w["said"].append,
                                              mode=mode and mode.group(1)), None
        return stand, context_run.run(step.repo, ident(name), ports, said=w["said"].append), None
    except Refused as why:
        return stand, None, why


def requests(step):
    """Each transaction run, or received, its stand-in ports answering as the When says."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    failing = next((v for k, v in FAILING.items() if k in text), None) if any(
        " %s " % x in text for x in NOT_DONE) else None
    w["said"], w["runs"], w["when"] = [], {}, text
    for run in w["held"].values():      # each context run a Given names, kept with its transaction and its status
        scripts("context_runs").keep(step.repo, ident(run["transaction"]), run.get("status", "running"))
    for name in ["t1", *sorted(n for n in w["needs"] if n != "t1")]:
        w["runs"][name] = _run(step, name, failing, w, text)
    w["stand"], w["ended"], w["refused"] = w["runs"]["t1"]
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
for _template in ("WhenRequests", "WhenHappens", "WhenDoes"):
    W.local(_template)(requests)
for _operation in ("context.run", "context.receive", "designers.design", "shapers.shape", "batches.open",
                   "batches.run", "context.find upstream use cases", "context.stub upstream port", "context.integrate",
                   "measurement.report", "shapers.remedy", "questions.ask about transaction",
                   "questions.tell about transaction"):  # transactions.*: transactions_handlers claim them
    sys.modules["vocab"].handler("WhenRequests", _operation)(requests)     # claims `features vocab --check` sees
