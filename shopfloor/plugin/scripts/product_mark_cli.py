"""`spec mark feature <product feature>` and `spec unmark feature <product feature>` (i1632, product r111-r114;
decision 0213): the product service's operations mark and unmark requested on the command line, product_feature's
`mark_feature`, which product_use_case's `change` loads the product for and keeps, and the mark set printed. A
marked product feature lets `work batch start` build each ready item that moves it forward (batch_go_ahead). A
refusal names the product feature the product does not hold."""
import product_feature
from product_use_case import change

MARKS = {"mark": "marked", "unmark": "unmarked"}


def cmd_mark(args):
    mark = MARKS[args.cmd]
    change(args.root, "spec %s feature: %s" % (args.cmd, args.product_feature), product_feature.mark_feature,
           args.product_feature, mark)
    print("the product feature %s is %s" % (args.product_feature, mark))
    return 0


def add_parsers(sub):
    for verb, words in (("mark", ("mark a product feature for implementation: each ready item that moves it forward "
                                  "may be built")),
                        ("unmark", "take back the mark of a product feature")):
        what = sub.add_parser(verb, help=words).add_subparsers(dest="what", required=True)
        what.add_parser("feature", help=words).add_argument("product_feature", metavar="product feature",
                                                            help="the product feature's id")


COMMANDS = {"mark": cmd_mark, "unmark": cmd_mark}
