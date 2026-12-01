"""`spec assign <job> --to <bounded context>`, `spec reassign <job> --to <bounded context>` (b677, product r79-r86) and
`spec plays <product actor> --in <bounded context> --as <actor>` (b675, product r22-r25): the product service's
operations assign, reassign and map requested on the command line, product_assign's over the product product_store
keeps, committed, and what is kept printed. A refusal names the parameter, which the CLI adapter spells as its option
or positional (the dests are the parameters' names)."""
from pathlib import Path

import product_assign
import product_store


def cmd_assign(args):
    product = product_assign.assign(product_store.read(args.root), args.job, args.bounded_context)
    product_store.kept(args.root, product, "spec assign: %s to %s" % (args.job, args.bounded_context))
    print("assigned the job %s to the bounded context %s" % (args.job, args.bounded_context))
    return 0


def cmd_reassign(args):
    product = product_assign.reassign(product_store.read(args.root), args.job, args.bounded_context)
    product_store.kept(args.root, product, "spec reassign: %s to %s" % (args.job, args.bounded_context))
    print("reassigned the job %s to the bounded context %s" % (args.job, args.bounded_context))
    return 0


def cmd_plays(args):
    product = product_assign.map_actor(product_store.read(args.root), args.product_actor, args.bounded_context,
                                       args.actor, here(args.root))
    product_store.kept(args.root, product, "spec plays: %s in %s" % (args.product_actor, args.bounded_context))
    print("mapped the product actor %s to %s in the bounded context %s" % (args.product_actor, args.actor,
                                                                           args.bounded_context))
    return 0


def here(root):
    """This bounded context's id and the actors its domain model holds, or None when spec/index.md names none."""
    import domain_model
    from plumbing import shop_files
    if not (Path(root) / "spec" / "index.md").is_file():
        return None
    return "bounded-context/" + shop_files.context_path(root), set(domain_model.load(root).actors)


def add_parsers(sub):
    a = sub.add_parser("assign", help="assign a job of the product to the one bounded context that serves it")
    a.add_argument("job", help="the job's id")
    a.add_argument("--to", dest="bounded_context", required=True, help="the bounded context's id")
    r = sub.add_parser("reassign", help="move a job to another bounded context, its holder kept as an earlier assignment")
    r.add_argument("job", help="the job's id")
    r.add_argument("--to", dest="bounded_context", required=True, help="the id of the bounded context it is moved to")
    p = sub.add_parser("plays", help="map a product actor to the actor a bounded context's model calls it by")
    p.add_argument("product_actor", metavar="product actor", help="the product actor, as 'the developer'")
    p.add_argument("--in", dest="bounded_context", required=True, help="the bounded context's id")
    p.add_argument("--as", dest="actor", required=True, help="the actor of the bounded context, as 'the person'")


COMMANDS = {"assign": cmd_assign, "reassign": cmd_reassign, "plays": cmd_plays}
