"""`work context keep <id>` and `work context list` (b576, shop r1, r3-r7): the bounded contexts a shop keeps, each by its
context id, kept in `.shop/contexts.toml` (`contexts = [...]`, one id a line, in the order kept), which only `work
context keep` writes and commits. The shop's product id is the id of its product, read off the product file
(product_store, b666), none while no product file is kept or it gives no id (`product_id`); it covers an id
`bounded-context/<product id>/<name>` (product_map's `covers`). An id that is not of the context id form is refused
first, naming the id by its value (product_map's `conformed`, shop r7, b650). While the shop's product has an
id, an id it does not cover is refused naming the id (shop r6); with none, any id of the form is kept (shop r1); one
kept already is refused
naming the id, unless a project folder is given (`keep`, shop r31). The listing prints each id kept, or, while the shop keeps none, this bounded context's id alone
(`listed`).
With `--project <folder>` the bounded context is founded in that project folder too, with the context scaffold and the
context purpose `--purpose` gives (shop_project, shop r29, r30), and one kept already is completed there (shop r32).
`work context paths` (b1021, shop r14-r16) returns the folders of the bounded context its context folder keeps
(plumbing/layout's `located`): the one `--context-folder` names, a relative one read from the current directory, else the context folder of `--root`, a layout file out of
its form refused naming it (`paths`); with them its shop directory's backlog, settings file, plugin version file and
scratch folder (shop r33)."""
import tomllib
from pathlib import Path

import product_store
from plumbing import layout, shop_files
from plumbing.domain_envelope import Response
from plumbing.shop_files import Refused
from product_map import conformed, covers

HEADER = "# The bounded contexts this shop keeps, each by its context id; written by `work context keep`.\n"


def this_id(root):
    """This bounded context's id, as spec/index.md gives it."""
    return "bounded-context/" + shop_files.context_path(root)


def product_id(root):
    """The product id of the shop: its product's id when a product file is kept, else none ("")."""
    if (Path(root) / product_store.rel(root)).is_file():
        return product_store.read(root).get("id") or ""
    return ""


def rel(root):
    """The path of the context configuration of `root`, as text from its context folder (b1043)."""
    lay = layout.of(root)
    return lay.relative(lay.contexts_file)


def kept(root):
    """The ids of the bounded contexts the shop keeps, in the order kept (none with no file)."""
    path = Path(root) / rel(root)
    if not path.is_file():
        return []
    try:
        found = tomllib.loads(path.read_text(encoding="utf-8")).get("contexts", [])
    except UnicodeDecodeError:
        raise Refused("%s is not UTF-8" % rel(root)) from None
    except tomllib.TOMLDecodeError as why:
        raise Refused("%s: %s" % (rel(root), why)) from None
    if not isinstance(found, list) or not all(isinstance(i, str) for i in found):
        raise Refused("%s: contexts is a list of bounded context ids" % rel(root))
    return found


def render(ids):
    return HEADER + "contexts = [\n" + "".join('  "%s",\n' % i for i in ids) + "]\n"


def keep(root, ident, project=None, purpose=None):
    """The bounded context of `ident` kept in the shop and committed, founded in the folder `project` when given
    (shop_project, its context purpose `purpose`), one kept already completed there (shop r32); refused, naming the id,
    when it is not of the context id form, the shop's product has an id that does not cover it, or the shop keeps one
    under it already and no project folder is given (shop r31)."""
    names = ["id:%s" % ident]
    conformed(ident, names[0])
    product = product_id(root)
    if product and not covers(product, ident):
        raise Refused("{names} lies outside the product %s of this shop" % product,
                      reason="id outside the product", names=names)
    ids = kept(root)
    if ident in ids and project is None:
        raise Refused("{names} is kept already in this shop: give its project folder with --project to complete "
                      "its context scaffold", reason="id kept already", names=names)
    if project is not None:
        import shop_project
        return shop_project.founded(root, ident, ids, project, render, purpose)
    path = Path(root) / rel(root)
    shop_files.committed(root, [rel(root)], "work context keep: %s" % ident,
                         lambda: (path.parent.mkdir(parents=True, exist_ok=True),
                                  path.write_text(render(ids + [ident]), encoding="utf-8")))
    print("kept %s" % ident)
    return 0


def listed(root):
    """The ids the shop keeps, else this bounded context's alone."""
    return kept(root) or [this_id(root)]


def paths(root, folder=None):
    """The folders of the bounded context kept in `folder`, a relative one read from the current directory (default: the
    context folder of `root`), each printed `<entry>: <path>`, then the backlog, the settings file, the plugin version
    file and the scratch folder of its shop directory (shop r33, i1658)."""
    found = layout.located(Path(folder).resolve() if folder else layout.context_folder(Path(root).resolve()))
    shown = found.shown()
    shown.update({"backlog": str(found.backlog), "delivery": str(found.delivery),
                  "plugin-version": str(found.plugin_version), "scratch": str(found.scratch)})
    for key, value in shown.items():
        for path in value if isinstance(value, list) else [value]:
            print("%s: %s" % (key, path))
    return Response("returned", shown)


def cmd_context(args):
    if args.context_cmd == "keep":
        return keep(args.root, args.id, args.project, args.purpose)
    if args.context_cmd == "paths":
        return paths(args.root, args.context_folder)
    for ident in listed(args.root):
        print(ident)
    return 0


def add_parser(sub):
    p = sub.add_parser("context", help="the bounded contexts this shop keeps, each by its context id")
    cmds = p.add_subparsers(dest="context_cmd", required=True)
    k = cmds.add_parser("keep", help="keep a bounded context in this shop under its context id, and commit it")
    k.add_argument("id", help="the context id, bounded-context/<product id>/<name>")
    k.add_argument("--project", help="the project folder to found the bounded context in, relative to the shop folder "
                                     "(the top level of the repository), listed in its shop file shop.toml and given "
                                     "the context scaffold; an id kept already is completed there")
    k.add_argument("--purpose", help="the context purpose, written under the index file's ## Purpose of the project "
                                     "folder it founds")
    cmds.add_parser("list", help="print the id of each bounded context this shop keeps (this one's, while it keeps none)")
    p = cmds.add_parser("paths", help="print where the bounded context keeps its spec, features, tests, code and shop "
                                      "folder, from the layout file context.toml of its context folder")
    p.add_argument("--context-folder", dest="context_folder",
                   help="the context folder (default: the nearest at or above --root holding context.toml or spec/index.md)")


COMMANDS = {"context": cmd_context}
