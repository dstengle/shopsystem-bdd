"""`shop work open [<artifact name>]` (capability pages, i1536): its parser and its command. It serves the pages of the
shop (spec_page_server), which is imported only then, and prints the address of the artifact's page or, with no
artifact name, of the front page (spec_page_front, i1555); with `--json` the page is the response's content and no
server starts."""
from plumbing.domain_envelope import Response


def cmd_open(args):
    if args.name is None:
        import spec_page_front
        found, name = spec_page_front.opened(args.root), ""
    else:
        import spec_page_html
        found = spec_page_html.opened(args.root, args.name)
        name = found.artifact.name
    if not args.json:
        import spec_page_server
        spec_page_server.serve(args.root, name)
    return Response("returned", found.as_dict())


def add_parser(sub):
    p = sub.add_parser("open", help="open the shop's front page, or an artifact of the shop, as a readable page in the "
                                    "browser, each artifact it names a link: serve the pages on 127.0.0.1 and print "
                                    "the page's address")
    p.add_argument("name", nargs="?",
                   help="the artifact name: i<n>, batch-<n>, batch-<n>/review-<k>, quote-<n>, epic-<n>, "
                        "directive-<n>, handoff-<n>, \"decision <nnnn>\", design-decision/<slug>, a "
                        "capability, <capability>#r<n>, or the path of a Python file (default: the front page)")


COMMANDS = {"open": cmd_open}
