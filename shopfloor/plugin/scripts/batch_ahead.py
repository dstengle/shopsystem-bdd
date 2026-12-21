"""The states a pick checks, made ready side by side (i1797, i1814): each ready item that `work batch start` may pick laid
alone on the base, and all of them laid together, each checked by the readiness bar itself in a process of its own, whose
result is kept (readiness_kept) for the pick to read, so an opening after it computes none. The items and their numbers
are those of the pick's own walk (batch_pick's `planned`). It decides nothing: a state that fails is left to the pick,
which says why. A state kept already is not checked again, and one that another preparing checks (the one a merge or an
item's go-ahead starts in the background, batch_warm) is waited for, then read."""
import contextlib
import json
import subprocess
import sys

import backlog_items
import batch_pick
import readiness_bar
import spec_prefetch
from backlog_section import SECTION
from plumbing import plugin_home
from plumbing.shop_refused import Refused


def _likely(root):
    """The items the next pick takes were the bar to pass every one."""
    return batch_pick.planned(root).picked


def _states(root):
    """[[item, ...]] each item of the next pick alone, numbered as the pick checks it, then all of them together."""
    laid = batch_pick.planned(root)
    return [[item] for item in laid.alone] + ([list(laid.picked)] if len(laid.picked) > 1 else [])


def states(root):
    """`_states`, each item by its name."""
    return [[item.name for item in items] for items in _states(root)]


def prepared(root):
    """Each of the states whose result is not kept checked side by side, the base's own state first; waited for. One
    that fails, or cannot be started, is passed over."""
    import batch_warm
    try:
        left = [items for items in _states(root) if not readiness_bar.kept(root, items)]
    except Refused:         # an item's file that cannot be read: the pick says so
        return
    if not left:
        return
    batch_warm.before(root)
    running, share = [], spec_prefetch.shared(len(left))
    for items in left:
        order = {"items": [[i.name, i.sections.get(SECTION, "")] for i in items], "processes": share}
        with contextlib.suppress(OSError):
            process = subprocess.Popen([sys.executable, str(plugin_home.script("batch_ahead.py")), str(root)], text=True,
                                       stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            running.append(process)
            with process.stdin:
                process.stdin.write(json.dumps(order))
    for process in running:
        process.wait()


def prepare(root, named, processes):
    """The state of `root` with the items `named` ((name, requirement lines), as the pick numbers them) laid checked."""
    items = []
    for name, lines in named:
        items.append(backlog_items.find(root, name))
        items[-1].sections[SECTION] = lines
    readiness_bar.well_formed(root, items[-1], items[:-1] or None, len(items) > 1, processes)


if __name__ == "__main__":
    ordered = json.load(sys.stdin)
    prepare(sys.argv[1], ordered["items"], ordered["processes"])
