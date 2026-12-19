"""`spec compose <line form>` (composition r1-r3): the requirement spec_compose makes of a line form, then its logical
form, the two and its tree the content of a `returned` response (the envelope under `--json`). spec_compose, which
reads the grammar, is imported by the command alone, so that `spec` builds its parser without it."""
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused


def cmd(args):
    import spec_gf
    import spec_grammar4
    if not spec_grammar4.marked(args.root):
        raise Refused("spec compose writes grammar 4: spec/index.md does not say `language: codified-2`; run "
                      "`shop migrate upgrade`", reason="context of no codified language")
    import spec_compose
    try:
        made = spec_compose.compose(args.root, args.form)
    except (ImportError, spec_gf.GrammarError) as err:
        raise Refused("grammar 4 could not be built: %s" % err, names=getattr(err, "names", ())) from None
    if not args.json:
        print("%s\n\n%s" % (made.requirement, made.form.rstrip("\n")))
    return Response("returned", {"requirement": made.requirement, "tree": made.tree, "logical form": made.form})


def add_parser(sub):
    p = sub.add_parser("compose", help="compose a requirement line from a form of flat slots, writing nothing")
    p.add_argument("form", metavar="line form", help="the form, a JSON object of its slots: condition thing with "
                   "condition value (and condition attribute) or condition state, all optional; trigger actor, trigger "
                   "verb, trigger object; response service, response verb, response object")


COMMANDS = {"compose": cmd}
