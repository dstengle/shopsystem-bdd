"""The artifacts of the shop by their artifact names (capability pages, i1536): `Shop(root).find(name)` the one artifact
an artifact name identifies, or None, and `Shop(root).mentions(text)` the artifact mentions a text holds, each with
the artifact it identifies. An artifact is read from its file when it is asked for, as any kind's file is: its
frontmatter, its title, its status and its whole text; nothing is written and nothing is kept.

The names: an item `i<n>` (`b<n>`), `batch-<n>`, a review `batch-<n>/review-<k>` (`review <k> of batch-<n>`, `batch-<n>
review <k>`), `quote-<n>`, `epic-<n>`, `directive-<n>`, `handoff-<n>`, a design-decision `design-decision/<slug>`
(`decision <nnnn>`), a capability by its own name, a requirement `<capability>#r<n>` (`<capability> r<n>`), which for a
retired id is the capability that retires it, and the id of any of them, `<kind>/<context path>/<name>`, of this
context. In a text a capability's bare name is an ordinary word (`items`), so it is a mention only beside the word
capability, in its id, and where the page says it stands alone (`alone`). An item writes the requirements it holds by
their ids alone, `- [r<n>]` under `### <capability>`: `held` gives them by their names (i1539)."""
import re
from dataclasses import dataclass, field

import spec_read
from plumbing import layout, shop_files

N, SLUG = r"[1-9]\d*", r"[a-z0-9]+(?:-[a-z0-9]+)*"
NUMBERED = {"quote": "quotes", "epic": "epics", "directive": "directives", "handoff": "handoffs"}
KINDS = ("item", "batch", "review", *NUMBERED, "design-decision", "capability", "requirement")
SPOKEN = ("quote", "directive")     # titled by their first words
WORDS = 80      # the characters of the first words that title a quote or a directive
NAMES = (("item", r"[ib]%s" % N),
         ("review", r"batch-(?P<batch>%s)(?:/review-| review )(?P<number>%s)" % (N, N)),
         ("review", r"review (?P<number>%s) of batch-(?P<batch>%s)" % (N, N)),
         ("batch", r"batch-(?P<number>%s)" % N),
         *((kind, r"%s-(?P<number>%s)" % (kind, N)) for kind in NUMBERED),
         ("design-decision", r"(?:design-)?[Dd]ecisions? (?P<number>\d{4})"),
         ("design-decision", r"design-decision/(?P<slug>%s)" % SLUG),
         ("requirement", r"(?P<capability>%s)[# ](?P<requirement>r%s)" % (SLUG, N)),
         ("capability", r"(?P<capability>%s)" % SLUG))
ID = r"(?:%s)(?:/[\w.-]*\w){3,}" % "|".join(KINDS)     # <kind>/<context path>/<name>, of this context or another
MENTIONS = [re.compile(r"(?<![\w#-])%s(?![\w#]|-\w)" % form.replace(" ", r"\s+"))
            for kind, form in NAMES if kind not in ("capability", "requirement")]
MENTIONS += [re.compile(r"(?<![\w#-])%s(?:#|\s+)r%s(?![\w#]|-\w)" % (SLUG, N)),
             re.compile(r"\bcapability\s+(?P<said>%s)(?![\w#-])" % SLUG),
             re.compile(r"(?<![\w#-])(?P<said>%s)\s+capability\b" % SLUG)]
IDS = re.compile(r"(?<![\w/#-])%s" % ID)
HELD = re.compile(r"- \[(r%s)\] " % N)


@dataclass
class Artifact:
    name: str       # the one name its page is kept under, however it was named
    kind: str
    title: str
    text: str       # its whole text: its file's, a requirement's its lines of the capability file
    fields: dict = field(default_factory=dict)
    capability: str | None = None       # of a requirement: the capability it is in

    @property
    def status(self):
        return self.fields.get("status") or None


def first_words(body):
    """The first words of a quote or a directive: its first `> ` lines, cut at WORDS characters."""
    said = []
    for line in body.splitlines():
        if line.startswith(">"):
            said.append(line[1:].strip())
        elif said:
            break
    words = " ".join(" ".join(said).split())
    return words if len(words) <= WORDS else words[:WORDS].rstrip() + "…"


def heading(body):
    """The title of a file's body: its first `# ` heading."""
    return next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")), "")


def held(body):
    """{the index of a line: the requirement it writes, `<capability>#r<n>`} of the lines of an item's body: under its
    `## Requirements`, each `- [r<n>]` bullet of a `### <capability>` block, outside a fence."""
    out, inside, capability, fence = {}, False, None, None
    for at, line in enumerate(body):
        if fence:
            fence = None if line.startswith(fence) and not line.strip("` ") else fence
        elif line.startswith("```"):
            fence = re.match("`+", line).group()
        elif re.match("##? ", line):
            inside, capability = line.strip() == "## Requirements", None
        elif line.startswith("### "):
            capability = line[4:].strip() if re.fullmatch(SLUG, line[4:].strip()) else None
        elif inside and capability and (written := HELD.match(line)):
            out[at] = "%s#%s" % (capability, written.group(1))
    return out


class Shop:
    """The artifacts of the context of `root`, each file read once."""

    def __init__(self, root):
        self.root, self.layout = root, layout.of(root)
        self.found, self.decided, self.read = {}, None, {}
        try:
            self.context = shop_files.context_path(self.layout.folder)
        except shop_files.Refused:      # no index file: no id is of this context
            self.context = None

    def find(self, name):
        """The artifact the artifact name `name` identifies, or None."""
        name = " ".join(name.split())
        if name not in self.found:
            self.found[name] = self._find(name)
        return self.found[name]

    def _find(self, name):
        if re.fullmatch(ID, name):
            kind, own = name.split("/", 1)[0], "/%s/" % self.context
            if not name.startswith(kind + own):
                return None
            rest = name[len(kind + own):]
            found = self.find(("design-decision/" if kind == "design-decision" else "") + rest)
            return found if found and found.kind == kind else None
        for kind, form in NAMES:
            given = re.fullmatch(form, name)
            if given:
                return getattr(self, "_" + kind.replace("-", "_"), self._numbered)(kind, name, **given.groupdict())
        return None

    def _artifact(self, name, kind, path):
        if not path.is_file():
            return None
        text = shop_files.read(path, self.layout.folder)
        fields, body = shop_files.frontmatter(text)
        title = first_words(body) if kind in SPOKEN else fields.get("title") if kind == "capability" else \
            heading(body) if kind in ("item", "epic", "design-decision") else name
        return Artifact(name, kind, title or name, text, fields)

    def _numbered(self, kind, name, number):
        return self._artifact(name, kind, getattr(self.layout, NUMBERED[kind]) / ("%s.md" % number))

    def _item(self, kind, name):
        return self._artifact(name, kind, self.layout.backlog / ("%s.md" % name))

    def _batch(self, kind, name, number):
        return self._artifact(name, kind, self.layout.batches / number / "plan.md")

    def _review(self, kind, name, batch, number):
        return self._artifact("batch-%s/review-%s" % (batch, number), kind,
                              self.layout.batches / batch / ("review-%s.md" % number))

    def _design_decision(self, kind, name, number=None, slug=None):
        if self.decided is None:        # each decision file by its number and by the slug of its id
            self.decided = {}
            for path in sorted(self.layout.decisions.glob("[0-9][0-9][0-9][0-9]-*.md")):
                ident = str(shop_files.frontmatter(shop_files.read(path, self.layout.folder))[0].get("id") or "")
                own = ident.rsplit("/", 1)[-1] or path.stem[5:]
                self.decided[own] = self.decided[path.stem[:4]] = (own, path)
        own, path = self.decided.get(number or slug, (None, None))
        return self._artifact("design-decision/%s" % own, kind, path) if own else None

    def _capability(self, kind, name, capability):
        return self._artifact(capability, kind, self.layout.capability(capability))

    def _requirement(self, kind, name, capability, requirement):
        held = self._capability("capability", capability, capability)
        if held is None:
            return None
        if capability not in self.read:
            self.read[capability] = spec_read.capability(self.layout.capability(capability))
        for group in self.read[capability].groups:
            for line in group.requirements:
                if line.id == requirement:
                    return Artifact("%s#%s" % (capability, requirement), kind, group.title,
                                    self._lines(held.text, line.line_no), {}, capability)
        return held if requirement in self.read[capability].retired else None

    @staticmethod
    def _lines(text, at):
        """The lines of a requirement in its capability file, from line `at` to the next requirement or heading."""
        lines = text.splitlines()[at - 1:]
        end = next((n for n, line in enumerate(lines) if n and line.startswith(("- ", "#"))), len(lines))
        return "\n".join(lines[:end]).strip() + "\n"

    def mentions(self, text, alone=False):
        """[(start, end, artifact)] of each artifact mention of `text` that identifies an artifact, in order, the
        longest of those that start at one place; with `alone`, a text that is a capability's name alone is one too.
        An id of another context identifies nothing here, nor does any name in it."""
        if alone and re.fullmatch(SLUG, text.strip()):
            found = self.find(text)
            at = text.index(text.strip())
            return [(at, at + len(text.strip()), found)] if found else []
        spans = [(m.start(), m.end(), self.find(m.group())) for m in IDS.finditer(text)]
        for form in MENTIONS:
            for m in form.finditer(text):
                start, end = m.span("said") if "said" in form.groupindex else m.span()
                found = self.find(text[start:end])
                if found:
                    spans.append((start, end, found))
        out, at = [], 0
        for start, end, found in sorted(spans, key=lambda s: (s[0], -s[1])):
            if start >= at:
                at = end
                out += [(start, end, found)] if found else []
        return out
