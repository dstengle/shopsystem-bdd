"""The data of the work page (capability pages r95-r101, i1843, decision 0231): what the page shows, with none of its
layout. `gathered(shop)` is that one JSON object, each list in the page's order, which the front end draws
(spec_page_app, i1844) and `shop work open --work --json` gives (spec_page_work), so the two never differ:
`shop`, what the shop calls itself;
`prioritized`, each item `ready` or `shaped` (`PRIORITIZED`), the ready first and each status's in the backlog's rank
order (backlog_view's `rank_key`), with every epic that holds it;
`upcoming`, each started epic that holds an item, with its items still to deliver, those not of `LEFT_OUT`;
`building`, each batch neither merged nor abandoned, with its pull request, or None, and each item of its tasks, with no
title and no status where no item of the name can be read;
`completed`, each item `delivered` whose task is done in one of the `MERGED` batches merged last, newest first, with
that batch and its merge date (spec_batch_merges), one two batches delivered with the newest;
`merged`, the `LAST` batches merged last, newest first, each with its merge date, None where no commit holds its merge.
An artifact is given by its artifact name and the title the pages show it by. The pages' server gives the object at
`ADDRESS` as `TYPE`, in the form the pages' adapter contract states (spec/adapters/pages.toml). It reads only."""
import re
from types import SimpleNamespace

import spec_batch_merges
import spec_page_batch
from backlog_header import DERIVES, ORIGIN
from backlog_provenance import worked_out
from backlog_view import WEIGHT, rank_key
from spec_page_front import ENDED, artifacts
from spec_page_html import split
from spec_page_shell import titled
from spec_requirement_history import done

ADDRESS = "/work.json"
TYPE = "application/json"
PRIORITIZED = ("ready", "shaped")
LEFT_OUT = ("delivered", "refused", "withdrawn")
MERGED = 5           # the batches merged last whose items the work completed gives (pages#r89)
LAST = 3      # how many of the batches merged last are given themselves


def rated(item):
    """The fields the backlog's rank order reads of `item`, a rating it does not know none."""
    said = {key: item.fields.get(key) for key in ("value", "urgency", "size")}
    return SimpleNamespace(name=item.name, **{key: value if value in WEIGHT else None for key, value in said.items()})


def provenance(shop, name):
    """The provenance of the item `name`, as the backlog works it out; an origin of no origin's form is none."""
    def said(of, key):
        item = shop.readable(of)
        found = item.fields.get(key) if item and item.kind == "item" else None
        return found if isinstance(found, str) else None

    def origin(of):
        found = said(of, "origin") or said(of, DERIVES)
        return found if found and re.fullmatch(ORIGIN, found) else None
    return worked_out(name, origin, lambda of: said(of, "provenance"))


def ranked(shop, items):
    """`items`, all of one status, in the backlog's rank order."""
    plain = [rated(item) for item in items]
    key = rank_key(plain, {item.name: provenance(shop, item.name) for item in items})
    return [item for _, item in sorted(zip(plain, items), key=lambda pair: key(pair[0]))]


def held(shop, epic):
    """The items the epic holds, in its order; a name that reads as no item left out."""
    names = epic.fields.get("items")
    found = (shop.readable(name) for name in dict.fromkeys(names if isinstance(names, list) else []))
    return [item for item in found if item and item.kind == "item"]


def told(item):
    return {"name": item.name, "title": item.shown, "status": item.status}


def prioritized(shop, holding):
    """The items ready or shaped, each with its epics of `holding`, [(an epic, the items it holds)]."""
    items = [item for item in artifacts(shop, "item", shop.layout.backlog) if item.status in PRIORITIZED]
    return [{**told(item), "epics": [{"name": epic.name, "title": epic.title} for epic, its in holding
                                     if any(each.name == item.name for each in its)]}
            for status in PRIORITIZED for item in ranked(shop, [item for item in items if item.status == status])]


def upcoming(holding):
    return [{"epic": epic.name, "title": epic.title,
             "to_deliver": [told(item) for item in items if item.status not in LEFT_OUT]}
            for epic, items in holding if epic.status == "started" and items]


def being_built(shop, batch):
    items = []
    for name in spec_page_batch.names(split(batch.text)[1]):
        item = shop.readable(name)
        items.append({**told(item), "name": name} if item and item.kind == "item" else
                     {"name": name, "title": None, "status": None})
    return {"name": batch.name, "title": batch.shown, "status": batch.status,
            "pull_request": batch.fields.get("pull_request") or None, "items": items}


def completed(shop, merged):
    """The items the batches `merged`, [(a batch, its merge date)], delivered."""
    out = {}
    for batch, day in merged:
        for item in map(shop.readable, done(batch)):
            if item and item.kind == "item" and item.status == "delivered" and item.name not in out:
                out[item.name] = {"name": item.name, "title": item.shown, "batch": batch.name, "merge_date": day}
    return list(out.values())


def gathered(shop):
    """The data of the work page of `shop`."""
    batches = artifacts(shop, "batch", shop.layout.batches)
    holding = [(epic, held(shop, epic)) for epic in artifacts(shop, "epic", shop.layout.epics)]
    merged = spec_batch_merges.last(shop, batches, max(MERGED, LAST))     # only these are read: each date asks git
    return {"shop": titled(shop), "prioritized": prioritized(shop, holding), "upcoming": upcoming(holding),
            "building": [being_built(shop, batch) for batch in batches if batch.status not in ENDED],
            "completed": completed(shop, merged[:MERGED]),
            "merged": [{"name": batch.name, "title": batch.shown, "merge_date": day} for batch, day in merged[:LAST]]}
