"""The 0.89.0 upgrade step "links of items" (i1863, upgrades r88, r89, r94-r97): the header of each item of the backlog
given its links to the quotes (`quotes:`) and the design-decisions (`decisions:`) its `## Notes` name, each once,
after those it holds already, and nothing else of the file changed. A note names

- a quote by `quote-<n>`, or its whole id;
- a design-decision by `design-decision/<short name>`, or its whole id, or by its number, `decision 0001`,
  `decisions 0001, 0002 and 0004` and the range `decisions 0001-0004`.

Only one the context holds is taken, and none of another context: one named by a whole id of another context, or after
the name of another context of the shop or of an adapter spec, or the word adapter (`messaging quote-11`, `adapter
decisions 0001-0003`). In a list after such a name (`messaging quote-13, quote-14`) each next one is the other
context's while that context holds it. An item that does not read is left as it is and named."""
import re
from pathlib import Path

import backlog_header
import backlog_items
import conversation_quote
import model_parse
from plumbing import layout, shop_files, shop_layout

from upgrades.migrate_upgrade_ids import Changes, context_path

NAME = "links of items"
WHAT = ("give each item's header its links to the quotes and the design-decisions its notes name, each once and only "
        "those this context holds, the notes unchanged")
PREFIX = "design-decision/"
NUMBER = r"\d{4}(?!\w)"
MENTION = re.compile(
    r"(?<![\w/-])(?:(?:quote/(?P<quote_of>[\w./-]+)/)?(?P<quote>quote-[1-9]\d*)(?![\w-])"
    r"|design-decision/(?P<decision_of>(?:[\w.-]+/)*)(?P<short>[\w-]+(?:\.[\w-]+)*)"
    r"|(?:design-)?decisions?\s+(?P<numbers>%s(?:(?:,\s*and\s+|,\s*|\s+and\s+|-|/)%s)*))" % (NUMBER, NUMBER),
    re.IGNORECASE)
LISTED = re.compile(r",\s*(?:and\s+)?|\s+and\s+")     # between two of one list
# {the field: the keys backlog_items' render writes after it}
AFTER = {"decisions": ("reports", "capability", "go_ahead", "serves", "plain_title", "benefit")}
AFTER["quotes"] = ("decisions", *AFTER["decisions"])


class Held:
    """The quotes and the design-decisions a context holds: `quotes`, their ids; `shorts`, the decisions' short
    names; `numbers`, {number: short name} of each number one decision alone has."""

    def __init__(self, root):
        self.quotes = set(conversation_quote.names(root))
        found = {}
        for path in model_parse.decision_files(root):
            ident = shop_files.frontmatter(shop_files.read(path, root))[0].get("id")
            if isinstance(ident, str):
                found.setdefault(path.name.split("-", 1)[0], []).append(ident.rsplit("/", 1)[-1])
        self.shorts = {short for shorts in found.values() for short in shorts}
        self.numbers = {number: shorts[0] for number, shorts in found.items() if len(shorts) == 1}

    def of(self, mention):
        """The ids of the links a mention gives, of those held."""
        if mention["quote"]:
            return [i for i in [mention["quote"].lower()] if i in self.quotes]
        if mention["short"]:
            return [PREFIX + i for i in [mention["short"]] if i in self.shorts]
        return [PREFIX + self.numbers[n] for n in numbers(mention["numbers"]) if n in self.numbers]


def numbers(text):
    """The decision numbers a list names, a range `0001-0004` each of its numbers."""
    out = []
    for first, last in re.findall(r"(\d{4})(?:-(\d{4}))?", text):
        out += ["%04d" % n for n in range(int(first), int(last or first) + 1)]
    return out


def others(root):
    """{name: the folders of the contexts a note means by it}: each other context the shop lists, each adapter spec
    of this one, and `adapter`, any of these."""
    here, top = Path(root).resolve(), layout.top_level(root)
    named = shop_layout.listed(top) if top is not None else {}
    out = {name.lower(): [folder] for name, folder in named.items() if folder.resolve() != here}
    adapters = [spec.folder for spec in layout.located(root).adapter_specs()]
    out.update({folder.name.lower(): [folder] for folder in adapters})
    out["adapter"] = adapters
    return out


class Notes:
    """What the notes of a context's items name of what the context holds."""

    def __init__(self, root):
        self.context, self.held, self.others = context_path(root), Held(root), others(root)
        names = "|".join(re.escape(name) for name in sorted(self.others, key=len, reverse=True))
        self.other = re.compile(r"(?<![\w-])(%s)(?:['’]s)?\s+$" % names, re.IGNORECASE)
        self.theirs = {}     # {folder: Held} of the other contexts, each read when a list first asks for it

    def held_by(self, folders, mention):
        for folder in folders:
            if folder not in self.theirs:
                self.theirs[folder] = Held(folder)
        return any(self.theirs[folder].of(mention) for folder in folders)

    def links(self, text):
        """The ids the text names, in its order: quotes and design-decisions of this context."""
        out, end, listed = [], 0, None     # listed: the folders of the other context the list so far is of
        for mention in MENTION.finditer(text):
            before = self.other.search(text, end, mention.start())
            if before:
                listed = self.others[before.group(1).lower()]
            elif not (listed and LISTED.fullmatch(text, end, mention.start()) and self.held_by(listed, mention)):
                listed = None
            whole = (mention["quote_of"] or mention["decision_of"] or "").strip("/")
            if not before and listed is None and whole in ("", self.context):
                out += self.held.of(mention)
            end = mention.end()
        return list(dict.fromkeys(out))


def headed(text, item, field):
    """The item's text with the line of `field` (backlog_header's) in its header, in the place `work` writes it."""
    head, rest = text[4:].split("\n---", 1)
    lines, out, dropped = head.split("\n"), [], False
    for line in lines:     # the field's own line, and what a list written over several lines has below it
        dropped = line.startswith(field + ":") or (dropped and line.startswith((" ", "-")))
        if not dropped:
            out.append(line)
    place = next((n for n, line in enumerate(out) if line.partition(":")[0] in AFTER[field]), len(out))
    return "---\n%s\n---%s" % ("\n".join(out[:place] + backlog_header.line(item, field) + out[place:]), rest)


def linked(text, rel, notes):
    """The item's text with its header naming each quote and design-decision its notes name; the same text when it
    names each already."""
    item = backlog_items.parse(text, rel)
    found = notes.links(item.sections.get("Notes") or "")
    for field, held in (("quotes", item.quotes), ("decisions", item.decisions)):
        new = [i for i in found if i.startswith(PREFIX) == (field == "decisions") and i not in held]
        if new:
            setattr(item, field, (*held, *new))
            text = headed(text, item, field)
    return text


def plan(root):
    root, changes = Path(root), Changes()
    changes.notes, notes = [], Notes(root)
    for path in sorted(layout.located(root).backlog.glob("*.md")):
        rel = path.relative_to(root).as_posix()
        try:
            text = shop_files.read(path, root)
            new = linked(text, rel, notes)
        except shop_files.Refused as why:
            changes.notes.append("%s: an item is left as it is: %s" % (NAME, why))
            continue
        if new != text:
            changes.texts[rel] = new
    return changes
