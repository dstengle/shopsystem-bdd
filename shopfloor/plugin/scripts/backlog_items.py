"""One item of the backlog (capability backlog): its file `.shop/backlog/<id>.md` (`i<n>`, or `b<n>` of an item noted before b1097) read and written, its label, and its
commit (workflow simplification plan 2, D2-D4, D16).

The file holds its fields in frontmatter, its title as its one `# ` heading (never quoted in YAML) and optional `## `
sections. An unrated field is written empty and reads as None. A file that is not an item's is refused, naming the
file and the field, by every command that reads it; it is never skipped."""
import re
from dataclasses import dataclass, field
from pathlib import Path

import backlog_header
from backlog_header import ITEM
from plumbing import layout, shop_files
from plumbing.shop_files import LINE_BREAKS, Refused

STATUSES = ("idea", "refined", "shaped", "ready", "in-batch", "delivered", "needs-input", "refused", "withdrawn")
PROVENANCES = ("own", "peer", "product")
RATINGS = {"value": ("low-value", "medium-value", "high-value"),
           "urgency": ("low-urgency", "medium-urgency", "high-urgency"),
           "size": ("small", "medium", "large")}


@dataclass
class Item:
    name: str
    ident: str
    title: str
    status: str
    provenance: str
    value: str | None = None
    urgency: str | None = None
    size: str | None = None
    depends_on: tuple = ()
    sections: dict = field(default_factory=dict)
    requests: tuple = ()    # each request the item was taken in from (plan 3, D10), under `request:`
    asked_by: str | None = None     # that request's asker
    request_lines: dict = field(default_factory=dict)   # {<cap>#r<n>: the request's line number} (b6)
    source: tuple = ()      # what the item was raised from: quotes, requests, decisions; never a record (v_r1)
    origins: tuple = ()     # each item it derives from, as one it was split from (`work split`, b459), under `derives_from:`
    origin: str | None = None   # the id of the one thing it came from (backlog_origin, i1878)
    quotes: tuple = ()      # `quote-<n>` of each quote it refers to (`work link quote`, i1858)
    decisions: tuple = ()   # `design-decision/<short name>` of each it refers to (`work link decision`, i1858)
    reports: tuple = ()     # the issue URL of each report the item refers to (`work link report`, b1094)
    capability: str | None = None   # the capability it belongs to, the part of the product it is for (`work place`)
    plain_title: str | None = None  # a few words the pages show in place of its title (`work describe`, i1621)
    benefit: str | None = None      # one sentence of what it gives the person (`work describe`, i1621)
    go_ahead: str | None = None     # `granted` by `work go-ahead`; None or `withheld`, withheld (i1632, decision 0213)
    serves: str | None = None   # the id of the transaction it is shaped for (i1691, decision 0219)
    rel: str = field(default="", compare=False)     # the path it was read from, as text from its context folder

    @property
    def question(self):
        return self.sections.get("Question")

    @property
    def request(self):
        """The first request it was taken in from, the one its `request_lines` are of, or None."""
        return next(iter(self.requests), None)

    @request.setter
    def request(self, name):
        self.requests = (name,) if name else ()

    @property
    def derives_from(self):
        """The first item it derives from, or None."""
        return next(iter(self.origins), None)


def is_item(name):
    """Whether `name` has an item's id form: `i<n>`, or the earlier `b<n>` an item noted before it keeps."""
    return bool(re.fullmatch(ITEM, name or ""))


def number(name):
    """The number of an item's id, of either form: `i12` and `b12` are 12."""
    return int(name[1:])


def one_line(text, what):
    """`text`, stripped, when it is one non-empty line; else refused, naming `what`."""
    if any(c in text for c in LINE_BREAKS):
        raise Refused("the %s has a line break in it; %s is one line" % (what, what))
    if not text.strip():
        raise Refused("the %s is empty" % what)
    return text.strip()


def _choice(data, rel, name, allowed, optional=False):
    value = data.get(name)
    if optional and value is None:
        return None
    if value not in allowed:
        raise Refused("%s: %s %r is not one of %s" % (rel, name, value, ", ".join(allowed)))
    return value


def _body(text, rel):
    """(title, sections) of the body: its one `# ` heading, then each `## ` heading's text."""
    lines = text.strip("\n").split("\n")
    if not lines or not lines[0].startswith("# ") or not lines[0][2:].strip():
        raise Refused("%s: title: the file has no `# ` heading first in its body" % rel)
    title, sections, heading = lines[0][2:].strip(), {}, None
    for line in lines[1:]:
        if line.startswith("# "):
            raise Refused("%s: title: the file has more than one `# ` heading" % rel)
        if line.startswith("## "):
            heading = line[3:].strip()
            sections[heading] = []
        elif heading is not None:
            sections[heading].append(line)
        elif line.strip():
            raise Refused("%s: title: text between the `# ` heading and the first `## ` section" % rel)
    return title, {h: "\n".join(body).strip("\n") for h, body in sections.items()}


def _request_lines(value, rel):
    """{<cap>#r<n>: line number} of the field `request_lines: [<cap>#r<n>=<k>, ...]`: which line of its request each
    of the item's requirements was taken in from (b6); refused naming the field when malformed."""
    found = [re.fullmatch(r"([\w-]+#r[1-9]\d*)=([1-9]\d*)", e) if isinstance(e, str) else None
             for e in (value if isinstance(value, list) else [None])]
    if not all(found):
        raise Refused("%s: request_lines %r is not a list of <capability>#r<n>=<line>" % (rel, value))
    return {m.group(1): int(m.group(2)) for m in found}


CAPABILITY = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"     # a capability's name, the stem of its file
DESCRIBED = ("plain_title", "benefit")     # what `work describe` gives an item, one line of text each (i1621)
GO_AHEAD = ("granted", "withheld")     # the go-ahead of an item, its own leave to be built (i1632)
RECORDS_POLICY = 354   # the first item number under the records policy (model_domain's, v_r1)


def _source(value, rel, ident):
    """The ids of the field `source:`; a record among them refused on an item numbered from RECORDS_POLICY (v_r1:
    an item cites quotes, requests and decisions, never a record), kept as history on an older one."""
    found = tuple(str(v) for v in (value if isinstance(value, list) else [value] if value else []))
    number = re.search(r"/[ib]([1-9]\d*)$", str(ident))
    records = [s for s in found if re.match(r"(?:record/|\.shop/records/)", s)]
    if records and number and int(number.group(1)) >= RECORDS_POLICY:
        raise Refused("%s: source names the record %s; an item cites quotes, requests and decisions, never a "
                      "record" % (rel, records[0]))
    return found


def parse(text, rel):
    """The item of a file's text; a malformed file is refused as `<rel>: <field> ...` (D16)."""
    data, body = shop_files.frontmatter(text)
    ident = data.get("id")
    if not isinstance(ident, str) or not ident.startswith("item/"):
        raise Refused("%s: id %r is not item/<context path>/<i<n> or b<n>>" % (rel, ident))
    if data.get("kind") != "item":
        raise Refused("%s: kind %r is not item" % (rel, data.get("kind")))
    depends = data.get("depends_on", [])
    if not isinstance(depends, list) or not all(isinstance(d, str) and is_item(d) for d in depends):
        raise Refused("%s: depends_on %r is not a list of i<n> or b<n>" % (rel, depends))
    links = backlog_header.links(data, rel)
    asked_by = data.get("asked_by")
    if asked_by is not None and not isinstance(asked_by, str):
        raise Refused("%s: asked_by %r is not an asker's id" % (rel, asked_by))
    request_lines = _request_lines(data.get("request_lines", []), rel)
    source = _source(data.get("source"), rel, ident)
    capability = data.get("capability")
    if capability is not None and not (isinstance(capability, str) and re.fullmatch(CAPABILITY, capability)):
        raise Refused("%s: capability %r is not a capability's name" % (rel, capability))
    described = {k: data.get(k) for k in DESCRIBED}
    for k, value in described.items():
        if value is not None and not isinstance(value, str):
            raise Refused("%s: %s %r is not one line of text" % (rel, k, value))
    go_ahead = _choice(data, rel, "go_ahead", GO_AHEAD, optional=True)
    serves = data.get("serves")
    if serves is not None and not (isinstance(serves, str) and re.fullmatch(r"[\w.-]+", serves)):
        raise Refused("%s: serves %r is not a transaction's id" % (rel, serves))
    title, sections = _body(body, rel)
    return Item(name=ident.rsplit("/", 1)[-1], ident=ident, title=title, status=_choice(data, rel, "status", STATUSES),
                provenance=_choice(data, rel, "provenance", PROVENANCES),
                **{k: _choice(data, rel, k, allowed, optional=True) for k, allowed in RATINGS.items()},
                depends_on=tuple(depends), sections=sections, asked_by=asked_by,
                request_lines=request_lines, source=source, **links,
                origin=backlog_header.origin(data, rel), capability=capability,
                **described, go_ahead=go_ahead, serves=serves, rel=rel)


def render(item):
    """The file's text, byte-stable: `parse(render(item), rel) == item`."""
    def line(key, value):
        return "%s:%s" % (key, " %s" % value if value else "")
    head = [line("id", item.ident), "kind: item", line("status", item.status), line("provenance", item.provenance)]
    head += [line(k, getattr(item, k)) for k in RATINGS] + ["depends_on: [%s]" % ", ".join(item.depends_on)]
    head += [line("origin", item.origin)] if item.origin else []
    head += backlog_header.line(item, "origins") + backlog_header.line(item, "requests")
    head += [line("asked_by", item.asked_by)] if item.asked_by else []
    if item.request_lines:
        head.append("request_lines: [%s]" % ", ".join("%s=%d" % kv for kv in item.request_lines.items()))
    if item.source:
        head.append("source: [%s]" % ", ".join(item.source))
    head += [text for name in ("quotes", "decisions", "reports") for text in backlog_header.line(item, name)]
    head += ["%s: %s" % (k, getattr(item, k)) for k in ("capability", "go_ahead", "serves") if getattr(item, k)]
    head += ['%s: "%s"' % (k, getattr(item, k)) for k in DESCRIBED if getattr(item, k)]     # quoted: free text
    body = "".join("\n## %s\n\n%s\n" % (h, t) if t else "\n## %s\n" % h for h, t in item.sections.items())
    return "---\n%s\n---\n\n# %s\n%s" % ("\n".join(head), item.title, body)


def folder(root):
    """The backlog folder of the context of `root`, as its layout gives it (b1043)."""
    return layout.of(root).backlog


def rel_of(root, name):
    """The path of the item `name`'s file, as text from the context folder of `root`."""
    lay = layout.of(root)
    return lay.relative(lay.backlog / ("%s.md" % name))


def names(root):
    """The `i<n>` or `b<n>` of each file of the backlog folder, by number; a `.md` file named otherwise is refused, never
    skipped."""
    found, lay = [], layout.of(root)
    for path in lay.backlog.glob("*.md"):
        if not is_item(path.stem):
            raise Refused("%s: id: the file name is not i<n> or b<n>" % lay.relative(path))
        found.append(path.stem)
    return sorted(found, key=number)


def items(root):
    """Every item of the backlog, by number; a malformed file is refused."""
    return [load(root, name) for name in names(root)]


def load(root, name):
    rel = rel_of(root, name)
    item = parse(shop_files.read(Path(root) / rel, root), rel)
    if item.name != name:
        raise Refused("%s: id %s does not end in %s" % (rel, item.ident, name))
    return item


def find(root, name):
    """The item `name`; refused when it has no file."""
    if not is_item(name) or not (Path(root) / rel_of(root, name)).is_file():
        lay = layout.of(root)
        raise Refused("there is no item %s in %s/" % (name, lay.relative(lay.backlog)))
    return load(root, name)


def next_name(root):
    """`i<highest + 1>`, the item id form, over the files of the backlog folder of either form (D4, b1097): no number
    is taken twice, and an item of the earlier form keeps its id."""
    return "i%d" % (max(map(number, names(root)), default=0) + 1)


def shaping_note(item):
    """Whether the item has a shaping note: a paragraph under its `## Notes` (r43, r44)."""
    return bool((item.sections.get("Notes") or "").strip())


def label(item):
    """How `work` names an item: its id and its title, `b3 "Fix the parser"` (design goal 10)."""
    return '%s "%s"' % (item.name, item.title)


def as_dict(item):
    """The item's own fields, as `work show --json` and `work backlog --json` give them; `request` and `asked_by`
    only for an item taken in from a request and `reports` for one linked to a report, so the rows of every other
    item are as before."""
    out = {"id": item.name, "title": item.title, "status": item.status, "provenance": item.provenance,
           "value": item.value, "urgency": item.urgency, "size": item.size, "depends_on": list(item.depends_on),
           "question": item.question}
    out.update({k: getattr(item, k) for k in ("origin", "derives_from", "request", "asked_by") if getattr(item, k)})
    if item.reports:
        out["reports"] = list(item.reports)
    out.update({k: getattr(item, k) for k in ("capability", *DESCRIBED, "go_ahead", "serves") if getattr(item, k)})
    return out


def commit(root, item, message):
    """Write the item's file and commit that one path (D3: git history is the item's log)."""
    rel = rel_of(root, item.name)

    def write():
        path = Path(root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(item), encoding="utf-8")
    shop_files.committed(root, [rel], message, write)
