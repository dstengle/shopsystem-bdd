"""`spec mark slice <slice> [--mode involved|delegated]`, `spec unmark slice <slice>` and `spec mode
job|slice|transaction <it> --mode involved|delegated` (i1687, i1689, i1694, i1716, i1717, product r119-r121, r152,
r154-r158, r166, context-runs r44, r45; decisions 0218, 0219, 0220): the product service's operations mark slice,
unmark slice, change mode and change slice mode requested on the command line, product_slice's `mark_slice`,
`mode_job` and `mode_slice`, which product_use_case's `change` loads the product for and keeps, and what is set
printed; the context service's change mode, the mode of a transaction the bounded context received, kept by
context_runs. A slice marked is marked with the mode given, `involved` without one, and then run (product_run): a
delegated one designed first, the transaction for its entry use case opened to the bounded context that holds it, its
state read until it is delivered, each node run printed, and the slice closed; a countered or withdrawn transaction
or a design that fails refuses the run, the slice left open, naming the slice. A refusal names the slice or the job
the product does not hold.

`spec mark requirement <capability>#r<n>` (i1869, checking r266-r268) is the specification service's mark requirement:
spec_unbuilt's `mark_requirement` in the context folder the command runs in, nothing committed."""
import context_runs
import product_run
import product_slice
import spec_unbuilt
from product_use_case import change

MARKS = {"mark": "marked", "unmark": "unmarked"}
MODES = ("involved", "delegated")
DEFAULT_MODE = "involved"


def cmd_mark(args):
    if args.what == "requirement":
        spec_unbuilt.mark_requirement(args.root, args.requirement)
        print("the requirement %s is built" % args.requirement)
        return 0
    mark = MARKS[args.cmd]
    mode = (getattr(args, "mode", None) or DEFAULT_MODE) if args.cmd == "mark" else None
    change(args.root, "spec %s slice: %s" % (args.cmd, args.slice), product_slice.mark_slice, args.slice, mark, mode)
    print("the slice %s is %s%s" % (args.slice, mark, ", %s" % mode if mode else ""), flush=True)
    if args.cmd == "mark":
        product_run.run(args.root, args.slice, said=lambda text: print(text, flush=True))
    return 0


def cmd_mode(args):
    if args.what == "transaction":      # the context service's change mode, kept by context_runs (context-runs r44, r45)
        print("the transaction %s is %s" % (args.it, context_runs.set_mode(args.root, args.it, args.mode)), flush=True)
        return 0
    operation = product_slice.mode_job if args.what == "job" else product_slice.mode_slice
    change(args.root, "spec mode %s: %s %s" % (args.what, args.it, args.mode), operation, args.it, args.mode)
    print("the %s %s is %s%s" % (args.what, args.it, args.mode,
                                 ", and each open slice of it" if args.what == "job" else ""), flush=True)
    return 0


def add_parsers(sub):
    for verb, words in (("mark", ("mark a slice of a job for building and run it, until the transaction it opens for "
                                  "its entry use case is delivered")),
                        ("unmark", "take back the mark of a slice")):
        both = words + "; or mark a requirement as built" if verb == "mark" else words
        what = sub.add_parser(verb, help=both).add_subparsers(dest="what", required=True)
        s = what.add_parser("slice", help=words)
        s.add_argument("slice", help="the slice's id")
        if verb == "mark":
            s.add_argument("--mode", choices=MODES, help="whether its run is involved or delegated (involved by default)")
            r = what.add_parser("requirement", help="mark a requirement as built: take its id out of the unbuilt: line "
                                                    "of its capability's file, committing nothing")
            r.add_argument("requirement", help="the requirement's id <capability>#r<n>")
    words = ("make the run of a job (and each open slice of it), of a slice or of a transaction this bounded context "
             "received involved or delegated")
    what = sub.add_parser("mode", help=words).add_subparsers(dest="what", required=True)
    for kind in ("job", "slice", "transaction"):
        m = what.add_parser(kind, help="make the run of a %s involved or delegated" % kind)
        m.add_argument("it", metavar=kind, help="the %s's id" % kind)
        m.add_argument("--mode", required=True, choices=MODES, help="involved or delegated")


COMMANDS = {"mark": cmd_mark, "unmark": cmd_mark, "mode": cmd_mode}
