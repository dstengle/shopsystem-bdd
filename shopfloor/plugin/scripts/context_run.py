"""The run of a bounded context for a transaction it receives (context-runs r1-r24, i1688, i1692; decision 0219),
context.run's graph, each step a node run in order, one run a transaction: the transaction answered `accepted` through
the transactions port (r1), designed by the designers, who keep the design as a design-decision (r2), the use cases it
needs of its upstream contexts found from that design-decision (r16), each a transaction it needs. Needing none, the
items that serve it are shaped by the shapers from the design-decision (r18); else every one is opened to its upstream
context (r19, scatter) and its state read (r20), again while it is `open` or `accepted` (r21, r22), until every one is
`delivered` and the items are shaped (r24, gather); one `countered` has the transaction designed again (r23), its
upstream use cases found and opened again, without the person. Then a batch opened (r6) and run (r8), and again while
an item that serves the transaction is not `delivered` (r10); once every one is, the transaction delivered with its
resolution, the requirement ids and the version that hold its use case (r11), which ends the run done with the
transaction delivered (r13). A step refused or failed ends the run refused, naming the transaction (r3, r5, r7, r9,
r14, r17), a batch run refused naming the batch (r12), an upstream transaction `withdrawn` naming it too (its asker
alone withdraws one, so no line holds it). `receive` is context.receive, the transaction a bounded context receives
run (r15).

The ports are the caller's to give (`Ports`): the transactions port, the designers and the shapers (agent ports), the
batches and the backlog (the items that serve a transaction and its resolution), the context's own (its upstream use
cases found) and the pause between two rounds of reads of the upstream transactions; by default context_ports'
adapters and a sleep of `POLL` seconds. Each port's request that is refused or fails raises `Refused`; where each node
run is said is the caller's too, print by default."""
import time
from dataclasses import dataclass
from typing import Any

import transactions_port
from plumbing.shop_refused import Refused

ACCEPTED, DELIVERED, COUNTERED, WITHDRAWN = "accepted", "delivered", "countered", "withdrawn"
POLL = 60


@dataclass
class Ports:
    """What the run asks each step of: `transactions` (answer, deliver, open_transaction, read_state), `designers`
    (design), `shapers` (shape), `batches` (open, run), `backlog` (serving, resolution), `context` (find) and `pause`
    (called between two rounds of reads)."""
    transactions: Any = transactions_port
    designers: Any = None
    shapers: Any = None
    batches: Any = None
    backlog: Any = None
    context: Any = None
    pause: Any = None


def defaults(ports=None):
    """`ports` with each port it leaves out given its default adapter."""
    ports = ports or Ports()
    if ports.pause is None:
        ports.pause = lambda: time.sleep(POLL)
    for name in ("designers", "shapers", "batches", "backlog", "context"):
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


def _gathered(root, transaction, needed, ports, said):
    """True once every transaction `needed` asks, opened, is read `delivered` (r20-r22, r24); False at the first
    read `countered` (r23); refused at one `withdrawn`."""
    named = "transaction:%s" % transaction["id"]
    waiting = _opened(root, transaction, needed, ports, said)
    while True:
        for upstream in list(waiting):
            state = _asked("its upstream transaction's state", named, ports.transactions.read_state, root, upstream)
            if state["status"] == COUNTERED:
                said("the transaction %s is countered: %s" % (upstream, state.get("reason")))
                return False
            if state["status"] == WITHDRAWN:
                raise _ends(Refused("{names} is withdrawn", reason="withdrawn", names=["transaction:%s" % upstream]),
                            named, "its upstream transaction")
            if state["status"] == DELIVERED:
                said("the transaction %s is delivered: %s" % (upstream, state.get("resolution")))
                waiting.remove(upstream)
        if not waiting:
            return True
        ports.pause()


def _designed(root, transaction, ports, said):
    """The design-decision of the transaction once it needs no transaction not `delivered`: designed, its upstream
    use cases found (r16) and gathered, designed again at a counter (r23)."""
    ident, named = transaction["id"], "transaction:%s" % transaction["id"]
    while True:
        decision = _asked("its design", named, ports.designers.design, root, transaction)
        said("the transaction %s is designed: the design-decision %s" % (ident, decision))
        needed = _asked("its upstream use cases", named, ports.context.find, root, transaction, decision)
        said("the transaction %s needs %s" % (ident, ", ".join(
            "%s of %s" % (n["use_case"], n["context"]) for n in needed) or "no upstream use case"))
        if not needed or _gathered(root, transaction, needed, ports, said):
            return decision


def run(root, ident, ports=None, said=print):
    """The transaction `ident` run to its end: the transaction delivered, else refused (see the module)."""
    ports = defaults(ports)
    named = "transaction:%s" % ident
    transaction = _asked("its answer", named, ports.transactions.answer, root, ident, ACCEPTED)
    said("the transaction %s is accepted" % ident)
    decision = _designed(root, transaction, ports, said)
    shaped = _asked("its shaping", named, ports.shapers.shape, root, transaction, decision)
    said("the transaction %s is shaped: %s" % (ident, ", ".join(shaped or ()) or "no item"))
    while True:
        batch = _asked("its batch's opening", named, ports.batches.open, root)
        said("the batch %s is open for the transaction %s" % (batch, ident))
        _asked("its batch's run", "batch:%s" % batch, ports.batches.run, root, batch)
        waiting = [i["name"] for i in ports.backlog.serving(root, ident) if i["status"] != DELIVERED]
        if not waiting:
            break
        said("the batch %s is run: %s not delivered yet" % (batch, ", ".join(waiting)))
    resolution = ports.backlog.resolution(root, ident)
    delivered = _asked("its delivery", named, ports.transactions.deliver, root, ident, resolution)
    said("the transaction %s is delivered: %s" % (ident, resolution))
    return delivered


def receive(root, ident, ports=None, said=print):
    """The transaction `ident` a bounded context receives, run (r15); the transaction delivered."""
    return run(root, ident, ports, said)
