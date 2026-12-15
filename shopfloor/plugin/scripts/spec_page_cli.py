"""`shop work open [<artifact name>]` (capability pages, i1536): its parser and its command. It serves the pages of the
shop (spec_page_server), which is imported only then, and prints the address of the artifact's page or, with no
artifact name, of the front page (spec_page_front, i1555), or with `--search` of the page of a search (spec_page_search,
i1558), or with `--work` of the work page (spec_page_work, i1623), or with `--feature` of the page of a product feature
(spec_page_feature, i1624); with `--json` the page is the response's content and no server starts. An artifact name of nothing is refused,
and the response holds what is offered in its place."""
import shlex
import sys

from plumbing import domain_envelope
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused


def found(args):
    """(the page asked for, its address on the server)."""
    import spec_page_shell
    if args.search is not None:
        import spec_page_search
        return spec_page_search.opened(args.root, args.search), spec_page_shell.searching(args.search)
    if args.work:
        import spec_page_work
        return spec_page_work.opened(args.root), spec_page_work.ADDRESS
    if args.feature is not None:
        import spec_page_feature
        return spec_page_feature.opened(args.root, args.feature), spec_page_feature.address(args.feature)
    if args.name is None:
        import spec_page_front
        return spec_page_front.opened(args.root), spec_page_shell.address("")
    import spec_page_html
    page = spec_page_html.opened(args.root, args.name)
    return page, spec_page_shell.address(page.artifact.name)


def cmd_open(args):
    try:
        page, address = found(args)
    except Refused as why:
        if args.name is None:
            raise
        return refused(args.name, why)
    if not args.json:
        import spec_page_server
        spec_page_server.serve(args.root, address)
    return Response("returned", page.as_dict())


def refused(name, why):
    """The refusal of the artifact name `name`, said with the search and the front page that are offered instead."""
    import spec_page_search
    sys.stderr.write("work: %s\nsearch for it: shop work open --search %s\nthe front page: shop work open\n" % (
        why, shlex.quote(name)))
    response = domain_envelope.refused(why)
    response.content = spec_page_search.missing(name, why).as_dict()
    return response


def add_parser(sub):
    p = sub.add_parser("open", help="open the shop's front page, an artifact of the shop or a search of it, as a "
                                    "readable page in the browser, each artifact it names a link: serve the pages on "
                                    "127.0.0.1 and print the page's address")
    asked = p.add_mutually_exclusive_group()
    asked.add_argument("name", nargs="?",
                       help="the artifact name: i<n>, batch-<n>, batch-<n>/review-<k>, quote-<n>, epic-<n>, "
                            "directive-<n>, handoff-<n>, \"decision <nnnn>\", design-decision/<slug>, a "
                            "capability, <capability>#r<n>, or the path of a Python file (default: the front page)")
    asked.add_argument("--search", help="the search phrase: the words, or the artifact name, to look for in every "
                                        "artifact of the shop, in place of a name to open")
    asked.add_argument("--work", action="store_true",
                       help="open the work page in place of a name: each batch being built with its items, and the "
                            "batches merged last")
    asked.add_argument("--feature", metavar="product feature",
                       help="open the page of a product feature in place of a name: how many of its items are "
                            "delivered, each job it serves with its job statement, its use cases and queries, and "
                            "each item placed under it with its status")


COMMANDS = {"open": cmd_open}
