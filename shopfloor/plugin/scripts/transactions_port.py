"""The transactions driven port (transactions r1, r2, i1689; decision 0219): what one shop asks of another for a
slice, through whichever adapter keeps it, its first the file mailbox (transactions_mailbox). `open_transaction` opens
one for a slice, from its asker, with the use case name it asks and the bounded context that holds it, kept `open`;
`read_state` gives back a transaction as it stands, {id, status, asker, slice, use_case, context, resolution}, its
status one of `STATUSES`, the one thing the asker reads of the other side; a transaction the adapter does not keep is
refused naming it."""
import transactions_mailbox
from plumbing.shop_refused import Refused

STATUSES = ("open", "accepted", "countered", "delivered", "withdrawn")


def open_transaction(root, asker, slice_id, use_case, context, adapter=transactions_mailbox):
    """The transaction opened for the slice `slice_id`, as the adapter keeps it."""
    return adapter.open(root, asker, slice_id, use_case, context)


def read_state(root, ident, adapter=transactions_mailbox):
    """The transaction `ident` as it stands."""
    found = adapter.read(root, ident)
    if found is None:
        raise Refused("{names} is no transaction kept", reason="transaction not kept", names=["transaction:%s" % ident])
    return found
