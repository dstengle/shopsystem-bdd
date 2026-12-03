"""`work locate contexts` (b1011, shop r18, r19): the context folders of a shop folder (plumbing/shop_layout's
`contexts`): every one its shop file `shop.toml` lists, else the shop folder itself, its one context folder; the shop
folder the one `--shop-folder` names, a relative one read from the current directory, else the top level of the git
repository of `--root` (the root itself outside one). Each is printed, one a line, and returned."""
from pathlib import Path

from plumbing import layout
from plumbing.domain_envelope import Response


def shop_folder(root, folder=None):
    """The shop folder a request names (`folder`), else the top level of the repository of `root`."""
    if folder:
        return Path(folder).resolve()
    root = Path(root).resolve()
    return layout.top_level(root) or root


def located(root, folder=None):
    # read when a shop folder is located, not when `work` builds its parsers
    from plumbing import shop_layout
    found = [str(p) for p in shop_layout.contexts(shop_folder(root, folder))]
    for path in found:
        print(path)
    return Response("returned", found)


def cmd_locate(args):
    return located(args.root, args.shop_folder)


def add_parser(sub):
    p = sub.add_parser("locate", help="locate the parts of this shop")
    cmds = p.add_subparsers(dest="locate_cmd", required=True)
    c = cmds.add_parser("contexts", help="print the context folder of each bounded context of the shop, from its "
                                         "shop file shop.toml (the shop folder itself, while it lists none)")
    c.add_argument("--shop-folder", dest="shop_folder",
                   help="the shop folder (default: the top level of the git repository of --root)")


COMMANDS = {"locate": cmd_locate}
