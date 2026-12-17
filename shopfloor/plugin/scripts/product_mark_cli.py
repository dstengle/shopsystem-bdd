"""`spec mark slice <slice>` and `spec unmark slice <slice>` (i1687, product r118-r121; decision 0218): the product
service's operations mark slice and unmark slice requested on the command line, product_slice's `mark_slice`, which
product_use_case's `change` loads the product for and keeps, and the mark set printed. A refusal names the slice the
product does not hold."""
import product_slice
from product_use_case import change

MARKS = {"mark": "marked", "unmark": "unmarked"}


def cmd_mark(args):
    mark = MARKS[args.cmd]
    change(args.root, "spec %s slice: %s" % (args.cmd, args.slice), product_slice.mark_slice, args.slice, mark)
    print("the slice %s is %s" % (args.slice, mark))
    return 0


def add_parsers(sub):
    for verb, words in (("mark", "mark a slice of a job for building"), ("unmark", "take back the mark of a slice")):
        what = sub.add_parser(verb, help=words).add_subparsers(dest="what", required=True)
        what.add_parser("slice", help=words).add_argument("slice", help="the slice's id")


COMMANDS = {"mark": cmd_mark, "unmark": cmd_mark}
