"""The records of the shop by their artifact names (capability pages, i1865), for `Shop.find` (spec_pages): a record, a
design, a plan of one or a measurement is named by its id, `record/<context path>/<date>-<slug>` or
`measurement/<context path>/<date>-<slug>`, or by its date and slug alone. One whose file gives no such id is named by
where it is: its file's name, of a design its folder's, of a plan its folder's and its own. `files(shop)` gives them
all, `named(shop, name)` the artifact of one."""
import re

from plumbing import shop_files

KINDS = ("record", "measurement")
DATED = re.compile(r"\d{4}-\d{2}-\d{2}-\S+")


def _id(shop, path):
    """The id the file `path` gives, or "" where it gives none or cannot be read."""
    def read():
        try:
            return str(shop_files.frontmatter(shop_files.read(path, shop.layout.folder))[0].get("id") or "")
        except shop_files.Refused:
            return ""
    return shop.kept("id", path, read) or ""


def _placed(path, records):
    """(the name, the kind) of the record file `path` by where it is."""
    if path.parent == records:
        return path.stem, "record"
    if path.parent.name == "measurements":
        return path.stem, "measurement"
    return path.parent.name if path.stem == "design" else "%s/%s" % (path.parent.name, path.stem), "record"


def files(shop):
    """{its date and slug: (its kind, its file)} of each record of the shop, looked for once; the lists kept beside
    them, which have no date, are none."""
    if shop.records is None:
        shop.records = _files(shop)
    return shop.records


def _files(shop):
    records, found = shop.layout.records, {}
    for form in ("*.md", "*/design.md", "*/plan*.md", "measurements/*.md"):
        for path in sorted(records.glob(form)):
            given = re.fullmatch(r"(%s)/%s/(\S+)" % ("|".join(KINDS), re.escape(str(shop.context))), _id(shop, path))
            name, kind = (given[2], given[1]) if given else _placed(path, records)
            if name in found:       # two files give one id: the later is named by where it is
                name, kind = _placed(path, records)
            if DATED.fullmatch(name):
                found.setdefault(name, (kind, path))
    return found


def named(shop, name):
    """The artifact of the record that `name` names, or None."""
    given = re.fullmatch(r"(%s)/%s/(\S+)" % ("|".join(KINDS), re.escape(str(shop.context))), name)
    slug = given[2] if given else name
    if not DATED.fullmatch(slug):
        return None
    kind, path = files(shop).get(slug, (None, None))
    return shop._artifact(slug, kind, path) if path and (not given or given[1] == kind) else None
