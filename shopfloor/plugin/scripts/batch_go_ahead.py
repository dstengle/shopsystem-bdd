"""The person's go-ahead at the opening of a batch (i1632, i1687, batches r491-r497; decision 0213): `work batch start`
builds a ready item only when the item has its own go-ahead (`go_ahead: granted`, `work go-ahead`). Each other ready
item is left out of the pick before the review limit and the readiness bar are tried on it, and named with what would
let it in; it stays `ready`. A batch's own review findings are fixed inside it, never picked, so nothing here gates
them. Starting an epic is no go-ahead: epic rank may still order the items picked (batch_pick's `by_epic`)."""


def cleared(item):
    """Whether the item may be built: its own go-ahead."""
    return item.go_ahead == "granted"


def reason(item):
    """Why the item is left out, and what would let it in."""
    return "no go-ahead of its own: `work go-ahead %s`" % item.name


def split(root, items):
    """(the items that may be built, in their order; [(item, [reason])] of each left out)."""
    return [i for i in items if cleared(i)], [(i, [reason(i)]) for i in items if not cleared(i)]
