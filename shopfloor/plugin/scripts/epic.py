"""An epic (capability epics, b1208, decision 0185): a goal with a finish that the person states, kept as
`.shop/epics/<n>.md` and named `epic-<n>`, with its title, its goal in the person's words, the quotes it rests on and
the items in it. It is `draft` when opened, `started` once the person starts it, and `closed` when its goal is met or
given up; an item is in at most one epic, and joins one that is not closed. Each change is committed alone, as an
item's is. The file reads back as it was written (`parse(render(e), rel) == e`)."""
import re
from dataclasses import dataclass, field
from pathlib import Path

import backlog_items
import conversation_quote
from plumbing import layout, shop_files
from plumbing.shop_files import Refused

STATUSES = ("draft", "started", "closed")


@dataclass
class Epic:
    name: str
    ident: str
    status: str
    title: str
    goal: str
    quotes: list = field(default_factory=list)
    items: list = field(default_factory=list)
    rank: int | None = None     # the place the person gives it among the epics that are not closed, 1 the first


def is_epic(name):
    return re.fullmatch(r"epic-[1-9]\d*", str(name)) is not None


def number(name):
    return int(name.split("-", 1)[1])


def shown(root):
    """The epics folder of the context of `root`, as text from its context folder."""
    lay = layout.of(root)
    return lay.relative(lay.epics)


def rel_of(root, name):
    lay = layout.of(root)
    return lay.relative(lay.epics / ("%d.md" % number(name)))


def names(root):
    """The `epic-<n>` of each file of the epics folder, by number; a `.md` file named otherwise is refused."""
    found = []
    for path in layout.of(root).epics.glob("*.md"):
        if not re.fullmatch(r"[1-9]\d*", path.stem):
            raise Refused("%s: the file name is not <n>.md" % layout.of(root).relative(path))
        found.append("epic-%s" % path.stem)
    return sorted(found, key=number)


def epics(root):
    return [find(root, name) for name in names(root)]


def find(root, name):
    """The epic `name`; refused, naming it, when it has no file."""
    if not is_epic(name) or not (Path(root) / rel_of(root, name)).is_file():
        raise Refused("there is no epic %s in %s/" % (name, shown(root)), names=["epic:%s" % name])
    rel = rel_of(root, name)
    found = parse(shop_files.read(Path(root) / rel, root), rel)
    if found.name != name:
        raise Refused("%s: id %s does not end in %s" % (rel, found.ident, name))
    return found


def label(found):
    return '%s "%s"' % (found.name, found.title)


def render(found):
    """The file's text, byte-stable: the frontmatter, the title as its heading and the goal under `## Goal`."""
    head = ["id: %s" % found.ident, "kind: epic", "status: %s" % found.status,
            "quotes: [%s]" % ", ".join(found.quotes), "items: [%s]" % ", ".join(found.items)]
    head += [] if found.rank is None else ["rank: %d" % found.rank]
    return "---\n%s\n---\n\n# %s\n\n## Goal\n\n%s\n" % ("\n".join(head), found.title, found.goal)


def _list(data, key, rel, valid, form):
    value = data.get(key) or []
    if not isinstance(value, list) or not all(isinstance(v, str) and valid(v) for v in value):
        raise Refused("%s: %s %r is not a list of %s" % (rel, key, value, form))
    return list(value)


def parse(text, rel):
    """The epic of a file's text; any other shape is refused as `<rel>: <field> ...`."""
    data, body = shop_files.frontmatter(text)
    ident = data.get("id")
    if not isinstance(ident, str) or not re.fullmatch(r"epic/.+/epic-[1-9]\d*", ident):
        raise Refused("%s: id %r is not epic/<context path>/epic-<n>" % (rel, ident))
    if data.get("kind") != "epic":
        raise Refused("%s: kind %r is not epic" % (rel, data.get("kind")))
    if data.get("status") not in STATUSES:
        raise Refused("%s: status %r is not one of %s" % (rel, data.get("status"), ", ".join(STATUSES)))
    quotes = _list(data, "quotes", rel, conversation_quote.is_quote, "quote-<n>")
    items = _list(data, "items", rel, backlog_items.is_item, "i<n> or b<n>")
    rank = data.get("rank")
    if rank is not None and not re.fullmatch(r"[1-9]\d*", str(rank)):
        raise Refused("%s: rank %r is not a number from 1" % (rel, rank))
    found = re.fullmatch(r"# (.+)\n\n## Goal\n\n(.+)\n", body, re.DOTALL)
    if found is None or "\n" in found.group(1):
        raise Refused("%s: body: the title as # heading, then ## Goal and the goal" % rel)
    return Epic(ident.rsplit("/", 1)[1], ident, data["status"], found.group(1), found.group(2), quotes, items,
                None if rank is None else int(rank))


def _put(root, found, message, others=()):
    """The epic, and each of `others` with it, written and committed in one commit."""
    changed = [found, *others]

    def write():
        for each in changed:
            target = Path(root) / rel_of(root, each.name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(each), encoding="utf-8")
    shop_files.committed(root, [rel_of(root, each.name) for each in changed], message, write)
    return found


def open_epic(root, title, goal, quotes=()):
    """`work epic open "<title>" --goal "<goal>" --quote quote-<n>`: a draft epic with its title, its goal and the
    quotes it rests on, each named quote-<n>; refused naming the title or the goal when it is missing."""
    if not (title or "").strip():
        raise Refused("an epic needs a title: give it as `work epic open \"<title>\"`", names=["parameter:title"])
    if not (goal or "").strip():
        raise Refused("an epic needs a goal: give it in the person's words with {names}", names=["parameter:goal"])
    title = backlog_items.one_line(title, "title")
    for quote in quotes:
        if not conversation_quote.is_quote(quote):
            raise Refused("quote %r is not quote-<n>" % quote, names=["quote:%s" % quote])
    name = "epic-%d" % (max(map(number, names(root)), default=0) + 1)
    found = Epic(name, "epic/%s/%s" % (shop_files.context_path(root), name), "draft", title, goal.strip(),
                 list(dict.fromkeys(quotes)))
    return _put(root, found, "epic: %s opened" % label(found))


def start(root, name):
    """`work epic start epic-<n>`: the person's go-ahead, a draft epic started."""
    found = find(root, name)
    if found.status != "draft":
        raise Refused("%s is %s, not draft: only a draft epic is started" % (name, found.status),
                      names=["epic:%s" % name])
    found.status = "started"
    return _put(root, found, "epic: %s started" % name)


def close(root, name):
    """`work epic close epic-<n>`: an epic that is not closed closed, its goal met or given up."""
    found = find(root, name)
    if found.status == "closed":
        raise Refused("%s is closed already" % name, names=["epic:%s" % name])
    found.status = "closed"
    return _put(root, found, "epic: %s closed" % name)


def rank(root, name, place):
    """`work epic rank epic-<n> <rank>`: the person's place for an epic that is not closed among the epics that are not
    closed, 1 the first; when another holds that place, it and each after it move one place on, in the same commit."""
    found = find(root, name)
    if found.status == "closed":
        raise Refused("%s is closed: only a draft or started epic is ranked" % name, names=["epic:%s" % name])
    if not re.fullmatch(r"[1-9]\d*", str(place)):
        raise Refused("rank %r is not a number from 1" % place, names=["parameter:rank"])
    found.rank = place = int(place)
    others = [e for e in epics(root) if e.name != name and e.status != "closed" and e.rank is not None]
    moved = [e for e in others if e.rank >= place] if any(e.rank == place for e in others) else []
    for each in moved:
        each.rank += 1
    return _put(root, found, "epic: %s ranked %d" % (name, place), moved)


def holding(root, item):
    """The epic that holds the item, or None."""
    return next((e for e in epics(root) if item in e.items), None)


def join(root, item, name):
    """`work epic join b<n> --to epic-<n>`: the item, in no epic yet, put into an epic that is not closed."""
    found = find(root, name)
    if found.status == "closed":
        raise Refused("%s is closed: an item joins a draft or started epic" % name, names=["epic:%s" % name])
    backlog_items.find(root, item)
    other = holding(root, item)
    if other is not None:
        raise Refused("%s is in %s already: remove it from %s before it joins %s" % (
            item, other.name, other.name, name), names=["epic:%s" % name, "epic:%s" % other.name])
    found.items.append(item)
    return _put(root, found, "epic: %s joins %s" % (item, name))


def remove(root, item, name):
    """`work epic remove b<n> --from epic-<n>`: an item the epic holds taken back out of it."""
    found = find(root, name)
    if item not in found.items:
        raise Refused("%s is not in %s" % (item, name), names=["item:%s" % item])
    found.items.remove(item)
    return _put(root, found, "epic: %s removed from %s" % (item, name))


def by_number(item):
    return backlog_items.number(item.name)


def ordered(items, key=by_number):
    """The items in dependency order: each after every item of the list it depends on; of the items whose prerequisites
    are all placed, the first by `key` (by number) goes next. When a cycle leaves none ready, the first left by `key`."""
    held = {i.name for i in items}
    left, out, done = sorted(items, key=key), [], set()
    while left:
        ready = [i for i in left if all(d in done or d not in held for d in i.depends_on)]
        item = ready[0] if ready else left[0]
        left.remove(item)
        done.add(item.name)
        out.append(item)
    return out


def show(root, name):
    """(the epic, its items in dependency order), `work epic show epic-<n>`."""
    found = find(root, name)
    return found, ordered([backlog_items.find(root, item) for item in found.items])
