"""The run of a slice (product r125-r141, r159-r163, i1689, i1697, i1694, i1695; decisions 0219, 0220), product.run's
graph in the product's shop, which marking a slice starts (r151, r152): a slice that is `delegated`, as one with no
mode is, first has the behaviour of its entry use case designed by the designers port (product_design), kept as a
design-decision (r159), a design that fails ending the run refused naming the slice (r161); an `involved` one has it
put to the person in a conversation by the questions port (product_questions), the run waiting for their answer, kept
as a design-decision (r162, r163), a request that fails ending the run refused naming the slice. Then a transaction opened through the transactions port for the slice, asking its entry use
case of the bounded context that holds it, from the product (r125); its state read once it is opened (r126) and read
again, after a wait, while it is `open` or `accepted` (r127, r128), as a node awaiting a reply is kept warm (decision
0162); once it is `delivered` the slice checked end to end through its entry use case (r136) and, once it passes, closed
with it (r137), which ends the run done (r130); a check that names an item of that bounded context has the item's
defect reported and the item remedied, and ends the run refused, the slice left open, naming the slice and the item
(r138-r141); a `countered` or `withdrawn` transaction ends the run refused, the slice left open, naming the slice and
its status (r132, r133). `close` is product.close slice: the slice `closed`, keeping the resolution, committed (r131).

The wait between two reads is the environment's `SHOPSYSTEM_TRANSACTION_POLL`, in seconds, else a minute (`poll`).
The port, the wait, the check (`checks`: check, report, remedy), the designers (`designers`: design_slice), the
questions (`questions`: ask_about_slice) and where each node run is said are the caller's to give, the transactions
port, `time.sleep`, product_check, product_design, product_questions and print by default."""
import os
import threading
import time

import product_check
import product_design
import product_questions
import product_slice
import product_store
import transactions_port
from plumbing.shop_refused import Refused
from product_use_case import change

POLL = "SHOPSYSTEM_TRANSACTION_POLL"
DEFAULT_POLL = 60.0
WAITING = ("open", "accepted")
ENDING = ("countered", "withdrawn")
DELEGATED = "delegated"
KEEPING = threading.Lock()      # the product file written and committed by one close at a time


def poll():
    """The seconds the run waits between two reads of its transaction's state."""
    try:
        return max(float(os.environ.get(POLL, DEFAULT_POLL)), 0.0)
    except ValueError:
        return DEFAULT_POLL


def _ends(ident, item, why, reason):
    return Refused("{names}: the slice ends its run open: %s" % why, reason=reason,
                   names=["slice:%s" % ident] + (["item:%s" % item] if item else []))


def _checked(root, ident, transaction, checks, said):
    """The slice `ident` checked with its delivered `transaction` (r136); a check refused naming an item has its defect
    reported (r138) and the item remedied (r139), and the run then ends refused naming the slice and the item, whether
    the remedy completes or fails (r140, r141); one naming no item ends it naming the slice."""
    try:
        checks.check(root, ident, transaction)
    except Refused as why:
        item = next((n.split(":", 1)[1] for n in getattr(why, "names", ()) if n.startswith("item:")), None)
        if item is None:
            raise _ends(ident, None, why, "check failed") from why
        said("the slice %s fails its check: the item %s" % (ident, item))
        try:
            checks.report(root, ident, item, str(why))
            remedied = checks.remedy(root, ident, item)
        except Refused as failed:
            raise _ends(ident, item, failed, "remedy failed") from failed
        raise _ends(ident, item, "its check fails, the item %s remedied by %s" % (
            item, ", ".join(remedied or ()) or "no item"), "check failed") from why
    said("the slice %s passes its check" % ident)


def _designed(root, ident, entry, designers, said):
    """The slice `ident` designed, while it is `delegated` (r159): the design-decision its designer keeps; a design
    that fails ends the run refused, the slice left open, naming the slice (r161)."""
    try:
        decision = designers.design_slice(root, ident, entry)
    except Refused as why:
        raise Refused("{names}: the slice ends its run open, the design of its entry use case failing: %s" % why,
                      reason="design failed", names=["slice:%s" % ident]) from why
    said("the slice %s is designed: the design-decision %s" % (ident, decision))
    return decision


def _asked(root, ident, entry, questions, said):
    """The person asked about the slice `ident`, while it is `involved` (r162): the design-decision that keeps their
    answer; a request that fails ends the run refused, the slice left open, naming the slice."""
    said("the slice %s is put to the person: the behaviour of its entry use case %s" % (ident, entry.get("use_case")))
    try:
        decision = questions.ask_about_slice(root, ident, entry)
    except Refused as why:
        raise Refused("{names}: the slice ends its run open, the person not asked about its entry use case: %s" % why,
                      reason="questions.ask about slice failed", names=["slice:%s" % ident]) from why
    said("the person answered about the slice %s: the design-decision %s" % (ident, decision))
    return decision


def run(root, ident, port=transactions_port, wait=time.sleep, said=print, checks=product_check,
        designers=product_design, questions=product_questions):
    """The slice `ident` run to its end: the delivered transaction it was closed with, else refused (see above)."""
    product = product_store.read(root)
    entry = product_slice.held(product, ident)
    if entry.get("mode", DELEGATED) == DELEGATED:
        _designed(root, ident, entry, designers, said)
    else:       # involved: opened once the questions service completes asking the person (r163)
        _asked(root, ident, entry, questions, said)
    transaction = port.open_transaction(root, product.get("id") or "", ident, entry["use_case"], entry["context"])
    said("the transaction %s is open: %s asked of %s for the slice %s" % (
        transaction["id"], entry["use_case"], entry["context"], ident))
    while True:
        transaction = port.read_state(root, transaction["id"])
        status = transaction["status"]
        if status == "delivered":
            _checked(root, ident, transaction, checks, said)
            close(root, ident, transaction)
            said("the slice %s is closed: its transaction %s is delivered and checked" % (ident, transaction["id"]))
            return transaction
        if status in ENDING or status not in WAITING:
            raise Refused("{names}: the slice ends its run open, its transaction %s %s" % (transaction["id"], status),
                          reason="transaction %s" % status, names=["slice:%s" % ident, "status:%s" % status])
        said("the transaction %s is %s: its state is read again" % (transaction["id"], status))
        wait(poll())


def close(root, ident, transaction):
    """The slice `ident` closed with the delivered `transaction`, kept and committed; the product. One close at a
    time, as a goal run runs its slices at once in one process (product_pursue)."""
    with KEEPING:
        change(root, "spec mark slice: %s closed with the transaction %s" % (ident, transaction["id"]),
               product_slice.close_slice, ident, transaction)
        return product_store.read(root)
