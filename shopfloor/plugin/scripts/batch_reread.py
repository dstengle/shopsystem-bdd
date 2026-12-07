"""The started epics a merged batch moved (capability batches r246, r247, b1212): each epic whose status is `started`
that holds an item of the batch's tasks, with each of its items whose status is not `delivered`, for the session to
read again in light of what was delivered (reshape, split, withdraw or add). A started epic that holds no item of the
batch, and an epic that is not started, is not named."""
import backlog_items
import epic
from plumbing.shop_files import Refused


def moved(root, batch):
    """[(each started epic holding an item of the batch, [its items not delivered])], by the epic's number."""
    mine = {t.item for t in batch.tasks}
    out = []
    for found in epic.epics(root):
        if found.status != "started" or not mine & set(found.items):
            continue
        left = []
        for name in found.items:
            try:
                item = backlog_items.find(root, name)
            except Refused:
                continue
            if item.status != "delivered":
                left.append(item)
        out.append((found, left))
    return out


def said(epics):
    """The lines `work batch merged` prints of them: each epic's heading, then a line for each item to read again."""
    out = []
    for found, items in epics:
        out.append("%s started: read again its items not delivered (reshape, split, withdraw or add)"
                   % epic.label(found))
        out += ["  %s %s" % (backlog_items.label(i), i.status) for i in items] or ["  (none left to deliver)"]
    return out
