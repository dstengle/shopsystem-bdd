"""The data of one artifact's page (capability pages r104-r108, i1859, decision 0236): what the page shows, with none of
its layout, which the front end draws. `gathered(names, name)` is that one JSON object:
`shop`, what the shop calls itself; `name`, the artifact name asked for, and `opens`, the one its page is kept under;
its `kind`, its `title` and its `status`, or None;
`provenance`, who raised an item, worked out whatever word its file keeps (spec_page_work_data, i1890), else None;
`fields`, each field it has beside those, in its file's order, each value with the artifact it names, if any, and
last the `provenance` of an item whose file keeps none, the one worked out;
`origins`, of an item the chain of what it came from (backlog_origin), the nearest first, a thing that can no longer be
read by its name alone;
`connections`, what it is connected to, those of one connection kind together (spec_page_connections);
`text`, its whole text, and `mentions`, each place of it that names another artifact, what a page links.
A name of nothing is refused, naming it. The pages' server gives the object at `ADDRESS`, the artifact name in the query
`name`, in the form the pages' adapter contract states (spec/adapters/pages.toml). It reads only."""
import re

import spec_mention_lists
import spec_renumbering
from backlog_header import FINDING, ISSUE, ORIGIN, REQUEST
from backlog_origin import led_back
from plumbing.shop_refused import Refused
from spec_code_files import FILE
from spec_page_connections import connections, named, told, values
from spec_page_shell import titled
from spec_page_work_data import provenance
from spec_pages import candidates, identified
from spec_requirement_history import APPLIED, held

ADDRESS = "/artifact.json"
TYPE = "application/json"
SAID = ("kind", "title", "status")      # the fields the data gives by themselves


def fields(shop, artifact):
    """[{name, values}] of the artifact's fields, each value with the name of the artifact it names, or None."""
    def value(key, said):
        found = named(shop, key, said)
        return {"said": said, "opens": found.name if found and found.name != artifact.name else None}
    every = artifact.fields
    if artifact.kind == "item" and "provenance" not in every:       # its file keeps none once it has an origin
        every = {**every, "provenance": provenance(shop, artifact.name)}
    return [{"name": key, "values": [value(key, said) for said in values(given)]}
            for key, given in every.items() if key not in SAID]


def kind_of(origin):
    """The kind of thing an origin's id names, by its form."""
    forms = ((ISSUE, "report"), (FINDING, "review finding"), (REQUEST, "request"), (r"[ib]\d+", "item"))
    return next((kind for form, kind in forms if re.fullmatch(form, origin)), re.split(r"[/-]", origin)[0])


def origins(shop, artifact):
    """The chain of what an item came from, the nearest first; none of an artifact of another kind."""
    def origin_of(name):
        item = shop.readable(name)
        found = item.fields.get("origin") if item and item.kind == "item" else None
        return found if isinstance(found, str) and re.fullmatch(ORIGIN, found) else None
    chain = led_back(shop.root, artifact.name, origin_of) if artifact.kind == "item" else []
    return [told(shop, name) or {"name": name, "kind": kind_of(name), "title": name, "status": None, "opens": None}
            for name in chain]


def lines(text):
    """[(where it starts, the line)] of a text."""
    out, at = [], 0
    for line in text.splitlines(keepends=True):
        out.append((at, line))
        at += len(line)
    return out


def ids(shop, artifact):
    """[(start, end, artifact)] of the id each line of an item's own gives its requirement, `[r<n>]`."""
    if artifact.kind != "item" or artifact.status not in APPLIED:
        return []
    placed, out = lines(artifact.text), []
    for at, requirement in held([line.rstrip("\r\n") for _, line in placed]).items():
        (start, line), ident = placed[at], requirement.partition("#")[2]
        found, where = shop.readable(requirement), line.find("[%s]" % ident)
        if found and where >= 0:
            out.append((start + where + 1, start + where + 1 + len(ident), found))
    return out


def renumbered(artifact):
    """Where each old number of the notes of an item's renumbering starts (spec_renumbering), a note a line."""
    text = artifact.text
    return {start + at for start, line in lines(text) if artifact.kind == "item" and "renumbered" in line
            for at in spec_renumbering.old_numbers(line, text[start + len(line):])}


def mentions(shop, artifact):
    """[{start, end, shown, opens}] of each place of the artifact's text that names another, in characters; one of no
    width is a number inside a range, which no word of the text writes. A Python file's text names nothing."""
    if artifact.kind == FILE:
        return []
    old = renumbered(artifact)
    found = identified([c for c in candidates(artifact.text) if c[0] not in old], shop.readable)
    own = ids(shop, artifact)
    return [{"start": start, "end": end, "opens": other.name,
             "shown": artifact.text[start:end] or spec_mention_lists.shown(other)}
            for start, end, other in sorted(found + own, key=lambda m: m[:2]) if other.name != artifact.name]


def gathered(names, name):
    """The data of the artifact `name` identifies, `names` the reading of the shop (spec_page_html's)."""
    shop = names.shop()
    artifact = shop.find(name)
    if artifact is None:
        raise Refused("{names} is the name of no artifact this shop holds", reason="no artifact of that name",
                      names=["artifact name:%s" % name])
    return {"shop": titled(shop), "name": name, "opens": artifact.name, "kind": artifact.kind, "title": artifact.title,
            "status": artifact.status,
            "provenance": provenance(shop, artifact.name) if artifact.kind == "item" else None,
            "fields": fields(shop, artifact), "origins": origins(shop, artifact),
            "connections": connections(names, artifact), "text": artifact.text, "mentions": mentions(shop, artifact)}


def refused(name, why):
    """The JSON object that refuses the artifact name `name`."""
    return {"refused": str(why), "name": name}
