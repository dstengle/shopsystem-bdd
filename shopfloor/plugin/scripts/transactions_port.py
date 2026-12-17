"""The transactions driven port (transactions r1-r8, i1689, i1688; decision 0219): what one shop asks of another for a
slice, through whichever adapter keeps it, its first the file mailbox (transactions_mailbox). `open_transaction` opens
one for a slice, from its asker, with the use case name it asks and the bounded context that holds it, kept `open`;
`read_state` gives back a transaction as it stands, {id, status, asker, slice, use_case, context, reason,
resolution}, its status one of `STATUSES`, the one thing the asker reads of the other side; a transaction the adapter
does not keep is refused naming it.

The bounded context asked answers an `open` transaction (`answer`), `accepted`, or `countered` with its reason (one
without a reason refused naming the reason, r5), and a transaction answered once is not answered again (r6); it
delivers an `accepted` one with its resolution, the requirement ids and the version that hold its use case
(`deliver`, r7), and one not `accepted` is not delivered (r8). Each refusal names the transaction and its status."""
import transactions_mailbox
from plumbing.shop_refused import Refused

STATUSES = ("open", "accepted", "countered", "delivered", "withdrawn")
ANSWERS = ("accepted", "countered")
NOT_OPEN, NO_REASON, NOT_ACCEPTED = "transaction not open", "no reason", "transaction not accepted"


def open_transaction(root, asker, slice_id, use_case, context, adapter=transactions_mailbox):
    """The transaction opened for the slice `slice_id`, as the adapter keeps it."""
    return adapter.open(root, asker, slice_id, use_case, context)


def read_state(root, ident, adapter=transactions_mailbox):
    """The transaction `ident` as it stands."""
    found = adapter.read(root, ident)
    if found is None:
        raise Refused("{names} is no transaction kept", reason="transaction not kept", names=["transaction:%s" % ident])
    return found


def _standing(root, ident, want, why, adapter):
    """The transaction `ident`, refused naming it and its status unless its status is `want`."""
    found = read_state(root, ident, adapter)
    if found["status"] != want:
        raise Refused("{names}: the transaction is %s, not %s" % (found["status"], want), reason=why,
                      names=["transaction:%s" % ident, "status:%s" % found["status"]])
    return found


def answer(root, ident, status, reason=None, adapter=transactions_mailbox):
    """The open transaction `ident` answered `accepted`, or `countered` with its `reason`; the transaction after it."""
    if status not in ANSWERS:
        raise Refused("{names} is no answer of a transaction (%s)" % ", ".join(ANSWERS), reason="no answer",
                      names=["status:%s" % status])
    _standing(root, ident, "open", NOT_OPEN, adapter)
    if status == "countered" and not (reason or "").strip():
        raise Refused("the transaction %s is countered without a {names}" % ident, reason=NO_REASON,
                      names=["reason"])
    message = {"type": "response", "answer": status}
    if status == "countered":
        message["reason"] = reason
    return adapter.reply(root, ident, message)


def deliver(root, ident, resolution, adapter=transactions_mailbox):
    """The accepted transaction `ident` delivered with its `resolution`; the transaction after it."""
    _standing(root, ident, "accepted", NOT_ACCEPTED, adapter)
    return adapter.reply(root, ident, {"type": "result", "resolution": resolution})
