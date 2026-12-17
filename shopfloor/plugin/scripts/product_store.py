"""Where the product layer is kept (b602; decision 0102): the product file `.shop/product/product.toml` of the shop,
at the shop folder's top level when its shop file lists the context folder (decision 0211, i1679), written and committed only by `spec product`, `actor`, `job`, `subdomain`, `context`, `assign`, `reassign`,
`plays`, `unassign`, `slice`, `mark`, `unmark`, `mode`, `order`, `pursue` and `drop` (`kept`).
Its form: `id` and `purpose`, `actors = [...]`, a table `[jobs."<id>"]` of each job with its `actors`, `statement`
and `needs`, its goal run's `mode` (i1694) and, once it is reassigned, `earlier`, the bounded contexts that held it
before, in order (b677), and the
domain map (b642): a table `[subdomains."<id>"]` of each subdomain with its `type` and `serves`, and
`[contexts."<id>"]` of each bounded context with its `addresses`, `shop`, none for a provider, the `jobs` assigned to
it and, as `[contexts."<id>".actors]`, each product actor with the actor it plays (b675), and a table
`[slices."<id>"]` of each slice of a job with its `job`, the name of its entry use case `use_case`, the bounded
`context` that holds it, its `mark` (i1687), its run's `mode` (i1694), its `status` and, once its run closes it, the `resolution` of its
transaction (i1689) and its earlier slices, `after` (i1696), and of a rework slice the superseded design-decision it
`reworks` (i1698), and a table `[use_cases."<id>"]` of each use case with its `name`, the bounded `context` that holds
it, the jobs it `serves` and the design-decisions it `cites` (i1698, decision 0219) (`render`, `read`); a product detail, any other key or table of the file, kept whole by `read` and written back by `render` after
the parts of the form (b673, product r8-r10); a file that does not read refused naming it, and one whose parts are not
of their types (its jobs no table of jobs, its actors no list of texts) refused as product not in the product form,
naming it (r11-r13)."""
import datetime
import tomllib
from pathlib import Path

from plumbing import layout, shop_files, shop_layout
from plumbing.shop_refused import Refused
from plumbing.toml_edit import literal, name
from product_layer import REL, empty  # noqa: F401  REL is product_store.REL to its callers

HEADER = ("# The product this bounded context belongs to; written by `spec product`, `actor`, `job`, `subdomain`, "
          "`context`, `assign`, `reassign`, `plays`, `unassign` and `drop`.\n")
FORM = ("id", "purpose", "actors", "jobs", "subdomains", "contexts", "slices", "use_cases")
# each table of tables of the form: its fields in order, and those that are lists of texts
TABLES = {"jobs": (("actors", "statement", "needs", "earlier", "mode"), ("actors", "needs", "earlier")),
          "subdomains": (("type", "serves"), ("serves",)), "contexts": (("addresses", "shop", "jobs"), ("addresses", "jobs")),
          "slices": (("job", "use_case", "context", "mark", "mode", "status", "reworks", "resolution", "after"),
                     ("after",)),
          "use_cases": (("name", "context", "serves", "cites"), ("serves", "cites"))}


def _literal(value):
    """A value as a TOML literal, a date or a time among them."""
    if isinstance(value, (datetime.date, datetime.time)):
        return value.isoformat()
    if isinstance(value, list):
        return "[%s]" % ", ".join(_literal(v) for v in value)
    if isinstance(value, dict):
        return "{ %s }" % ", ".join("%s = %s" % (name((k,)), _literal(v)) for k, v in value.items())
    return literal(value)


def _table(path, data, known=()):
    """The lines of the table `path`: its known keys, then its other values, then each table under it."""
    keys = list(known) + [k for k in data if k not in known]
    lines = ["%s = %s\n" % (name((k,)), _literal(data[k])) for k in keys if not isinstance(data.get(k), dict)]
    for key in [k for k in keys if isinstance(data.get(k), dict)]:
        lines += ["\n[%s]\n" % name(path + (key,))] + _table(path + (key,), data[key])
    return lines


def render(product):
    """The product file's text of a product (an id or a purpose it lacks left out), every other key of it, a product
    detail, written back after the parts of the product form it sits beside."""
    rest = {k: v for k, v in product.items() if k not in FORM}
    head = {k: product.get(k) for k in ("id", "purpose") if product.get(k)}
    head["actors"] = product.get("actors", [])
    lines = [HEADER] + _table((), {**head, **{k: v for k, v in rest.items() if not isinstance(v, dict)}})
    for ident, job in product.get("jobs", {}).items():
        job = {"actors": [], "statement": "", "needs": [], **job}
        lines += ["\n[jobs.%s]\n" % literal(ident)] + _table(("jobs", ident), job, ("actors", "statement", "needs"))
    for part in ("subdomains", "contexts", "slices", "use_cases"):
        for ident, entry in product.get(part, {}).items():
            lines += ["\n[%s.%s]\n" % (part, literal(ident))] + _table((part, ident), entry,
                                                                            [f for f in TABLES[part][0] if f in entry])
    return "".join(lines + _table((), {k: v for k, v in rest.items() if isinstance(v, dict)}))


def _formed(data):
    """Why the parsed file is not of the product form, or None."""
    for key in ("id", "purpose"):
        if not isinstance(data.get(key, ""), str):
            return "its %s is no text" % key
    if not _texts(data.get("actors", [])):
        return "its actors are no list of texts"
    for part, (fields, lists) in TABLES.items():
        if not isinstance(data.get(part, {}), dict):
            return "its %s are no table of %s" % (part, part)
        for ident, entry in data.get(part, {}).items():
            if not isinstance(entry, dict):
                return "its %s %s is no table" % (part, ident)
            if not all(_texts(entry.get(f, [])) if f in lists else isinstance(entry.get(f, ""), str) for f in fields):
                return "its %s %s's %s are not of their types" % (part, ident, ", ".join(fields))
    return None


def _texts(value):
    return isinstance(value, list) and all(isinstance(v, str) for v in value)


def _held(root):
    """The product file of the context at `root`, and its path from the context folder: in a shop whose shop file
    lists the context folder, the product file at the shop folder's top level (decision 0211, product r115, r116), else
    the context's own."""
    lay, shop = layout.located(root), shop_of(root)
    path = layout.default(shop).product if shop is not None else lay.product
    return path, lay.relative(path)


def shop_of(root):
    """The shop folder of `root`: the nearest folder above it whose shop file lists `root` as a context folder; else
    None. Found from the shop files alone, so no git is run (a check runs under a PATH that may hold none)."""
    here = Path(root).resolve()
    for top in here.parents:
        if shop_layout.file(top).is_file() and any(
                folder.resolve() == here for folder in shop_layout.listed(top).values()):
            return top
    return None


def rel(root):
    """The path of the product file of the context at `root`, as text from its context folder (b1043)."""
    return _held(root)[1]


def read(root):
    """The product kept in `root`, every key of its file kept, or an empty one with no file; a file not of the product
    form refused naming it."""
    path, rel = _held(root)
    if not path.is_file():
        return empty()
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as why:
        raise Refused("%s: %s" % (rel, why)) from None
    why = _formed(data)
    if why:
        raise Refused("{names} is not of the product form (%s)" % why, reason="product not in the product form",
                      names=["file:%s" % rel])
    jobs = {ident: {"actors": [], "statement": "", "needs": [], **job} for ident, job in data.get("jobs", {}).items()}
    return {**data, "id": data.get("id"), "purpose": data.get("purpose"), "actors": list(data.get("actors", [])),
            "jobs": jobs}


def kept(root, product, message):
    """The product written and committed; nothing when the file already holds it; a text that does not read back as
    TOML refused naming the file, before it is written (b678)."""
    (path, rel), text = _held(root), render(product)
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    try:
        tomllib.loads(text)
    except tomllib.TOMLDecodeError as why:
        raise Refused("%s would not read back as written: %s" % (rel, why)) from None
    shop_files.committed(root, [rel], message, lambda: (path.parent.mkdir(parents=True, exist_ok=True),
                                                        path.write_text(text, encoding="utf-8")))
    return True
