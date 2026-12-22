"""`spec derive <aggregate>` (i1599, aggregates r1-r13): the requirements the structure of an aggregate gives, and
`spec derive --use-case <service>.<operation>` (i1884, r14-r18) those the operation of a use case gives, over
spec_derive, one a line by its name, its basis and its text, the whole the content of a `returned` response (the
envelope under `--json`); one that gives none says so. spec_derive, which reads the grammar, is imported by
the command alone, so that `spec` builds its parser without it."""
from plumbing.domain_envelope import Response


def text(args, found):
    if not found:
        return "the use case %s gives no requirement\n" % args.use_case if args.use_case else \
            "the structure of the aggregate %s gives no requirement\n" % args.aggregate
    return "".join("%s (%s): %s\n" % (d.name, d.basis, d.text) for d in found)


def cmd(args):
    import spec_derive
    found = spec_derive.of_use_case(args.root, args.use_case) if args.use_case is not None else \
        spec_derive.derive(args.root, args.aggregate)
    if not args.json:
        print(text(args, found), end="")
    of = {"use case": args.use_case} if args.use_case is not None else {"aggregate": args.aggregate}
    return Response("returned", {**of, "derived requirements": [vars(d) for d in found]})


def add_parser(sub):
    p = sub.add_parser("derive", help="print the requirements the structure of an aggregate, or a use case, gives")
    p = p.add_mutually_exclusive_group(required=True)
    p.add_argument("aggregate", nargs="?", help="the object the aggregate is named after")
    p.add_argument("--use-case", metavar="SERVICE.OPERATION", help="the operation the use case is for, as "
                   "'specification.read capability'")


COMMANDS = {"derive": cmd}
