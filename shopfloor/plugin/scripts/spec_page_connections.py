"""What an artifact of the shop is connected to (capability pages r108, i1859): `connections(names, artifact)`, each thing
it is joined to with the word for how (its connection kind), those of one kind together. What an artifact holds of its
own is read from its fields and its text (`own`): any field that names an artifact, by the plural of that artifact's
kind but for the words of `WORDS`; the items of a batch's tasks, the requirements an item writes or a capability has, the
Python files an item's commits changed, the item one was merged into. The same is read the other way of each artifact
that names this one, and what names it with none of these is `named by`. An item's origin is not among its own: it is
the first of its chain (spec_page_artifact_data). `told(shop, name)` is what is said of a thing by its name, also of a
context request, a report and a review finding, which have no page. It reads only."""
import re

import batch_findings
import spec_page_batch
from backlog_header import FINDING, ISSUE, REQUEST
from backlog_links import MERGED
from plumbing import shop_files
from spec_code_files import FILE
from spec_page_html import split
from spec_page_names import plural
from spec_pages import candidates, heading, identified
from spec_requirement_history import APPLIED, held

NAMED = "named by"
# {a field: (the connection kind of what it names, that of what names this by it)}, where the plural of a kind says less
WORDS = {"depends_on": ("waits for", "waited for by"), "derives_from": ("derives from", "derived from it"),
         "supersedes": ("supersedes", "superseded by"), "superseded_by": ("superseded by", "supersedes")}
INTO = ("merged into", "merged into it")
BESIDE = {"request": "requests", "reports": "reports"}      # the fields of an item that name what has no page here
WITHDRAWN = re.compile(r"^## Withdrawn\n+" + MERGED.pattern, re.MULTILINE)


def values(value):
    """The values of a field, each as text; none of an empty one."""
    return [str(each) for each in (value if isinstance(value, list) else [value]) if each not in (None, "")]


def named(shop, key, value):
    """The artifact the whole of a field's `value` names, or None, also when its file cannot be read; a capability's bare
    name only under `capability`."""
    found = identified(candidates(value, key == "capability"), shop.readable)
    return found[0][2] if len(found) == 1 and found[0][:2] == (0, len(value)) else None


def own(shop, artifact):
    """[(the connection kind, the name of the thing, the kind of the connection back)] of what `artifact` holds itself,
    but for its Python files, which git says."""
    back = plural(artifact.kind)
    for key, value in artifact.fields.items():
        for each in values(value) if key not in ("id", "origin") else ():
            if key in BESIDE and artifact.kind == "item":
                yield BESIDE[key], each, back
            elif found := named(shop, key, each):
                yield WORDS.get(key, (plural(found.kind), back))[0], found.name, WORDS.get(key, (None, back))[1]
    body = split(artifact.text)[1] if artifact.kind in ("item", "batch") else []
    if artifact.kind == "batch":
        yield from (("items", name, back) for name in spec_page_batch.names(body))
    if artifact.kind == "item" and artifact.status in APPLIED:
        yield from (("requirements", name, back) for name in held(body).values())
    if artifact.kind == "item" and artifact.status == "withdrawn" and (into := WITHDRAWN.search(artifact.text)):
        yield INTO[0], into.group(1), INTO[1]
    if artifact.kind == "requirement":
        yield "capabilities", artifact.capability, back
    if artifact.kind == "capability":
        yield from (("requirements", found.name, back) for found in shop.requirements(artifact).values())


def code(shop, artifact):
    """[(the connection kind, the name)] of the Python files an item's commits changed, or of the items the last commits
    of a Python file's lines cite."""
    if artifact.kind == "item":
        return [("Python files", name) for name in shop.code.changed(artifact.name)]
    if artifact.kind == FILE:
        return [("items", name) for name in sorted({n for some in shop.code.citing(artifact.name).values() for n in some})]
    return []


def _back(shop, artifact, other):
    """The connection kinds by which `artifact` is joined to `other`, which names it."""
    found = [back for _, name, back in own(shop, other) if name == artifact.name]
    if other.fields.get("origin") == artifact.name:
        found.append(plural(other.kind))
    return found or [NAMED]


def told(shop, name):
    """{name, kind, title, status, opens} of the thing `name`, `opens` the artifact name its page opens by, or None; None
    of a name of nothing."""
    found = shop.readable(name)
    if found:
        return {"name": found.name, "kind": found.kind, "title": found.shown, "status": found.status, "opens": found.name}
    said = {"name": name, "kind": "report", "title": name, "status": None, "opens": None}
    if re.fullmatch(ISSUE, name):
        return said
    try:
        if re.fullmatch(REQUEST, name):
            fields, body = shop_files.frontmatter(shop_files.read(shop.layout.requests / (name + ".md"), shop.layout.folder))
            return {**said, "kind": "request", "title": heading(body) or name, "status": fields.get("status") or None}
        if re.fullmatch(FINDING, name):
            batch, fid = name.split("/")
            title = next(f.title for review in batch_findings.reviews(shop.root, batch) for f in review.findings
                         if f.fid == fid)
            return {**said, "kind": "review finding", "title": title}
    except (shop_files.Refused, FileNotFoundError, StopIteration):
        return None
    return None


def items(shop, name):
    """[{name, title, status}] of the items of the tasks of the batch `name`, the last two None of one that cannot be
    read; none of a thing of another kind."""
    batch = shop.readable(name)
    held = spec_page_batch.names(split(batch.text)[1]) if batch and batch.kind == "batch" else []
    found = [(each, shop.readable(each)) for each in held]
    return [{"name": each, "title": item and item.shown, "status": item and item.status} for each, item in found]


def connections(names, artifact):
    """[{connection, name, kind, title, status, opens, items, questions}] of the artifact, `names` what names what
    (spec_page_names), each thing once under a connection kind, one that cannot be read left out; last those that only
    name it. `questions` are those on an item that waits on the person (spec_page_batch)."""
    shop, joined = names.shop(), {}
    pairs = [(kind, name) for kind, name, _ in own(shop, artifact)] + code(shop, artifact)
    pairs += [(kind, other.name) for other in names.back(artifact) for kind in _back(shop, artifact, other)]
    for kind, name in dict.fromkeys(pairs):
        if name != artifact.name and (said := told(shop, name)):
            joined.setdefault(kind, []).append({"connection": kind, **said, "items": items(shop, name),
                                                "questions": spec_page_batch.asked(shop.readable(name))})
    naming = joined.pop(NAMED, [])
    out = [each for some in joined.values() for each in some]
    also = {each["name"] for each in out}
    return out + [each for each in naming if each["name"] not in also]
