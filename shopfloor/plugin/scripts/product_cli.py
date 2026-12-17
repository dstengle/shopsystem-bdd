"""`spec product <id> --purpose <text>`, `spec actor <product actor>` and `spec job <id> [--actor <a> ...] --statement
<text> [--needs <j> ...]` (b602, product r1-r7), `spec subdomain <id> --type <t> [--serves <j> ...]` and `spec context
<id> --addresses <s> ... [--shop <shop>]` (b642, product r15, r19, r98-r102) and `spec slice <id> --job <j>
--use-case <u> --context <c>` (i1687, r122, r123): the product service's operations declare, declare actor, declare
job, declare subdomain, declare context and declare slice requested on the command line, each product_layer's,
product_map's or product_slice's, which product_use_case's `change` loads the product for and keeps, and what is kept
printed. A refusal names the parameter, which the CLI adapter spells as its option (`--statement`, `--actor`,
`--needs`, `--type`, `--serves`, `--addresses`, `--job`, `--use-case`, `--context`: their dests are the parameters'
names)."""
import product_layer
import product_map
import product_slice
from product_use_case import change


def cmd_product(args):
    change(args.root, "spec product: %s" % args.id, product_layer.declare, args.id, args.purpose)
    print("declared the product %s" % args.id)
    return 0


def cmd_actor(args):
    change(args.root, "spec actor: %s" % args.product_actor, product_layer.declare_actor, args.product_actor)
    print("declared the product actor %s" % args.product_actor)
    return 0


def cmd_job(args):
    change(args.root, "spec job: %s" % args.id, product_layer.declare_job, args.id, args.product_actor or [],
           args.job_statement, args.need or [])
    print("declared the job %s" % args.id)
    return 0


def cmd_subdomain(args):
    change(args.root, "spec subdomain: %s" % args.id, product_map.declare_subdomain, args.id, args.subdomain_type,
           args.job or [])
    print("declared the subdomain %s" % args.id)
    return 0


def cmd_context(args):
    change(args.root, "spec context: %s" % args.id, product_map.declare_context, args.id, args.subdomain or [],
           args.shop)
    print("declared the bounded context %s%s" % (args.id, " kept by %s" % args.shop if args.shop else
                                                 ", a third-party provider"))
    return 0


def cmd_slice(args):
    change(args.root, "spec slice: %s" % args.id, product_slice.declare_slice, args.id, args.job,
           args.use_case_name, args.bounded_context)
    print("declared the slice %s of the job %s, entered by %s in %s, unmarked" % (
        args.id, args.job, args.use_case_name, args.bounded_context))
    return 0


def add_parsers(sub):
    p = sub.add_parser("product", help="declare the product this bounded context belongs to: its id and purpose")
    p.add_argument("id", help="the product's id, as missingmass.io/shopsystem")
    p.add_argument("--purpose", required=True, metavar="<text>", help="what the product is for, one sentence")
    a = sub.add_parser("actor", help="declare an actor of the product, one it serves")
    a.add_argument("product_actor", metavar="actor", help="the actor, as 'the developer'")
    j = sub.add_parser("job", help="declare a job to be done of the product, or declare it again")
    j.add_argument("id", help="the job's id, lower-case words joined by hyphens, as keep-notes")
    j.add_argument("--actor", dest="product_actor", action="append", metavar="<actor>",
                   help="an actor of the product the job is for")
    j.add_argument("--statement", dest="job_statement", required=True, metavar="<text>",
                   help="the job statement: When <situation>, <actor> wants <motivation>, so they can <outcome>.")
    j.add_argument("--needs", dest="need", action="append", metavar="<job>",
                   help="a job of the product this job needs done first")

    s = sub.add_parser("subdomain", help="declare a subdomain of the product with its type and the jobs it serves")
    s.add_argument("id", help="the subdomain's id, as specification")
    s.add_argument("--type", dest="subdomain_type", required=True, metavar="<type>",
                   help="the subdomain type: core, supporting or generic")
    s.add_argument("--serves", dest="job", action="append", metavar="<job>",
                   help="a job of the product the subdomain serves")
    c = sub.add_parser("context", help="declare a bounded context of the product's domain map")
    c.add_argument("id", help="the bounded context's id, under the product's id")
    c.add_argument("--addresses", dest="subdomain", action="append", metavar="<subdomain>",
                   help="a subdomain of the product it addresses, one or more")
    c.add_argument("--shop", metavar="<shop>", help="the shop that keeps it; none for a third-party provider")
    f = sub.add_parser("slice", help="declare a slice of a job: its entry use case and the bounded context that holds "
                                     "it, unmarked, or declare it again")
    f.add_argument("id", nargs="?", help="the slice's id, lower-case words joined by hyphens, as add-a-note")
    f.add_argument("--job", metavar="<job>", help="the job of the product it is a slice of")
    f.add_argument("--use-case", dest="use_case_name", metavar="<use case>",
                   help="the name of its entry use case, a command or a query, as backlog.idea")
    f.add_argument("--context", dest="bounded_context", metavar="<bounded context>",
                   help="the bounded context of the product that holds the entry use case")


COMMANDS = {"product": cmd_product, "actor": cmd_actor, "job": cmd_job, "subdomain": cmd_subdomain,
            "context": cmd_context, "slice": cmd_slice}
