"""A report told when an item that refers to it moves (items r89-r96, b1095): once the item's move is committed,
each report the item names under `reports:` (backlog_reports, b1094) gets an entry, a comment on its issue posted
through the request exchange's issue host port (request_gh; decision 0175), saying in the reporter's terms what
became of the item: shaped, ready, being built, delivered, or withdrawn with its reason. The report is closed when
the item is delivered or withdrawn and, before the move, just one item the report refers to (its record's last
mark of each item saying `linked`) was not `delivered` or `withdrawn` (r94, r95); a report another item still
waits on stays open (r96).

The item's move stands whatever the report's host answers: a report that cannot be told is named on stderr, never
undoing the move."""
import sys

import request_gh
from backlog_items import Refused, items, label
from backlog_reports import MARK

DONE = ("delivered", "withdrawn")
NEWS = {"shaped": "The backlog item %s, which this report waits on, is shaped: what it is to do is settled.",
        "ready": "The backlog item %s, which this report waits on, is ready: it waits for a batch to build it.",
        "in-batch": "The backlog item %s, which this report waits on, is being built.",
        "delivered": "The backlog item %s, which this report waits on, is delivered: its change is in the product "
                     "and ships with the next release.",
        "withdrawn": "The backlog item %s, which this report waits on, is withdrawn and will not be built: %s"}
CLOSING = "Every backlog item this report waited on is delivered or withdrawn, so the report is closed."
STATUS_MARK = "<!-- shop: status %s %s -->"


def referred(comments):
    """The ids of the items the report's record refers to: each item whose last mark says `linked`."""
    last = {}
    for _, body in comments:
        for found in MARK.finditer(body):
            last[found.group(2)] = found.group(1)
    return [ident for ident, said in last.items() if said == "linked"]


def waiting(root, idents, item, before):
    """The ids of `idents` whose item is not `delivered` or `withdrawn`, `item` as it was before its move; an item no
    file of this backlog holds counts as waiting, its status unknown here."""
    status = {i.ident: i.status for i in items(root)}
    status[item.ident] = before
    return [ident for ident in idents if status.get(ident) not in DONE]


def entry(item, reason=None, closing=False):
    """The entry's text: what became of the item, the reason it was withdrawn with, the report closed when it is,
    and the mark of the item's status."""
    said = NEWS[item.status] % ((label(item), reason) if item.status == "withdrawn" else (label(item),))
    return "\n\n".join([said] + ([CLOSING] if closing else []) + [STATUS_MARK % (item.status, item.ident)])


def tell(root, item, before, command, reason=None):
    """Each report the item refers to given an entry on the item's move from `before`, and closed when the item was
    the last it waited on; a report whose host cannot be reached named on stderr."""
    if item.status not in NEWS:
        return
    for url in item.reports:
        try:
            _, comments, state = request_gh.view(root, url, command)
            last = (item.status in DONE and state != "CLOSED"
                    and len(waiting(root, referred(comments), item, before)) == 1)
            request_gh.comment(root, url, entry(item, reason, last), command)
            if last:
                request_gh.close(root, url, command)
        except Refused as refused:
            print("%s: warning: the report %s was not told that %s is %s: %s" % (
                command, url, label(item), item.status, refused), file=sys.stderr)
