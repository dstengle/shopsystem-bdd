"""An item's provenance, who raised it (items r232-r245, i1880): worked out from its origin and never chosen by hand. A
quote or a report is `human`; a review finding, a batch or an observation `self`; a context request
`other-bounded-context`; a job or a slice `product`; an origin that is an item gives that item's. An item with no origin
has the one its header keeps: `self` when a session said so on noting it, else `not-known`. A header written before keeps
`own` or `peer` (`OLDER`) until `shop migrate upgrade` writes it again, read by what each is now."""
import re

from backlog_header import (
    BATCH,
    FINDING,
    ISSUE,
    ITEM,
    OBSERVATION,
    PRODUCT,
    QUOTE,
    REQUEST,
)

SELF, NOT_KNOWN = "self", "not-known"
OUTSIDE = ("other-bounded-context", "product")     # what ranks ahead unrated and is urgent unless said (r243, r244)
PROVENANCES = ("human", SELF, *OUTSIDE, NOT_KNOWN)
OLDER = {"own": NOT_KNOWN, "peer": "other-bounded-context"}
GIVES = ((QUOTE, "human"), (ISSUE, "human"), (FINDING, SELF), (BATCH, SELF), (OBSERVATION, SELF),
         (REQUEST, "other-bounded-context"), (PRODUCT, "product"))


def worked_out(name, origin_of, kept_of):
    """The provenance of the item `name`: `origin_of(name)` is the origin an item has and `kept_of(name)` what its header
    keeps, each None when there is none. A chain of items that comes round, or ends at one that is gone, is not known."""
    seen = set()
    while name not in seen:
        seen.add(name)
        origin = origin_of(name)
        if origin is None:
            kept = kept_of(name)
            return OLDER.get(kept, kept) or NOT_KNOWN
        if not re.fullmatch(ITEM, origin):
            return next(gives for form, gives in GIVES if re.fullmatch(form, origin))
        name = origin
    return NOT_KNOWN


def known(items):
    """{name: its provenance} of each of `items`, every item of the backlog."""
    by_name = {i.name: i for i in items}
    return {name: worked_out(name, lambda n: getattr(by_name.get(n), "origin", None),
                             lambda n: getattr(by_name.get(n), "provenance", None)) for name in by_name}


def of(root, item):
    """The provenance of one item, reading only the items its origin leads back through."""
    import backlog_items     # which reads the values from here
    read = {item.name: item}

    def held(name):
        if name not in read:
            try:
                read[name] = backlog_items.find(root, name)
            except backlog_items.Refused:
                read[name] = None
        return read[name]
    return worked_out(item.name, lambda n: getattr(held(n), "origin", None),
                      lambda n: getattr(held(n), "provenance", None))
