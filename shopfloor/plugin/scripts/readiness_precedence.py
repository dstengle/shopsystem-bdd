"""The precedence pairs of `spec logic` (spec_solve_precedence) an item's lines are in, as the readiness bar reads them
(items r135-r138, i1522): a line of the item with every If line over it, and a line that is not the item's with every
If line of the item over it; a pair of which neither line is the item's is not read. An If line that covers the line
it takes precedence over (spec_solve_cover) leaves it no case, so it could never apply: a reason. Any other pair is
said beside the bar's warnings."""
import spec_solve_cover
import spec_solve_precedence


def pairs(findings, mine):
    """[(requirement, [each If line over it])] of the findings' pairs that the item's lines `mine` are in."""
    found = [(w, [i for i in over if w in mine or i in mine]) for w, over in spec_solve_precedence.of(findings)]
    return [(w, over) for w, over in found if over]


def read(copy, findings, mine):
    """(reasons, notes): each line an If line covers, naming both, and each other pair, in the order of the lines."""
    over = pairs(findings, mine)
    covered = spec_solve_cover.covering(copy, over)
    reasons = ["%s could never apply: the If line%s %s take%s precedence over it on its trigger and hold%s in its every "
               "state" % (w, "" if len(by) == 1 else "s", ", ".join(by), *["s" if len(by) == 1 else ""] * 2)
               for w, by in covered]
    return reasons, spec_solve_precedence.said(spec_solve_precedence.Findings(precedence=over))
