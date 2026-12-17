"""`spec order slice --slice <slice> --after <earlier slice>` and `spec pursue --job <job> [--mode involved|delegated]`
(i1696, i1694, i1717, product r142-r147, r154, r164, r165; decisions 0219, 0220): the product service's order slice,
product_slice's `order_slice`, which product_use_case's `change` loads the product for and keeps, the earlier slice
printed; and its pursue, the goal run of the job (product_pursue), the job and each open slice of it set to the mode
given, `involved` without one, then a slice run for each open slice of the job, those that wait for no earlier slice
at once, each step printed, ending done once no slice of the job is open, else refused naming each slice whose run
ended open."""
import product_pursue
import product_slice
from product_use_case import change


def cmd_order(args):
    change(args.root, "spec order slice: %s after %s" % (args.slice, args.after), product_slice.order_slice,
           args.slice, args.after)
    print("the slice %s comes after the earlier slice %s" % (args.slice, args.after), flush=True)
    return 0


def cmd_pursue(args):
    product_pursue.pursue(args.root, args.job, mode=args.mode or product_pursue.DEFAULT_MODE,
                          said=lambda text: print(text, flush=True))
    return 0


def add_parsers(sub):
    words = "order a slice of a job after an earlier slice of it, which a goal run of the job closes first"
    order = sub.add_parser("order", help=words).add_subparsers(dest="what", required=True)
    o = order.add_parser("slice", help=words)
    o.add_argument("--slice", required=True, help="the slice's id")
    o.add_argument("--after", required=True, metavar="EARLIER_SLICE", help="the id of the earlier slice")
    p = sub.add_parser("pursue", help=("run the goal run of a job: each open slice of it run, those that wait for no "
                                       "earlier slice at once, until no slice of it is open"))
    p.add_argument("--job", required=True, help="the job's id")
    p.add_argument("--mode", choices=("involved", "delegated"),
                   help="whether the goal run and each open slice of the job is involved or delegated (involved by "
                        "default)")


COMMANDS = {"order": cmd_order, "pursue": cmd_pursue}
