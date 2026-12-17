"""The go-ahead at the opening of a batch (i1632, i1687, i1691, batches r492-r499; decisions 0213, 0219): `work batch
start` builds a ready item when the item serves a transaction its bounded context has accepted (its `serves:`, the
transaction's status read through the transactions port), or when the item has its own go-ahead (`go_ahead: granted`,
`work go-ahead`); it reads no product mark. Each other ready item is left out of the pick before the review limit and
the readiness bar are tried on it, and named with what would let it in; it stays `ready`. A batch's own review
findings are fixed inside it, never picked, so nothing here gates them. Starting an epic is no go-ahead: epic rank may
still order the items picked (batch_pick's `by_epic`)."""
import transactions_port
from plumbing.shop_refused import Refused


def accepted(root, item):
    """Whether the item serves a transaction whose status is `accepted`; one the adapter does not keep is not."""
    if not item.serves:
        return False
    try:
        return transactions_port.read_state(root, item.serves)["status"] == "accepted"
    except Refused:
        return False


def cleared(root, item):
    """Whether the item may be built: an accepted transaction it serves, or its own go-ahead."""
    return item.go_ahead == "granted" or accepted(root, item)


def reason(item):
    """Why the item is left out, and what would let it in."""
    serving = " (the transaction %s it serves is not accepted)" % item.serves if item.serves else ""
    return "no go-ahead of its own and no accepted transaction it serves%s: `work go-ahead %s`" % (serving, item.name)


def split(root, items):
    """(the items that may be built, in their order; [(item, [reason])] of each left out)."""
    held = {i.name for i in items if not cleared(root, i)}
    return [i for i in items if i.name not in held], [(i, [reason(i)]) for i in items if i.name in held]
