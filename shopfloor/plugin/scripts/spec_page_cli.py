"""`shop work open <artifact name>` (capability pages, i1536): its parser and its command. It serves the pages of the
shop (spec_page_server), which is imported only then, and prints the address of the artifact's page; with `--json` the
page is the response's content and no server starts."""
from plumbing.domain_envelope import Response


def cmd_open(args):
    import spec_page_html
    found = spec_page_html.opened(args.root, args.name)
    if not args.json:
        import spec_page_server
        spec_page_server.serve(args.root, found.artifact.name)
    return Response("returned", found.as_dict())


def add_parser(sub):
    p = sub.add_parser("open", help="open an artifact of the shop as a readable page in the browser, each artifact it "
                                    "names a link: serve the pages on 127.0.0.1 and print the page's address")
    p.add_argument("name", help="the artifact name: i<n>, batch-<n>, batch-<n>/review-<k>, quote-<n>, epic-<n>, "
                                "directive-<n>, handoff-<n>, \"decision <nnnn>\", design-decision/<slug>, a "
                                "capability, <capability>#r<n>, or the path of a Python file")


COMMANDS = {"open": cmd_open}
