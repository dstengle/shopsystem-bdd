"""The 0.89.0 upgrade step "origins of items" (i1880, upgrades r98-r103): the header of each item of the backlog given
its `origin:`, the one thing it came from, and nothing but its header changed. An item that has one keeps it. Else it is

- the item it derives from (`derives_from:`, which goes), one that exists (one that is gone is no item, and is named);
- else the first context request it was taken in from;
- else the one quote its opening note, the first line of its `## Notes`, names; with none or several, the one review
  finding (`batch-9/f1`, `batch-9 review f1, f2`, `f1 of batch-9`); with no finding either, the one batch.

A quote, a finding or a batch is taken only when this context holds it, and none named after another context
(`messaging batch-9`). An item of the product (`provenance: product`) gets none from its note, and stays the product's.
`provenance:` goes from an item with an origin, which says it (backlog_provenance); in one with none `own` is written
`not-known` and `peer` `other-bounded-context`. An item that does not read is left as it is and named."""
import re
from pathlib import Path

import backlog_header
import backlog_items
import backlog_origin
import backlog_provenance
from plumbing import layout, shop_files

from upgrades.migrate_upgrade_ids import Changes
from upgrades.migrate_upgrade_links import LISTED, Notes

NAME = "origins of items"
WHAT = ("give each item's header its origin (the item it derives from, the request it was taken in from, or the one quote, "
        "review finding or batch its first note names) and take out the provenance the origin says, the notes unchanged")
FINDINGS = r"f[1-9]\d*(?:(?:,\s*(?:and\s+)?|\s+and\s+)f[1-9]\d*)*(?!\w)"
MENTION = re.compile(r"(?<![\w/-])(?:(?P<before>%s)\s+of\s+)?(?P<batch>%s)(?![\w-])"
                     r"(?:(?:/|(?:['’]s)?\s+(?:review\s+)?(?:findings?\s+)?)(?P<after>%s))?"
                     % (FINDINGS, backlog_header.BATCH, FINDINGS))


class Origins:
    """What the opening notes of a context's items name of what the context holds."""

    def __init__(self, root):
        self.root, self.notes, self.items, self.found = root, Notes(root), set(), {}

    def held(self, name):
        """Whether the context holds the review finding or the batch `name`."""
        if name not in self.found:
            try:
                self.found[name] = bool(backlog_origin.reference(self.root, name))
            except shop_files.Refused:
                self.found[name] = False
        return self.found[name]

    def reviewed(self, text):
        """(the review findings, the batches) the text names, each once, of those held."""
        findings, batches, end, theirs = [], [], 0, False     # theirs: the list so far is another context's
        for mention in MENTION.finditer(text):
            theirs = bool(self.notes.other.search(text, end, mention.start())) or \
                (theirs and bool(LISTED.fullmatch(text, end, mention.start())))
            end = mention.end()
            if not theirs:
                batches.append(mention["batch"])
                said = "%s %s" % (mention["before"] or "", mention["after"] or "")
                findings += ["%s/%s" % (mention["batch"], f) for f in re.findall(r"f\d+", said)]
        return [[n for n in dict.fromkeys(names) if self.held(n)] for names in (findings, batches)]

    def noted(self, item):
        """The origin the item's opening note says, or None."""
        opening = (item.sections.get("Notes") or "").strip().partition("\n")[0]
        quotes = [n for n in self.notes.links(opening) if re.fullmatch(backlog_header.QUOTE, n)]
        findings, batches = self.reviewed(opening)
        for names in (quotes, findings):
            if len(names) == 1:
                return names[0]
        return batches[0] if len(batches) == 1 and not findings else None

    def of(self, item, derived):
        """The origin of an item whose header gives none, or None, `derived` the items it derives from."""
        there = [n for n in derived if n in self.items and n != item.name]
        if there:
            return there[0]
        if item.requests:
            return item.requests[0]
        return self.noted(item) if item.provenance != "product" else None


def headed(text, origin, provenance):
    """The item's text with `origin` in its header, or with `provenance` when it has none, and no `derives_from:`; every
    other line as it was."""
    head, rest = text[4:].split("\n---", 1)
    fields = []     # [key, its lines], a list written over several lines with its field
    for line in head.split("\n"):
        if fields and line.startswith((" ", "-")):
            fields[-1][1].append(line)
        else:
            fields.append([line.partition(":")[0], [line]])
    kept = [f for f in fields if f[0] not in (backlog_header.DERIVES, *(("provenance",) if origin else ()))]
    if origin is None:
        kept = [[k, ["provenance: %s" % provenance]] if k == "provenance" else [k, lines] for k, lines in kept]
    elif not any(k == "origin" and lines != ["origin:"] for k, lines in kept):
        kept = [f for f in kept if f[0] != "origin"]
        after = [n for n, (k, _) in enumerate(kept, 1) if k == "depends_on"] or [len(kept)]
        kept.insert(after[0], ["origin", ["origin: %s" % origin]])     # where `work` writes it
    return "---\n%s\n---%s" % ("\n".join(line for _, lines in kept for line in lines), rest)


def upgraded(text, rel, origins):
    """(the item's text with its origin, what a session is told of it or None)."""
    item, data = backlog_items.parse(text, rel), shop_files.frontmatter(text)[0]
    derived = backlog_header.derived(data, rel)
    origin = data.get("origin") or origins.of(item, derived)
    said = None
    if derived and not origins.items.intersection(derived):
        said = "%s: the item derived from %s, which does not exist, and has %s" % (
            rel, ", ".join(derived), "the origin %s" % origin if origin else "no origin")
    provenance = backlog_provenance.OLDER.get(item.provenance, item.provenance)
    return headed(text, origin, provenance), said


def plan(root):
    root, changes, texts = Path(root), Changes(), {}
    changes.notes, origins = [], Origins(root)
    for path in sorted(layout.located(root).backlog.glob("*.md")):
        origins.items.add(path.stem)
        texts[path.relative_to(root).as_posix()] = path
    for rel, path in texts.items():
        try:
            text = shop_files.read(path, root)
            new, said = upgraded(text, rel, origins)
        except shop_files.Refused as why:
            changes.notes.append("%s: an item is left as it is: %s" % (NAME, why))
            continue
        changes.notes += ["%s: %s" % (NAME, said)] if said else []
        if new != text:
            changes.texts[rel] = new
    return changes
