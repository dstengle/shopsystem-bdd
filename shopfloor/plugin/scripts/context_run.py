"""The run of a bounded context for a transaction it receives (context-runs r1-r51, i1688, i1692, i1693, i1705, i1716,
i1720; decisions 0219, 0220), context.run's graph, each step a node run in order, one run a transaction: the
transaction answered `accepted` through the transactions port (r1); designed, involved or delegated, by the
designers, who keep the design as a design-decision (r47). A design-decision that names an external dependency the
bounded context does not hold is put to the person by the questions port, in a delegated run too, the run waiting for
their answer, a design-decision (r49); any other is told to them without waiting (r48). The use cases it needs of its
upstream contexts are found from the person's design-decision (r50), else from the designers' (r51), each a
transaction it needs. Needing none, the items that serve it are shaped by the shapers from the design-decision (r18); else every
one is opened to its upstream context (r19, scatter) and its state read (r20), again while it is `open` (r21), each
read `accepted` or `delivered` having its upstream port stubbed by a test double (r33), and once every one is, the
items are shaped (r34), so the context builds against its upstreams' accepted contracts before they deliver; one
`countered` has the transaction designed again (r23), its upstream use cases found and opened again, without the
person. Then a batch opened (r6) and run (r8), and again while an item that serves the transaction is not
`delivered` (r10). Once every one is, a transaction that needs none is delivered with its resolution, the
requirement ids and the version that hold its use case (r28); one that needs some has every one read (r29), each
`accepted` again (r30), until every one is `delivered` (gather), then is integrated against them (r31, at once
where every one was delivered already, r35) and delivered (r32). An integration refused naming an item has a defect
reported in the item (r36), the item remedied by the shapers with a new item serving the transaction (r37) and a batch
opened again (r38); a remedy failed ends the run naming the item (r39). The delivery ends the run done with the
transaction delivered (r13). A step refused or failed ends the run refused, naming the transaction (r3, r5, r7, r9,
r14, r17), a batch run refused naming the batch (r12), an upstream transaction `withdrawn` naming it too (its asker
alone withdraws one, so no line holds it). `receive` is context.receive, the transaction the mailbox watcher
receives, its mode set to the one it is received with, `delegated` without one (r42, r43), run while a context run
holds it (context_runs), refused naming it while one that holds it is `running` (r41).

The ports are the caller's to give (`Ports`): the transactions port, the designers and the shapers (agent ports), the
questions (the person asked or told, and an external dependency held read through the context's own port), the
batches and the backlog (the items that serve a transaction and its resolution), the context's own (its upstream use
cases found) and the pause between two rounds of reads of the upstream transactions; by default context_ports'
adapters and a sleep of `POLL` seconds. Each port's request that is refused or fails raises `Refused`; where each node
run is said is the caller's too, print by default."""
import time
from dataclasses import dataclass
from typing import Any

import context_runs
import transactions_port
from plumbing.shop_refused import Refused

ACCEPTED, DELIVERED, COUNTERED, WITHDRAWN = "accepted", "delivered", "countered", "withdrawn"
POLL = 60


@dataclass
class Ports:
    """What the run asks each step of: `transactions` (answer, deliver, open_transaction, read_state), `designers`
    (design), `questions` (ask, tell), `shapers` (shape, remedy), `batches` (open, run), `backlog` (serving,
    resolution), `context` (find, unheld, stub, integrate), `measurement` (report) and `pause` (called between two
    rounds of reads)."""
    transactions: Any = transactions_port
    designers: Any = None
    questions: Any = None
    shapers: Any = None
    batches: Any = None
    backlog: Any = None
    context: Any = None
    measurement: Any = None
    pause: Any = None


def defaults(ports=None):
    """`ports` with each port it leaves out given its default adapter."""
    ports = ports or Ports()
    if ports.pause is None:
        ports.pause = lambda: time.sleep(POLL)
    for name in ("designers", "questions", "shapers", "batches", "backlog", "context", "measurement"):
        if getattr(ports, name) is None:
            import context_ports
            setattr(ports, name, getattr(context_ports, name.upper()))
    return ports


def _ends(why, named, step):
    """The run's end, refused: the step `step` refused or failed, naming `named` (`transaction:<id>`, `batch:<id>`)."""
    return Refused("{names}: its run ends, %s: %s" % (step, why), reason="%s refused" % step,
                   names=[named, *[n for n in getattr(why, "names", ()) if n != named]])


def _asked(step, named, request, *args):
    """What `request(*args)` gives, a refusal or a failure of it ending the run named as `_ends` says."""
    try:
        return request(*args)
    except Refused as why:
        raise _ends(why, named, step) from why


def _opened(root, transaction, needed, ports, said):
    """[the id of each transaction `needed` asks] opened, each to the upstream context that holds its use case (r19)."""
    ident, out = transaction["id"], []
    for need in needed:
        upstream = _asked("its upstream transaction's opening", "transaction:%s" % ident,
                          ports.transactions.open_transaction, root, transaction.get("context"),
                          transaction.get("slice"), need["use_case"], need["context"])
        said("the transaction %s is opened to %s for %s, needed by %s" % (upstream["id"], need["context"],
                                                                         need["use_case"], ident))
        out.append(upstream["id"])
    return out


def _read(root, upstream, named, ports):
    """The state of the transaction `upstream`; the run refused naming it too where it is `withdrawn`."""
    state = _asked("its upstream transaction's state", named, ports.transactions.read_state, root, upstream)
    if state["status"] == WITHDRAWN:
        raise _ends(Refused("{names} is withdrawn", reason="withdrawn", names=["transaction:%s" % upstream]),
                    named, "its upstream transaction")
    return state


def _stubbed(root, transaction, needed, ports, said):
    """{id: status} of each transaction `needed` asks, opened, once each is read `accepted` or `delivered` and its
    upstream port stubbed by a test double (r20, r21, r33); None at the first read `countered` (r23)."""
    named = "transaction:%s" % transaction["id"]
    waiting, states = _opened(root, transaction, needed, ports, said), {}
    while True:
        for upstream in list(waiting):
            state = _read(root, upstream, named, ports)
            if state["status"] == COUNTERED:
                said("the transaction %s is countered: %s" % (upstream, state.get("reason")))
                return None
            if state["status"] in (ACCEPTED, DELIVERED):
                double = _asked("its upstream port's stub", named, ports.context.stub, root, upstream)
                said("the transaction %s is %s: its upstream port is stubbed by %s" % (upstream, state["status"],
                                                                                         double))
                states[upstream] = state["status"]
                waiting.remove(upstream)
        if not waiting:
            return states
        ports.pause()


def _settled(root, transaction, decision, ports, said):
    """The design-decision the upstream use cases are found from: where `decision` names an external dependency the
    bounded context does not hold, the one the person answers when asked (r49, r50); else `decision`, the person told
    of it without waiting (r48, r51). The person is asked and not told there: r49 is an If line on r48's trigger, whose
    response replaces r48's where its state holds (the language reference's R9), so one find follows, from the answer."""
    ident, named = transaction["id"], "transaction:%s" % transaction["id"]
    unheld = _asked("its external dependencies", named, ports.context.unheld, root, transaction, decision)
    if unheld:
        said("the design-decision %s names %s, which the bounded context does not hold: the person is asked about the "
             "transaction %s" % (decision, ", ".join(unheld), ident))
        answered = _asked("its question", named, ports.questions.ask, root, transaction, decision, unheld)
        said("the person answers about the transaction %s: the design-decision %s" % (ident, answered))
        return answered
    _asked("its telling", named, ports.questions.tell, root, transaction, decision)
    said("the person is told of the design-decision %s of the transaction %s" % (decision, ident))
    return decision


def _designed(root, transaction, ports, said):
    """(the design-decision of the transaction, {id: status} of each transaction it needs) once every one has its port
    stubbed: designed (r47), settled with the person (r48-r51), its upstream use cases found and stubbed, designed
    again at a counter (r23)."""
    ident, named = transaction["id"], "transaction:%s" % transaction["id"]
    while True:
        decision = _asked("its design", named, ports.designers.design, root, transaction)
        said("the transaction %s is designed: the design-decision %s" % (ident, decision))
        decision = _settled(root, transaction, decision, ports, said)
        needed = _asked("its upstream use cases", named, ports.context.find, root, transaction, decision)
        said("the transaction %s needs %s" % (ident, ", ".join(
            "%s of %s" % (n["use_case"], n["context"]) for n in needed) or "no upstream use case"))
        states = _stubbed(root, transaction, needed, ports, said) if needed else {}
        if states is not None:
            return decision, states


def _gathered(root, ident, states, ports, said):
    """`states` once every transaction it holds is read `delivered`: none read where every one was already (r35), else
    every one read (r29) and each not `delivered` read again (r30) until every one is (r31)."""
    named, waiting = "transaction:%s" % ident, list(states)
    while waiting and any(states[u] != DELIVERED for u in states):
        for upstream in list(waiting):
            states[upstream] = _read(root, upstream, named, ports)["status"]
            if states[upstream] == DELIVERED:
                said("the transaction %s is delivered" % upstream)
                waiting.remove(upstream)
        if any(states[u] != DELIVERED for u in states):
            ports.pause()
    return states


def _built(root, ident, ports, said):
    """Batches opened (r6, r38) and run (r8) until every item that serves the transaction is delivered (r10)."""
    named = "transaction:%s" % ident
    while True:
        batch = _asked("its batch's opening", named, ports.batches.open, root)
        said("the batch %s is open for the transaction %s" % (batch, ident))
        _asked("its batch's run", "batch:%s" % batch, ports.batches.run, root, batch)
        waiting = [i["name"] for i in ports.backlog.serving(root, ident) if i["status"] != DELIVERED]
        if not waiting:
            return
        said("the batch %s is run: %s not delivered yet" % (batch, ", ".join(waiting)))


def _defective(root, transaction, ports, said):
    """None once the transaction is integrated against its delivered upstreams (r31, r35); else the item its
    integration names, its defect reported (r36) and the item remedied (r37), its remedy failed ending the run naming
    the item (r39)."""
    named = "transaction:%s" % transaction["id"]
    try:
        ports.context.integrate(root, transaction)
    except Refused as why:
        item = next((n.split(":", 1)[1] for n in getattr(why, "names", ()) if n.startswith("item:")), None)
        if item is None:
            raise _ends(why, named, "its integration") from why
        said("the transaction %s fails its integration: the item %s" % (transaction["id"], item))
        _asked("its defect's report", named, ports.measurement.report, root, item, str(why))
        _asked("its item's remedy", "item:%s" % item, ports.shapers.remedy, root, item)
        said("the item %s is remedied" % item)
        return item
    said("the transaction %s is integrated" % transaction["id"])
    return None


def run(root, ident, ports=None, said=print):
    """The transaction `ident` run to its end: the transaction delivered, else refused (see the module)."""
    ports = defaults(ports)
    named = "transaction:%s" % ident
    transaction = _asked("its answer", named, ports.transactions.answer, root, ident, ACCEPTED)
    said("the transaction %s is accepted" % ident)
    decision, states = _designed(root, transaction, ports, said)
    shaped = _asked("its shaping", named, ports.shapers.shape, root, transaction, decision)
    said("the transaction %s is shaped: %s" % (ident, ", ".join(shaped or ()) or "no item"))
    _built(root, ident, ports, said)
    while states:       # integrated once its upstreams are delivered, built again after each remedy
        _gathered(root, ident, states, ports, said)
        if _defective(root, transaction, ports, said) is None:
            break
        _built(root, ident, ports, said)
    resolution = ports.backlog.resolution(root, ident)
    delivered = _asked("its delivery", named, ports.transactions.deliver, root, ident, resolution)
    said("the transaction %s is delivered: %s" % (ident, resolution))
    return delivered


def receive(root, ident, ports=None, said=print, mode=None):
    """The transaction `ident` the mailbox watcher receives, its mode set to `mode`, `delegated` without one (r42,
    r43), and run, held by a context run while it runs; refused, naming it, while a context run that holds it is
    `running` (r41); the transaction delivered."""
    with context_runs.held(root, ident):
        said("the transaction %s is %s" % (ident, context_runs.set_mode(root, ident, mode or context_runs.DELEGATED)))
        return run(root, ident, ports, said)
