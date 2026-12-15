"""The person's go-ahead at the opening of a batch (i1632, batches r478-r484; decision 0213): `work batch start` builds
a ready item only when the item has its own go-ahead (`go_ahead: granted`, `work go-ahead`) or the product feature it
moves forward is marked for implementation (`mark = "marked"` in the product file, `spec mark feature`). Each other
ready item is left out of the pick before the review limit and the readiness bar are tried on it, and named with what
would let it in; it stays `ready`. A follow-up and an item split from another move forward the product feature of the
item they came from (epic_flow, backlog_split), and a batch's own review findings are fixed inside it, never picked,
so nothing here gates them. Starting an epic is no go-ahead: epic rank may still order the items picked
(batch_pick's `by_epic`)."""
import product_store

MARKED = "marked"


def marked(root):
    """The ids of the product features the product file marks for implementation."""
    return {ident for ident, feature in product_store.read(root).get("features", {}).items()
            if isinstance(feature, dict) and feature.get("mark") == MARKED}


def cleared(item, features):
    """Whether the item may be built: its own go-ahead, or a product feature among `features` (the marked ones)."""
    return item.go_ahead == "granted" or (item.feature is not None and item.feature in features)


def reason(item):
    """Why the item is left out, and what would let it in."""
    said = "neither its own go-ahead nor a product feature marked for implementation: `work go-ahead %s`" % item.name
    if item.feature:
        said += " or `spec mark feature %s`" % item.feature
    return said


def split(root, items):
    """(the items that may be built, in their order; [(item, [reason])] of each left out)."""
    features = marked(root)
    return ([i for i in items if cleared(i, features)],
            [(i, [reason(i)]) for i in items if not cleared(i, features)])
