"""The page of an artifact (capability pages, i1536): `opened(root, name)` gives what it holds, the artifact name asked
for, its kind, title, status and whole text, a link for each artifact its text names or, an item's, each requirement it
holds and each Python file its commits changed, and apart from them a link back for each other artifact that names it (i1539), with its HTML; what it shows of
Python files is spec_page_code's (i1538), the page of a capability spec_page_capability's (i1556), of an epic spec_page_epic's (i1575), of a batch spec_page_batch's (i1625),
what stands below the line of a requirement spec_page_requirement's (i1557); the HTML around it is spec_page_shell's. Any other text is Markdown, rendered as far as the shop's
files use it: frontmatter as a table, headings, paragraphs, lists, tables, quoted lines, fenced and inline code, and bold; whatever else it holds is shown as it is written,
every character of it escaped, so that a file's own HTML is read and never run. An item's page has no HTML here: the front end draws it from its data (spec_page_artifact_data, i1859)."""
import html
import re
from dataclasses import dataclass, field
from itertools import groupby

import spec_mention_lists
import spec_page_batch
import spec_page_capability
import spec_page_code
import spec_page_epic
import spec_page_header
import spec_page_notes
import spec_page_requirement
from plumbing.shop_refused import Refused
from spec_page_names import Names, plural
from spec_page_shell import HOME, WORKS, address, anchor, around, box_of, shell, whole  # noqa: F401  (address: tests')
from spec_pages import candidates, held
from spec_requirement_history import APPLIED

FENCE = re.compile(r"^(`{3,})(.*)$")
HEAD = re.compile(r"^(#{1,6}) +(.*)$")
BULLET = re.compile(r"^(?:[-*]|\d+[.)]) +")
RULE = re.compile(r"^\|[ :|-]+$")
INLINE = re.compile(r"(?P<tick>`+)(?P<code>.+?)(?P=tick)(?!`)|\*\*(?P<bold>.+?)\*\*", re.DOTALL)


@dataclass
class Page:
    name: str       # the artifact name it was opened by
    artifact: object
    links: list = field(default_factory=list)
    html: str = ""
    back: list = field(default_factory=list)        # the other artifacts that name it, a link back for each
    told: dict = field(default_factory=dict)        # what a capability's page or an epic's says of it besides

    def as_dict(self):
        a = self.artifact
        return {"name": self.name, "opens": a.name, "kind": a.kind, "title": a.title, "status": a.status,
                "text": a.text, "home": HOME, "work": WORKS, "search_box": box_of(), "links": self.links,
                "links_back": [{"for": b.name, "kind": b.kind, "title": b.shown} for b in self.back], **self.told}


class Writer:
    """The HTML of one page's text, each link it writes noted in the page's `links`, once for each mention."""

    def __init__(self, shop, page):
        self.shop, self.page = shop, page
        self.statements = self.requirement = None   # of a capability's page (spec_page_capability): the job statements of
        self.around = around                        # the product, and the requirement being written
        self.later = ""         # of an item's note being written: the notes after it (spec_page_notes)

    def link(self, mention, artifact, shown=None, at=None, **marks):
        """The link for `mention`, read as `shown` where the text writes it shorter, with the passage it `marks`; `at`,
        the name whose address it is, where that is not the artifact's own."""
        entry = {"for": " ".join(mention.split()), "opens": artifact.name, **spec_page_header.titled(artifact), **marks}
        if entry not in self.page.links:
            self.page.links.append(entry)
        return anchor(at or artifact.name, shown or mention)

    def holds(self, requirement, shown):
        """The HTML `shown` of an item's own line of `requirement`, `[r<n>] ...`, its id a link."""
        ident = requirement.partition("#")[2]
        for _, _, found in self.shop.mentions(requirement):
            shown = shown.replace("[%s]" % ident, "[%s]" % self.link(requirement, found, ident), 1)
        return shown

    @staticmethod
    def headings(lines):
        """[(the index of a line, its level)] of the headings of a Markdown text, none of them in a fence."""
        out, fence = [], None
        for at, line in enumerate(lines):
            found = FENCE.match(line)
            if fence:
                fence = None if line.startswith(fence) and not line.strip("` ") else fence
            elif found:
                fence = found.group(1)
            elif HEAD.match(line):
                out.append((at, len(HEAD.match(line).group(1))))
        return out

    def said(self, text, alone=False):
        """`text` escaped, each mention of another artifact a link."""
        out, at = [], 0
        for start, end, found in self.shop.mentions(text, alone, self.later):
            if found.name != self.page.artifact.name:
                inside = start == end       # a number inside a range, which no word writes (spec_mention_lists)
                out += [html.escape(text[at:start]), ", " * inside + self.link(
                    text[start:end] or found.name, found, spec_mention_lists.shown(found) if inside else None)]
                at = end
        return "".join(out) + html.escape(text[at:])

    def inline(self, text):
        out, at = [], 0
        for m in INLINE.finditer(text):
            out.append(self.said(text[at:m.start()]))
            out.append("<code>%s</code>" % self.said(m.group("code")) if m.group("tick")
                       else "<strong>%s</strong>" % self.inline(m.group("bold")))
            at = m.end()
        return "".join(out) + self.said(text[at:])

    def fields(self, head):
        """The frontmatter as a table, a line each, as the file has it."""
        rows = []
        for line in head:
            key, colon, value = line.partition(":")
            if not colon or line[:1] in " \t-":
                key, value = "", line
            if value.strip() == "[]" and self.page.artifact.kind == "capability":
                value = "none"
            rows.append("<tr><th>%s</th><td>%s</td></tr>" % (
                html.escape(key), whole(self.said(value.strip(), key == "capability"), key == "status")))
        return '<table class="fields">\n%s\n</table>' % "\n".join(rows)

    def blocks(self, lines, held=None):
        """The HTML of the lines of a Markdown text; `held`, the requirement each line of an item's own writes."""
        out, at = [], 0
        while at < len(lines):
            line = lines[at]
            kind = starts(lines, at)
            if not line.strip():
                at += 1
            elif kind == "fence":
                mark, end = FENCE.match(line).group(1), at + 1
                while end < len(lines) and not (lines[end].startswith(mark) and not lines[end].strip("` ")):
                    end += 1
                out.append("<pre>%s</pre>" % self.said("\n".join(lines[at + 1:end])))
                at = end + 1
            elif kind == "head":
                mark, text = HEAD.match(line).groups()
                shown = self.inline(text) if not self.shop.mentions(text, True) else self.said(text, True)
                out.append("<h%d>%s</h%d>" % (len(mark), self.holds(held[at], shown) if at in (held or {}) else shown, len(mark)))
                at += 1
            elif kind == "table":
                end = run(lines, at, lambda x: x.startswith("|"))
                rows = [cells(row) for row in lines[at:end]]
                out.append("<table>\n%s\n</table>" % "\n".join(
                    "<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, whole(self.inline(c)), tag) for c in row)
                    for tag, row in [("th", rows[0])] + [("td", r) for r in rows[2:]]))
                at = end
            elif kind == "quoted":
                end = run(lines, at, lambda x: x.startswith(">"))
                out.append("<blockquote>%s</blockquote>" % self.blocks([x[1:].removeprefix(" ") for x in lines[at:end]]))
                at = end
            elif kind == "list":
                at, shown = self.list(lines, at, held or {})
                out.append(shown)
            else:
                end = at + 1
                while end < len(lines) and lines[end].strip() and starts(lines, end) is None:
                    end += 1
                out.append(spec_page_capability.serving(self, lines[at:end]) if self.statements is not None else
                           "<p>%s</p>" % self.inline("\n".join(lines[at:end])))
                at = end
        return "\n".join(out)

    def list(self, lines, at, held):
        """(the line after the list that starts at `at`, its HTML), each entry with the indented lines under it."""
        tag, entries = "ol" if lines[at][0].isdigit() else "ul", []
        while at < len(lines) and starts(lines, at) == "list" and (lines[at][0].isdigit() == (tag == "ol")):
            mark = len(BULLET.match(lines[at]).group())
            number = ' value="%s"' % re.match(r"\d+", lines[at]).group() if tag == "ol" else ""
            requirement = held.get(at)
            entry, at = [lines[at][mark:]], at + 1
            while at < len(lines) and (lines[at][:1] in " \t" or lines[at] and starts(lines, at) is None and lines[at - 1]):
                entry.append(lines[at].lstrip() if len(lines[at]) - len(lines[at].lstrip()) <= mark else lines[at][mark:])
                at += 1
            shown = self.blocks(entry)
            if shown.count("<p>") == 1 and shown.startswith("<p>"):
                shown = shown.replace("<p>", "", 1).replace("</p>", "", 1)
            shown = self.holds(requirement, shown) if requirement else shown
            entries.append("<li%s>%s</li>" % (number, shown))
            after = run(lines, at, lambda x: not x.strip())
            if after < len(lines) and starts(lines, after) == "list":       # a blank line between two entries
                at = after
        return at, "<%s>\n%s\n</%s>" % (tag, "\n".join(entries), tag)


def run(lines, at, held):
    """The first line from `at` on that `held` does not hold of."""
    while at < len(lines) and held(lines[at]):
        at += 1
    return at


def starts(lines, at):
    """The block other than a paragraph that starts at the line `at`, or None."""
    line = lines[at]
    if FENCE.match(line):
        return "fence"
    if HEAD.match(line):
        return "head"
    if line.startswith(">"):
        return "quoted"
    if BULLET.match(line):
        return "list"
    if line.startswith("|") and at + 1 < len(lines) and RULE.match(lines[at + 1]):
        return "table"
    return None


def cells(row):
    """The cells of a table's row; a `\\|` is a `|` of its cell."""
    inner = re.sub(r"(?<!\\)\|\s*$", "", row.strip()[1:])
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", inner)]


def split(text):
    """(the lines of the frontmatter, the lines of the body) of a file's text."""
    end = text.find("\n---", 4) if text.startswith("---\n") else -1
    if end < 0:
        return [], text.splitlines()
    return text[4:end].splitlines(), text[end + 4:].splitlines()


def parts(artifact):
    """(the lines of the frontmatter, those of the body without the title, whether the body held the title and what it
    holds by line) of an artifact's text: the title is the page's own heading."""
    head, body = split(artifact.text)
    first = run(body, 0, lambda x: not x.strip())
    titled = body[first:first + 1] == ["# " + artifact.title]
    if titled:
        del body[first]
    return head, body, titled, held(body) if artifact.kind == "item" and artifact.status in APPLIED else {}


class Noting:
    """In place of the shop, for a Writer: identifies nothing, and notes the candidates of each text it is given."""

    def __init__(self):
        self.noted = []

    def mentions(self, text, alone=False, later=""):
        found = candidates(text, alone, later)
        self.noted += [found] if found else []
        return []


def noted(artifact):
    """The candidates of each piece of an artifact's text that its page would link, for spec_page_names."""
    noting, (head, body, titled, holds) = Noting(), parts(artifact)
    writer = Writer(noting, Page(artifact.name, artifact))
    writer.fields(head)
    writer.inline(artifact.title if titled else "")
    spec_page_notes.read(writer, body, holds)
    return noting.noted


def reading(root):
    """The shop of `root` and what names what in it, read once for every page opened with it."""
    return Names(root, noted)


def back(artifacts):
    """The HTML of a page's links back, by kind, each with the artifact's title."""
    out = ['<section class="back">', "<h2>Named by</h2>"]
    for kind, some in groupby(artifacts, key=lambda a: a.kind):
        out.append("<h3>%s</h3>\n<ul>" % html.escape(plural(kind)))
        out += ["<li>%s%s</li>" % (anchor(a.name, a.name), " " + html.escape(a.shown) if a.shown != a.name else "")
                for a in some]
        out.append("</ul>")
    return "\n".join([*out, "</section>"])


def opened(root, name, names=None):
    """The page of the artifact the artifact name `name` identifies in the context of `root`; refused, naming the
    artifact name, when it identifies none. `names`, the `reading` of `root` kept from one page to the next."""
    names = names or reading(root)
    shop = names.shop()
    artifact = shop.find(name)
    if artifact is None:
        raise Refused("{names} is the name of no artifact this shop holds", reason="no artifact of that name",
                      names=["artifact name:%s" % name])
    writer = Writer(shop, made := Page(name, artifact, back=names.back(artifact)))
    python = artifact.kind == spec_page_code.FILE
    head, body, _, holds = ([], [], False, {}) if python else parts(artifact)
    out = ['<header><p class="kind">%s <strong>%s</strong>%s</p>' % (
        html.escape(artifact.kind), html.escape(name),
        ' <span class="status">%s</span>' % html.escape(artifact.status) if artifact.status else "")]
    out.append("<h1>%s</h1>" % writer.inline(artifact.title))
    out += [*spec_page_header.under_title(writer), "</header>"]
    if artifact.kind in ("capability", "epic", "batch"):
        shown = {"epic": spec_page_epic, "batch": spec_page_batch}.get(artifact.kind, spec_page_capability).main(writer, head, body)
    else:
        out += [writer.fields(head)] if head else []
        shown = spec_page_code.code(writer) if python else spec_page_notes.read(writer, body, holds)
    if artifact.kind == "item":     # its links and what is told of it alone: the front end draws its page (i1859)
        spec_page_code.changed(writer, [artifact], "its")
        return made
    out.append("<main>\n%s\n</main>" % shown)
    out += spec_page_requirement.below(writer, name)
    out += [back(below)] if (below := spec_page_epic.unlisted(made)) else []
    made.html = shell("%s: %s" % (artifact.name, artifact.title), "\n".join(out), shop=shop)
    return made
