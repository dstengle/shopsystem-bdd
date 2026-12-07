"""The release note (capability epics, b1213): `work epic note`, drafted for the next release's CHANGELOG section.
It holds each item delivered since the newest release tag (an item `delivered` now that was not at the tag, or every
delivered item where no tag is reachable): each epic that holds one of them, in rank order, with its status, closed
or not, and its delivered items under it, then the delivered items in no epic. An epic that holds none is left out."""
import json
import re

import backlog_items
import epic
import epic_roadmap
from plumbing import layout
from plumbing.shop_files import Refused, git

STATUS = re.compile(r"^status:\s*(\S+)\s*$", re.MULTILINE)


def newest_tag(root):
    """The newest release tag reachable from HEAD, or None where there is none."""
    try:
        return git(root, "describe", "--tags", "--abbrev=0", "HEAD").strip() or None
    except Refused:
        return None


def status_at(root, since, name):
    """The item's status in its file at `since`; None where the file did not exist then."""
    try:
        text = git(root, "show", "%s:./%s" % (since, backlog_items.rel_of(root, name)))
    except Refused:
        return None
    found = STATUS.search(text)
    return found.group(1) if found else None


def delivered(root, since):
    """The items delivered since `since` (every delivered item where `since` is None), by number."""
    every = [i for i in backlog_items.items(root) if i.status == "delivered"]
    if since is None:
        return every
    lay = layout.of(root)
    folder = lay.relative(lay.backlog)
    changed = set(git(root, "diff", "--name-only", "--relative", since, "--", folder).split())
    return [i for i in every if backlog_items.rel_of(root, i.name) in changed
            and status_at(root, since, i.name) != "delivered"]


def since_of(root, since):
    """The release tag or commit the note starts from: the one given, refused when git knows none, else the newest
    release tag."""
    if since is None:
        return newest_tag(root)
    try:
        git(root, "rev-parse", "--verify", "--quiet", "%s^{commit}" % since)
    except Refused:
        raise Refused("there is no tag or commit %s to draft the release note from" % since,
                      names=["since:%s" % since]) from None
    return since


def note(root, since=None):
    """(the tag or commit it starts from, [(each epic that holds a delivered item, its items)] in rank order, the
    delivered items in no epic)."""
    since = since_of(root, since)
    items = delivered(root, since)
    moved = []
    for found in sorted(epic.epics(root), key=epic_roadmap.by_rank):
        held = [i for i in items if i.name in found.items]
        if held:
            moved.append((found, held))
    in_epics = {i.name for _, held in moved for i in held}
    return since, moved, [i for i in items if i.name not in in_epics]


def _line(item):
    return "- **%s** (%s)." % (item.title, item.name)


def shown(since, moved, loose):
    """The lines of `work epic note`: each epic that moved with its status and its delivered items, then those in no
    epic."""
    whence = "since %s" % since if since else "so far (no release tag)"
    if not moved and not loose:
        return ["No item is delivered %s." % whence]
    out = ["Items delivered %s, each under the epic that holds it:" % whence, ""]
    for found, items in moved:
        out += ["### %s (%s)" % (epic.label(found), found.status), ""] + [_line(i) for i in items] + [""]
    if loose:
        out += ["### In no epic", ""] + [_line(i) for i in loose]
    return out


def as_dict(since, moved, loose):
    def row(i):
        return {"id": i.name, "title": i.title}
    return {"since": since, "epics": [{"id": e.name, "title": e.title, "status": e.status,
                                       "items": [row(i) for i in items]} for e, items in moved],
            "in no epic": [row(i) for i in loose]}


def cmd_note(args):
    drafted = note(args.root, args.since)
    print(json.dumps(as_dict(*drafted)) if args.json else "\n".join(shown(*drafted)).rstrip())
    return 0
