"""`spec compose <line form>` (composition r1-r3, r6-r12, r17-r19, r24, r26-r29, r31, r32, r34-r36, r40-r45): the requirement spec_compose
makes of a line form, then its logical form, the two and its tree the content of a `returned` response (the envelope under
`--json`); and `spec slots <line form>` (r4, r5, r14-r16, r25, r30, r33, r37-r39, r46): each form slot spec_compose_slots lists, with its
necessity and what it accepts. Both modules, which read the grammar, are imported by the commands alone, so that
`spec` builds its parser without them."""
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused


def _marked(args, does):
    import spec_grammar4
    if not spec_grammar4.marked(args.root):
        raise Refused("spec %s grammar 4: spec/index.md does not say `language: codified-2`; run "
                      "`shop migrate upgrade`" % does, reason="context of no codified language")


def _made(args, make):
    """What `make` gives of the form, refused where grammar 4 cannot be built."""
    import spec_gf
    try:
        return make(args.root, args.form)
    except (ImportError, spec_gf.GrammarError) as err:
        raise Refused("grammar 4 could not be built: %s" % err, names=getattr(err, "names", ())) from None


def cmd(args):
    _marked(args, "compose writes")
    import spec_compose
    made = _made(args, spec_compose.compose)
    if not args.json:
        print("%s\n\n%s" % (made.requirement, made.form.rstrip("\n")))
    return Response("returned", {"requirement": made.requirement, "tree": made.tree, "logical form": made.form})


def cmd_slots(args):
    _marked(args, "slots reads")
    import spec_compose_slots
    slots = _made(args, spec_compose_slots.slots)
    if not args.json:
        for s in slots:
            print("%s (%s): %s" % (s.name, s.necessity, ", ".join(s.accepts) or "nothing"))
    return Response("returned", {"form slots": [{"form slot": s.name, "necessity": s.necessity, "accepts": s.accepts}
                                                for s in slots]})


def add_parser(sub):
    p = sub.add_parser("compose", help="compose a requirement line from a form of flat slots, writing nothing")
    p.add_argument("form", metavar="line form", help="the form, a JSON object of its slots: condition thing with "
                   "condition value (and condition attribute) or condition state, condition member "
                   "(what the thing holds) or condition container (what it is in) with its determiner, condition comparison with a list of "
                   "values, condition compared thing or condition count, and condition negation, each again "
                   "as second condition thing and so on, all optional; trigger actor, trigger verb, "
                   "trigger object, and parameter with parameter value; response service, response verb, response "
                   "object, or the setting or refusal slots in the act's place; response negation, the second act's "
                   "slots and each thing's owner; beside a thing, its owner or a second object its determiner "
                   "(response object determiner) and its clause, whose value (and whose attribute) or relation with related thing; response "
                   "object order attribute and response object order direction; trigger second "
                   "object and response second object, what a verb's "
                   "frame takes after a fixed word; second to fourth parameters and a missing parameter; a list of things "
                   "in response object, second object, refusal object, their owners or missing parameter; `spec slots "
                   "{}` lists them all")
    p = sub.add_parser("slots", help="list the slots of a line form, each with whether it is optional and every "
                       "element it accepts, writing nothing")
    p.add_argument("form", metavar="line form", help="the form as far as it is filled, a JSON object of its slots, {} "
                   "for an empty one: a slot it fills narrows what the slots after it accept")


COMMANDS = {"compose": cmd, "slots": cmd_slots}
