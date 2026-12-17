"""`spec mark slice <slice>` and `spec unmark slice <slice>` (i1687, i1689, product r119-r121, r135; decisions 0218,
0219): the product service's operations mark slice and unmark slice requested on the command line, product_slice's
`mark_slice`, which product_use_case's `change` loads the product for and keeps, and the mark set printed. A slice
marked is then run (product_run): the transaction for its entry use case opened to the bounded context that holds it,
its state read until it is delivered, each node run printed, and the slice closed; a countered or withdrawn transaction
refuses the run, the slice left open, naming the slice and the transaction's status. A refusal names the slice the
product does not hold."""
import product_run
import product_slice
from product_use_case import change

MARKS = {"mark": "marked", "unmark": "unmarked"}


def cmd_mark(args):
    mark = MARKS[args.cmd]
    change(args.root, "spec %s slice: %s" % (args.cmd, args.slice), product_slice.mark_slice, args.slice, mark)
    print("the slice %s is %s" % (args.slice, mark), flush=True)
    if args.cmd == "mark":
        product_run.run(args.root, args.slice, said=lambda text: print(text, flush=True))
    return 0


def add_parsers(sub):
    for verb, words in (("mark", ("mark a slice of a job for building and run it, until the transaction it opens for "
                                  "its entry use case is delivered")),
                        ("unmark", "take back the mark of a slice")):
        what = sub.add_parser(verb, help=words).add_subparsers(dest="what", required=True)
        what.add_parser("slice", help=words).add_argument("slice", help="the slice's id")


COMMANDS = {"mark": cmd_mark, "unmark": cmd_mark}
