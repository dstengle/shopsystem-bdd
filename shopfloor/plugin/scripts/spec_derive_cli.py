"""`spec derive <aggregate>` (i1599, aggregates r1-r8): the requirements the structure of an aggregate gives, over
spec_derive, one a line by its name, its basis and its text, the whole the content of a `returned` response (the
envelope under `--json`); an aggregate that gives none says so. spec_derive, which reads the grammar, is imported by
the command alone, so that `spec` builds its parser without it."""
from plumbing.domain_envelope import Response


def text(aggregate, found):
    if not found:
        return "the structure of the aggregate %s gives no requirement\n" % aggregate
    return "".join("%s (%s): %s\n" % (d.name, d.basis, d.text) for d in found)


def cmd(args):
    import spec_derive
    found = spec_derive.derive(args.root, args.aggregate)
    if not args.json:
        print(text(args.aggregate, found), end="")
    return Response("returned", {"aggregate": args.aggregate, "derived requirements": [vars(d) for d in found]})


def add_parser(sub):
    p = sub.add_parser("derive", help="print the requirements the structure of an aggregate gives")
    p.add_argument("aggregate", help="the object the aggregate is named after")


COMMANDS = {"derive": cmd}
