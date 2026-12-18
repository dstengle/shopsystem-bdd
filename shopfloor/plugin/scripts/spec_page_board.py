"""The work page's prioritized work and its work completed (capability pages r81-r89, i1728, i1729), its left and right
columns of cards (decision 0224). `prioritized(work, shop)` gives each item `ready` or `shaped` (`PRIORITIZED`), a card
with its name a link beside its title, the ready ones before the shaped and each status's in the backlog's rank order
(backlog_view's `rank_key`), noted in the work page's `prioritized`. `completed(work, shop, batches)` gives each item
`delivered` whose task is done in one of the `MERGED` batches merged last, newest first, a card with its name a link beside its title, a link for
the batch that delivered it and the day of the batch's merge commit (spec_batch_merges), noted in `completed`; past
`FOLDED` of them the older ones are folded, as an epic's page folds them. An item two batches delivered is given with
the newest. Each reads only."""
import html
from types import SimpleNamespace

import spec_batch_merges
from backlog_view import WEIGHT, rank_key
from spec_page_front import artifacts
from spec_requirement_history import done

PRIORITIZED = ("ready", "shaped")
FOLDED = 30
MERGED = 5           # the batches merged last whose items the work completed gives (pages#r89)
NO_PRIORITIZED = "No item is ready or shaped."
NO_COMPLETED = "No item is delivered by a merged batch yet."


def rated(item):
    """The fields the backlog's rank order reads of `item`, a rating it does not know none."""
    said = {key: item.fields.get(key) for key in ("value", "urgency", "size")}
    return SimpleNamespace(name=item.name, provenance=item.fields.get("provenance") or "own",
                           **{key: value if value in WEIGHT else None for key, value in said.items()})


def ranked(items):
    """`items`, all of one status, in the backlog's rank order."""
    plain = [rated(item) for item in items]
    key = rank_key(plain)
    return [item for _, item in sorted(zip(plain, items), key=lambda pair: key(pair[0]))]


def card(work, item, *more):
    """The HTML of the card of `item`: its name a link, its title, and the HTML `more` below them."""
    title = '<span class="title">%s</span>' % html.escape(item.shown) if item.shown != item.name else ""
    return '<li class="card">%s %s%s</li>' % (work.link(item, item.name), title, "".join(more))


def cards(entries, none):
    """The HTML list of the cards `entries`, the older past FOLDED folded, or the words `none`."""
    if not entries:
        return '<p class="none">%s</p>' % none
    shown = '<ul class="cards">\n%s\n</ul>' % "\n".join(entries[:FOLDED])
    if len(entries) <= FOLDED:
        return shown
    return '%s\n<details class="details"><summary>%d more</summary>\n<ul class="cards">\n%s\n</ul>\n</details>' % (
        shown, len(entries) - FOLDED, "\n".join(entries[FOLDED:]))


def prioritized(work, shop):
    """The HTML of the items ready or shaped, the ready first, each status's in rank order."""
    items = [item for item in artifacts(shop, "item", shop.layout.backlog) if item.status in PRIORITIZED]
    out = []
    for status in PRIORITIZED:
        for item in ranked([item for item in items if item.status == status]):
            work.prioritized.append({"name": item.name, "title": item.shown, "status": status})
            out.append(card(work, item, ' <span class="status">%s</span>' % status))
    return "<h2>Prioritized work</h2>\n" + cards(out, NO_PRIORITIZED)


def delivered(shop, batches):
    """[(an item delivered, the merged batch among the `MERGED` merged last that delivered it, its merge date)], newest
    first: only those are read, as each merge date asks git."""
    out, seen = [], set()
    for batch, day in spec_batch_merges.last(shop, batches, MERGED):
        for item in map(shop.readable, done(batch)):
            if item and item.kind == "item" and item.status == "delivered" and item.name not in seen:
                seen.add(item.name)
                out.append((item, batch, day))
    return out


def completed(work, shop, batches):
    """The HTML of the items the batches merged last delivered, newest first, each with the batch that delivered it and its merge date."""
    out = []
    for item, batch, day in delivered(shop, batches):
        work.completed.append({"name": item.name, "title": item.shown, "batch": batch.name, "merge_date": day})
        out.append(card(work, item, '<small>by %s%s</small>' % (
            work.link(batch, batch.name), ' <span class="date">merged on %s</span>' % day if day else "")))
    return "<h2>Work completed</h2>\n" + cards(out, NO_COMPLETED)
