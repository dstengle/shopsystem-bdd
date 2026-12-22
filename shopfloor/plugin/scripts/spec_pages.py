"""The artifacts of the shop by their artifact names (capability pages, i1536): `Shop(root).find(name)` the one artifact
an artifact name identifies, or None, and `Shop(root).mentions(text)` the artifact mentions a text holds, each with
the artifact it identifies. An artifact is read from its file when it is asked for, as any kind's file is: its
frontmatter, its title, its status and its whole text; nothing is written, and what is kept is in memory alone.

The names: an item `i<n>` (`b<n>`), `batch-<n>`, a review `batch-<n>/review-<k>` (`review <k> of batch-<n>`, `batch-<n>
review <k>`), `quote-<n>`, `epic-<n>`, `directive-<n>`, `handoff-<n>`, a design-decision `design-decision/<slug>`
(`decision <nnnn>`), a capability by its own name, a requirement `<capability>#r<n>` (`<capability> r<n>`), which for a
retired id is the retired requirement in its last words (spec_requirement_history, i1557) or, where they are found
nowhere, the capability that retires it, the id of any of them, `<kind>/<context path>/<name>`, of this context, a record
(spec_record_files) and a Python file by its path (spec_code_files, i1538), whose text holds no mention. In a text a
capability's bare name is an ordinary word (`items`), so it is a mention only beside the word capability, in its id,
and where the page says it stands alone (`alone`)."""
import errno
import re
from dataclasses import dataclass, field

import spec_mention_lists
import spec_read
import spec_record_files
import spec_renumbering
import spec_unbuilt
from plumbing import layout, shop_files
from spec_code_files import FILE, Code
from spec_requirement_history import SLUG, History, held, requirement_lines  # noqa: F401  (held: an item's lines)

N = r"[1-9]\d*"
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
             re.compile(r"(?<![\w#-])(?P<said>%s)\s+capability\b" % SLUG),
             re.compile(r"(?<![\w./#~-])(?:(?:[\w.-]+/)+[\w.-]*\w|[\w.-]+\.py)(?![\w/-]|\.\w)")]     # a path
IDS = re.compile(r"(?<![\w/#-])%s" % ID)


@dataclass
class Artifact:
    name: str       # the one name its page is kept under, however it was named
    kind: str
    title: str
    text: str       # its whole text: its file's, a requirement's its lines of the capability file
    fields: dict = field(default_factory=dict)      # its frontmatter; of a requirement: its progress, its jobs
    capability: str | None = None       # of a requirement: the capability it is in

    @property
    def status(self):
        return self.fields.get("status") or None

    @property
    def shown(self):
        """What a page gives it by: an item's plain title where it has one, else its title (i1621)."""
        return self.fields.get("plain_title") or self.title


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


def stamp(path):
    """What tells one state of the file `path` from another; None when there is no such file, as where
    its name is too long for the file system."""
    try:
        at = path.stat()
    except OSError as why:
        if why.errno not in (errno.ENOENT, errno.ENOTDIR, errno.ENAMETOOLONG):
            raise
        return None
    return at.st_mtime_ns, at.st_ctime_ns, at.st_size, at.st_ino


class Shop:
    """The artifacts of the context of `root`, each file read once; `memory`, kept from one Shop to the next, holds what
    was read of each file, which is read again only when it changed."""

    def __init__(self, root, memory=None):
        self.root, self.layout, self.memory = root, layout.of(root), {} if memory is None else memory
        self.found, self.decided, self.records, self.code = {}, None, None, Code(self.layout.folder, self.memory)
        self.history, self.gone = History(self), {}     # gone: {a capability: its retired requirements}
        try:
            self.context = shop_files.context_path(self.layout.folder)
        except shop_files.Refused:      # no index file: no id is of this context
            self.context = None

    def files(self):
        """(the file, the artifact name) of each artifact of the shop that has a file of its own."""
        lay = self.layout
        return [*((p, p.stem) for p in lay.backlog.glob("*.md")),
                *((p, "%s-%s" % (kind, p.stem)) for kind, at in NUMBERED.items() for p in getattr(lay, at).glob("*.md")),
                *((p, "batch-" + p.parent.name) for p in lay.batches.glob("*/plan.md")),
                *((p, "batch-%s/%s" % (p.parent.name, p.stem)) for p in lay.batches.glob("*/review-*.md")),
                *((p, "decision " + p.name[:4]) for p in lay.decisions.glob("*.md")),
                *((p, p.stem) for p in lay.capabilities.glob("*.md"))]

    def every(self):
        """Each artifact of the shop, the requirements of a capability after it, the retired ones last; a file that
        cannot be read is none."""
        for _, name in self.files():
            found = self.readable(name)
            if found:
                yield found
                if found.kind == "capability":
                    yield from self._requirements(found)[0].values()
                    yield from self.retired(found).values()

    def readable(self, name):
        """The artifact `name` identifies, or None, also when its file cannot be read."""
        try:
            return self.find(name)
        except shop_files.Refused:
            return None

    def kept(self, what, path, read):
        """`read()`, what `what` is of the file `path`, kept until the file changes; None when there is no such file."""
        at, kept = stamp(path), self.memory.get((what, path))
        if at is None:
            return None
        if kept is None or kept[0] != at:
            try:
                kept = self.memory[what, path] = (at, read())
            except FileNotFoundError:       # gone since
                return None
        return kept[1]

    def find(self, name):
        """The artifact the artifact name `name` identifies, or None."""
        name = " ".join(name.split())
        if name not in self.found:
            self.found[name] = self._find(name) or spec_record_files.named(self, name)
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
                found = getattr(self, "_" + kind.replace("-", "_"), self._numbered)(kind, name, **given.groupdict())
                return found or self._python(name)
        return self._python(name)

    def _python(self, name):
        """The Python file `name` is the path of, or None; a byte of it that is not UTF-8 is shown as one."""
        own = self.code.named(name)
        path = own and self.code.files()[own]
        return self.kept("artifact", path, lambda: Artifact(
            own, FILE, own, path.read_text(encoding="utf-8", errors="replace"))) if own else None

    def _artifact(self, name, kind, path):
        return self.kept("artifact", path, lambda: self._made(name, kind, path))

    def _made(self, name, kind, path):
        text = shop_files.read(path, self.layout.folder)
        fields, body = shop_files.frontmatter(text)
        title = first_words(body) if kind in SPOKEN else fields.get("title") if kind == "capability" else \
            heading(body) if kind in ("item", "epic", "design-decision", *spec_record_files.KINDS) else name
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

    def reviews(self, batch):
        """The reviews of the batch `batch`, in the order of their numbers."""
        numbers = [path.stem.partition("-")[2] for path in self.layout.batches.glob(
            "%s/review-*.md" % batch.name.partition("-")[2])]
        found = [self.readable("%s/review-%s" % (batch.name, n)) for n in sorted(filter(str.isdigit, numbers), key=int)]
        return [review for review in found if review]

    def _design_decision(self, kind, name, number=None, slug=None):
        if self.decided is None:        # each decision file by its number and by the slug of its id
            decided = {}
            for path in sorted(self.layout.decisions.glob("[0-9][0-9][0-9][0-9]-*.md")):
                ident = self.kept("id", path, lambda at=path: str(       # one that is not UTF-8 is not the others' refusal
                    shop_files.frontmatter(at.read_text(encoding="utf-8", errors="replace"))[0].get("id") or ""))
                own = (ident or "").rsplit("/", 1)[-1] or path.stem[5:]
                decided[own] = decided[path.stem[:4]] = (own, path)
            self.decided = decided
        own, path = self.decided.get(number or slug, (None, None))
        return self._artifact("design-decision/%s" % own, kind, path) if own else None

    def _capability(self, kind, name, capability):
        return self._artifact(capability, kind, self.layout.capability(capability))

    def _requirement(self, kind, name, capability, requirement):
        holder = self._capability("capability", capability, capability)
        if holder is None:
            return None
        live, gone, _ = self._requirements(holder)
        return live.get(requirement) or (self.retired(holder).get(requirement, holder) if requirement in gone else None)

    def retired(self, capability):
        """{id: the requirement} of the requirements the capability `capability` retires whose last words are found."""
        if capability.name not in self.gone:
            ids = [ident for ident in self._requirements(capability)[1] if ident.startswith("r")]
            self.gone[capability.name] = {
                ident: Artifact("%s#%s" % (capability.name, ident), "requirement",
                                title or "%s#%s" % (capability.name, ident), text, {"progress": "retired"},
                                capability.name)
                for ident, (title, text) in self.history.words(capability.name, ids).items()}
        return self.gone[capability.name]

    def requirements(self, capability):
        """{id: the requirement} of the live requirements of the capability `capability`, in its file's order."""
        return self._requirements(capability)[0]

    def serves(self, capability):
        """The jobs the requirements of the capability `capability` serve, each as its `serves:` line names it."""
        return self._requirements(capability)[2]

    def _requirements(self, capability):
        """({id: the requirement}, the retired ids, the jobs they serve) of the capability `capability`."""
        path = self.layout.capability(capability.name)

        def read():
            found = spec_read.capability(path)
            waiting = spec_unbuilt.listed(found.frontmatter)
            return {line.id: Artifact("%s#%s" % (capability.name, line.id), "requirement", titled.title,
                                      requirement_lines(capability.text, line.line_no),
                                      {"progress": "unbuilt" if line.id in waiting else "built",
                                       "serves": titled.serves}, capability.name)
                    for titled in found.groups for line in titled.requirements}, found.retired, [
                        job for titled in found.groups for job in titled.serves]
        return self.kept("requirements", path, read) or ({}, [], [])

    def mentions(self, text, alone=False, later=""):
        """[(start, end, artifact)] of each artifact mention of `text` that identifies an artifact, in order, the
        longest of those that start at one place; with `alone`, a text that is a capability's name alone is one too.
        An id of another context identifies nothing here, nor does any name in it. `later` as `candidates` reads it."""
        return identified(candidates(text, alone, later), self.find)


def candidates(text, alone=False, later=""):
    """[(start, end, name, whether it is an id)] of each place of `text` that is in the form of an artifact mention,
    whatever the shop holds, in order, the longest first of those that start at one place; an old number of
    an item's renumbering is none (spec_renumbering), `later` being the item's notes after `text`."""
    said = text.strip()
    if alone and re.fullmatch(SLUG, said):
        at = text.index(said)
        return [(at, at + len(said), said, False)]
    spans = [(*m.span(), m.group(), True) for m in IDS.finditer(text)] + spec_mention_lists.listed(text)
    for form in MENTIONS:
        for m in form.finditer(text):
            start, end = m.span("said") if "said" in form.groupindex else m.span()
            spans.append((start, end, text[start:end], False))
    old = spec_renumbering.old_numbers(text, later)
    return sorted((s for s in spans if s[0] not in old), key=lambda s: (s[0], -s[1]))


def identified(spans, find):
    """[(start, end, artifact)] of the candidates `spans` whose name `find` finds, none of them in another."""
    out, at = [], 0
    for start, end, name, ident in spans:
        found = find(name) if start >= at else None
        if found or ident and start >= at:
            at = end
            out += [(start, end, found)] if found else []
    return out
