"""How the work page draws its prioritized work and its work completed (capability pages r81-r89, i1728, i1729), its left
and right columns of cards (decision 0224), from what spec_page_work_data gathered. `prioritized(work, shop)` gives each
item of the data's `prioritized` a card with its name a link beside its title and its status. `completed(work, shop)`
gives each of its `completed` a card with its name a link beside its title, a link for the batch that delivered it and
the day of the batch's merge commit; past `FOLDED` of them the older ones are folded, as an epic's page folds them."""
import html

FOLDED = 30
NO_PRIORITIZED = "No item is ready or shaped."
NO_COMPLETED = "No item is delivered by a merged batch yet."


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
    out = [card(work, shop.readable(item["name"]), ' <span class="status">%s</span>' % item["status"])
           for item in work.data["prioritized"]]
    return "<h2>Prioritized work</h2>\n" + cards(out, NO_PRIORITIZED)


def completed(work, shop):
    """The HTML of the items the batches merged last delivered, newest first, each with the batch that delivered it and its merge date."""
    out = []
    for item in work.data["completed"]:
        batch, day = shop.readable(item["batch"]), item["merge_date"]
        out.append(card(work, shop.readable(item["name"]), '<small>by %s%s</small>' % (
            work.link(batch, batch.name), ' <span class="date">merged on %s</span>' % day if day else "")))
    return "<h2>Work completed</h2>\n" + cards(out, NO_COMPLETED)
