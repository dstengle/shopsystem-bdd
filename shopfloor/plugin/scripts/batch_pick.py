"""The pick of `work batch start` (capability batches r1-r3; workflow simplification plan 4, D7, D8): the `ready` items
in rank order, up to `batch_size` of `.shop/delivery.toml` (default 4), each checked again by the readiness bar,
alone and then laid over the items picked before it, its ids renumbered past its capability's, theirs and those of
each batch `awaiting-merge` (i1737); the first item taken, laid over no item, checked once (b588).

The items the limits allow are taken first and checked each alone, then all laid together once (i1814): when every check
passes they are the pick. When one does not, the pick goes over the items one by one, as below, so what is left out or
returned, and why, is what that walk finds. Both are one walk (`_walked`), which `planned` gives batch_ahead too.

An item is blocked unless each item it depends on is `delivered` or picked earlier in this pick; the pick goes over
the table again until a pass picks nothing more, so a dependency ranked lower is still picked first. An item that no
longer passes alone goes back to `shaped`, its reasons under `## Notes`; one that passes alone but not laid with the
picked is left out and stays `ready`, as is one that exceeds the review limit (batch_estimate, b483: checked before
the bar, so an item past it is left out with no run of the bar and stays `ready` whether it would pass or not, b640;
the pick goes on to the items after it, the first item taken whatever its estimate). Nothing is written: `batch_start` commits what the pick gives.

A ready item is picked only with a go-ahead (i1632, i1687, i1691, batches r492-r499, decisions 0213, 0219): its own,
or an accepted transaction it serves;
each other is left out first and named (batch_go_ahead),
before the review limit and the bar. Starting an epic is no go-ahead (r241-r243 retired), but epic rank still orders
the pick: the ready items of each `started` epic come first, the highest-ranked epic's first (an unranked one after
the ranked), each epic's in rank order; then the other ready items, in rank order (`by_epic`). Over that order the pick
takes no second item of an epic while an item of another epic, or of none, that passes and fits is left, since two
items of one epic mostly change the same files; then it takes the items passed over, in order (`taking`, i1800)."""
import copy
from collections import namedtuple

import backlog_items
import backlog_lifecycle
import backlog_lines
import backlog_moves
import backlog_view
import batch_estimate
import batch_go_ahead
import batch_plan
import epic
import readiness_bar
from batch_git import delivery
from epic_roadmap import by_rank
from plumbing.shop_refused import Refused

SIZE = 4
Pick = namedtuple("Pick", "picked returned left_out renumbered superseded unrun over", defaults=({}, (), (), ()))
# superseded: batch_start's (b741); unrun: batch_start's, of a kept item whose laid scenarios' run stopped (b507)


def batch_size(root):
    size = delivery(root).get("batch_size", SIZE)
    if not isinstance(size, int) or isinstance(size, bool) or size < 1:
        raise backlog_items.Refused(".shop/delivery.toml: batch_size %r is not a whole number above 0" % (size,))
    return size


def by_epic(root, items):
    """The items, in their order, those of the started epics first by the epics' rank."""
    started = sorted((e for e in epic.epics(root) if e.status == "started"), key=by_rank)
    place = {name: n for n, found in enumerate(started) for name in found.items}
    return sorted(items, key=lambda item: place.get(item.name, len(started)))


def _blocked(item, by_name, picked):
    chosen = {i.name for i in picked}
    return any(d not in chosen and (by_name[d].status if d in by_name else "missing") != "delivered"
               for d in item.depends_on)


def _fresh(root):
    """The test whether an item is of no epic that one of the items picked is of; an item in no epic is one of its
    own (i1800)."""
    epic_of = {name: found.name for found in epic.epics(root) for name in found.items}

    def fresh(item, picked):
        return epic_of.get(item.name, item.name) not in {epic_of.get(i.name, i.name) for i in picked}
    return fresh


def taking(root, ready, by_name, picked):
    """The `ready` items in the order the pick tries them (i1800, batches r527-r529), each once, read off `picked` as
    the caller fills it: going over them in order, each that is not blocked and whose epic no picked item is of; with
    none of those left, the first of the items passed over, then again. A blocked item is tried once it is not."""
    left, fresh = list(ready), _fresh(root)
    while True:
        before = len(left)
        for item in list(left):
            if fresh(item, picked) and not _blocked(item, by_name, picked):
                left.remove(item)
                yield item
        if len(left) == before:
            passed = next((i for i in left if not _blocked(i, by_name, picked)), None)
            if passed is None:
                return
            left.remove(passed)
            yield passed


def _waiting(root, items):
    """{capability, or "universal": ids} of the `in-batch` items of every batch `awaiting-merge`: on that batch's
    branch and not yet in the base's `spec/`, so a batch opened beside it takes none of them (i1737)."""
    names = {t.item for b in batch_plan.batches(root) if b.status == "awaiting-merge" for t in b.tasks}
    taken = {}
    for item in items:
        if item.name not in names or item.status != "in-batch":
            continue
        blocks = backlog_lines.read(item, "the item %s" % item.name)
        for block in blocks:
            taken.setdefault(block.capability, set()).update(
                {g.id for g in block.groups} | {r for g in block.groups for r, _ in g.requirements})
        if blocks.universal:
            taken.setdefault("universal", set()).update(u for u, _ in blocks.universal)
    return taken


def _bar(root):
    """The readiness bar's reasons of an item, over `others` or, `whole`, with them as one; an item alone checked once."""
    alone = {}

    def reasons(item, *laid):
        if laid:
            return readiness_bar.check(root, item, *laid)[0]
        if item.name not in alone:
            alone[item.name] = readiness_bar.check(root, item)[0]
        return alone[item.name]
    return reasons


def _passing(*_):
    """A bar that every item passes."""
    return []


def _alone(root, item, waiting, bar):
    """(`bar`'s reasons for the item alone, the copy checked, its renumbered pairs, the ids taken with its own): its
    ids moved past the spec's and those `waiting` for a merge only (a copy is checked, so an item whose ids a
    delivered batch took is not returned for them). With nothing picked before it, this is the check laid over the
    picked too, and the pick takes the copy (b588)."""
    alone, taken = copy.deepcopy(item), copy.deepcopy(waiting)
    pairs = backlog_lines.renumber(root, alone, taken)
    return bar(alone), alone, pairs, taken


class _State:
    """What a pick has taken so far: the items picked (renumbered), the ids they and the batches awaiting their merge
    (`waiting`, of `everything`, the backlog's items) took, their estimates' sum, the items it returned, left out
    and renumbered, and each picked item as it was checked `alone`."""

    def __init__(self, root, everything, picked=()):
        self.waiting = _waiting(root, everything)
        self.picked, self.taken, self.spent = [], copy.deepcopy(self.waiting), 0
        self.returned, self.left_out, self.renumbered, self.over, self.alone = [], [], {}, [], []
        for item in picked:         # ids already apart: renumbered again, they keep them and fill `taken`
            backlog_lines.renumber(root, copy.deepcopy(item), self.taken)
            self.picked.append(item)
            self.spent += batch_estimate.estimate(item)

    def result(self, picked):
        return Pick(picked, self.returned, self.left_out, self.renumbered, over=tuple(self.over))


def _tried(root, item, state, review_limit, first, bar):
    """The item picked into `state`, left out or returned, by the reasons `bar` gives. `first`: whether the pick took
    nothing before it."""
    if batch_estimate.exceeds(state.spent, item, 0 if first else 1, review_limit):   # before the bar (b640)
        state.left_out.append((item, [batch_estimate.reason(state.spent, item, review_limit)]))
        state.over.append(item.name)
        return
    reasons, alone, alone_pairs, alone_taken = _alone(root, item, state.waiting, bar)
    if reasons:
        backlog_lifecycle.reopen(item, "returned by work batch start: %s" % "; ".join(reasons))
        state.returned.append((item, reasons))
        return
    if not first:
        trial, trial_taken = copy.deepcopy(item), copy.deepcopy(state.taken)
        pairs = backlog_lines.renumber(root, trial, trial_taken)
        reasons = bar(trial, state.picked)
    else:           # laid over no item: the check alone, done once (b588)
        trial, trial_taken, pairs = alone, alone_taken, alone_pairs
    if reasons:
        state.left_out.append((item, reasons))
        return
    if pairs:
        state.renumbered[trial.name] = pairs
        backlog_moves.add_note(trial, "renumbered by work batch start: %s" % ", ".join(
            "%s -> %s" % pair for pair in pairs))
    state.taken = trial_taken
    state.picked.append(trial)
    state.alone.append(alone)
    state.spent += batch_estimate.estimate(trial)


def _table(root):
    """(the backlog's items, the ready ones with a go-ahead in rank order, (item, reasons) of each held for want of
    one, before the limit and the bar (i1632))."""
    everything = backlog_items.items(root)
    ready = by_epic(root, next((its for state, its in backlog_view.ordered(everything) if state == "ready"), []))
    return (everything, *batch_go_ahead.split(root, ready))


def _walked(root, table, size, bar):
    """The `_State` once the pick went over the ready items of `table` up to `size`, each judged by `bar`."""
    everything, ready, held = table
    state, review_limit = _State(root, everything), batch_estimate.limit(root)
    state.left_out.extend(held)
    for item in taking(root, ready, {i.name: i for i in everything}, state.picked):
        _tried(root, item, state, review_limit, not state.picked, bar)
        if len(state.picked) >= size:
            break
    return state


def planned(root):
    """The `_State` of the next pick were the bar to pass every item: those `picked`, and each `alone`, numbered as the
    pick checks them."""
    size = batch_size(root)
    return _walked(root, _table(root), size, _passing)


def _together(state, bar):
    """Whether each item taken passes alone and all of them pass laid together as one. A lay refused is no pass: the
    walk one by one says it."""
    if any(bar(item) for item in state.alone):
        return False
    try:
        return len(state.picked) < 2 or not bar(state.picked[-1], state.picked[:-1], True)
    except Refused:
        return False


def pick(root, size=None):
    """The Pick (D7): `picked` in pick order, renumbered (each with its `## Notes` line, and the pairs of this pick
    under its name in `renumbered`, plan 4 review M1); `returned` and `left_out` as (item, reasons), the returned set
    `shaped` with the note; `over` the names of the items left out for the review limit."""
    size = batch_size(root) if size is None else size
    table, bar = _table(root), _bar(root)
    state = _walked(root, table, size, _passing)
    if not _together(state, bar):
        state = _walked(root, table, size, bar)
    return state.result(state.picked)


def again(root, kept, over, size=None):
    """The Pick of the items left out for the review limit (`over`, in the order the pick tried them) tried again after
    the items kept (`kept`, renumbered) once an item picked before them was given back at opening (b883, batches
    r447), those of an epic no picked item is of first here too (i1800): each picked
    whose estimate, added to the kept items' and those picked before it here, is within the limit and which the bar
    passes laid over them, up to `batch_size` with the kept. An item that depends on one not `delivered` is not
    picked: its workspace would be made from that item's task branch, which this pick does not lay. `picked` holds the
    new items only."""
    size = batch_size(root) if size is None else size
    everything = backlog_items.items(root)
    state, review_limit = _State(root, everything, kept), batch_estimate.limit(root)
    by_name = {i.name: i for i in everything}
    left, fresh, bar = list(over), _fresh(root), _bar(root)
    while left:
        item = next((i for i in left if fresh(i, state.picked)), left[0])
        left.remove(item)
        if len(state.picked) >= size:
            state.left_out.append((item, ["the batch is full: %d items" % size]))
            continue
        if _blocked(item, by_name, []):
            state.left_out.append((item, ["it depends on an item not delivered, which this second pick does not lay"]))
            continue
        _tried(root, item, state, review_limit, not state.picked, bar)
    return state.result(state.picked[len(kept):])

