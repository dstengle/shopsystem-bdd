"""The rework of a superseded design-decision (product r148-r150, i1698; decision 0219): when the person enters a
design-decision over another, what cites the one superseded (decision_cited) is named, and for each use case that
cites it, each job it serves gets a slice that reworks it, its entry use case that use case, by its name, and the
bounded context that holds it, `unmarked` and `open` (product_slice's `declare_slice`), so that the rework runs
through the same slice, context and batch runs; the person, or a goal run, marks it. A superseded decision no use
case cites has no slice kept, and is named. Every slice of one decision is kept in one commit of the product file
(product_use_case); a slice the product refuses (its job or its bounded context none of the product's) is named with
why, and the others kept.

`found(root, refs)` reads the citations before the new decision is written, so that a backlog or a product file that
does not read refuses the request before anything is; `rework(root, found)` declares the slices and gives the lines
`work decision` prints."""
import re

import decision_amend
import decision_cited
import product_slice
import product_use_case
from plumbing.shop_refused import Refused

KINDS = (("requirements", "requirement"), ("items", "item"), ("design-decisions", "design-decision"))


def found(root, refs):
    """[(the superseded decision's id, what cites it)] of each decision `refs` names (decision_write's checks)."""
    out = []
    for ref in refs:
        path, rel, data = decision_amend.found(root, ref, "supersedes")
        decision_amend.in_force(rel, data, "superseded")
        out.append((data.get("id"), decision_cited.cited(root, path)))
    return out


def words(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")


def slice_id(old, use_case, job):
    """The rework slice's id: of the decision's last part, the use case's id and the job's name, in the slice id form."""
    return "-".join(("rework", words(old.rpartition("/")[2]), words(use_case), words(job.rpartition("/")[2])))


def _named(old, cites):
    lines = ["%s superseded" % old]
    lines += ["  cited by the %s %s" % (kind, it) for key, kind in KINDS for it in cites[key]]
    lines += ["  cited by the use case %s of the bounded context %s" % (entry.get("name") or ident, entry.get("context"))
              for ident, entry in cites["use cases"]]
    return lines


def _declared(product, old, cites, lines):
    for ident, entry in cites["use cases"]:
        for job in entry.get("serves", []):
            sid, name, context = slice_id(old, ident, job), entry.get("name") or ident, entry.get("context")
            try:
                product = product_slice.declare_slice(product, sid, job, name, context, reworks=old)
            except Refused as why:
                lines.append("  no slice of the use case %s for the job %s: %s" % (name, job, why))
                continue
            lines.append("  declared the slice %s, unmarked and open, that reworks %s with the job %s and the use case "
                         "name %s and the bounded context %s" % (sid, old, job, name, context))
    return product


def rework(root, found):
    """The lines naming what cites each superseded decision and each rework slice declared, its slices kept."""
    lines = []
    for old, cites in found:
        lines += _named(old, cites)
        if not cites["use cases"]:
            lines.append("  no use case cites %s: no slice declared" % old)
            continue
        declared = []
        product_use_case.change(root, "spec slice: the rework of %s" % old,
                                lambda product: _declared(product, old, cites, declared))
        lines += declared
    return lines
