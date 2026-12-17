"""The run of a bounded context for a transaction it receives (context-runs r1-r15, i1688; decision 0219), context.run's
graph, each step a node run in order, one run a transaction: the transaction answered `accepted` through the
transactions port (r1), designed by the designers, who keep the design as a design-decision (r2), the items that
serve it shaped by the shapers from that design-decision (r4), then a batch opened (r6) and run (r8), and again while
an item that serves the transaction is not `delivered` (r10); once every one is, the transaction delivered with its
resolution, the requirement ids and the version that hold its use case (r11), which ends the run done with the
transaction delivered (r13). A step refused or failed ends the run refused, naming the transaction (r3, r5, r7, r9,
r14), a batch run refused naming the batch (r12). `receive` is context.receive, the transaction a bounded context
receives run (r15).

The ports are the caller's to give (`Ports`): the transactions port, the designers and the shapers (agent ports), the
batches and the backlog (the items that serve a transaction and its resolution); by default context_ports' adapters.
Each port's request that is refused or fails raises `Refused`; where each node run is said is the caller's too, print
by default."""
from dataclasses import dataclass
from typing import Any

import transactions_port
from plumbing.shop_refused import Refused

ACCEPTED, DELIVERED = "accepted", "delivered"


@dataclass
class Ports:
    """What the run asks each step of: `transactions` (answer, deliver), `designers` (design), `shapers` (shape),
    `batches` (open, run) and `backlog` (serving, resolution)."""
    transactions: Any = transactions_port
    designers: Any = None
    shapers: Any = None
    batches: Any = None
    backlog: Any = None


def defaults(ports=None):
    """`ports` with each port it leaves out given its default adapter."""
    ports = ports or Ports()
    for name in ("designers", "shapers", "batches", "backlog"):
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


def run(root, ident, ports=None, said=print):
    """The transaction `ident` run to its end: the transaction delivered, else refused (see the module)."""
    ports = defaults(ports)
    named = "transaction:%s" % ident
    transaction = _asked("its answer", named, ports.transactions.answer, root, ident, ACCEPTED)
    said("the transaction %s is accepted" % ident)
    decision = _asked("its design", named, ports.designers.design, root, transaction)
    said("the transaction %s is designed: the design-decision %s" % (ident, decision))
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
