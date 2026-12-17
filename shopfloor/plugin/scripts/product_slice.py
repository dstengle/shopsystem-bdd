"""The slices of the product's jobs (i1687, i1689, product r119-r123, r131, r134; decisions 0216-0219): a slice of a
job, by its id, with the name of its entry use case (a command or a query, by its service.operation name) and the
bounded context that holds that use case, in the product dict of product_layer, kept by the store the caller gives
(product_store's) as `slices = {id: {"job", "use_case", "context", "mark", "status", "resolution"}}`. `declare_slice`
keeps one, `unmarked` and `open`, declared again in place of the one of its id, `unmarked` and `open` too (r134);
`mark_slice` sets its mark, `marked` or `unmarked`, as the person marks it for building (decision 0218), and its mode;
`mode_slice` and `mode_job` set the `mode` of a slice, or of a job and each open slice of it, `involved` or
`delegated` (i1694); `close_slice`
sets its status `closed` and keeps the resolution of the transaction its run opened (r131, decision 0219). A slice is refused naming the id when it has none or it is not of the slice id form (product_layer's
`WORDS`, a job's id form), the job when it has none or one the product does not hold, the use case name when it has
none, and the bounded context when it has none or one the product does not hold; a mark of a slice the product does
not hold refused naming the slice. It reads and writes no file: product_use_case loads the product and keeps it."""
import json

from plumbing.shop_refused import Refused
from product_layer import WORDS


def _given(value, parameter, words):
    if not value:
        raise Refused("a slice has %s: give {names}" % words, reason="slice with no %s" % parameter,
                      names=["parameter:%s" % parameter])


def declare_slice(product, ident, job, use_case, context, reworks=None):
    """The product with the slice of `ident` of the job `job`, of a rework the superseded design-decision it `reworks`
    (i1698, product r149); refused as above, in that order."""
    if not ident or not WORDS.fullmatch(ident):
        raise Refused("{names} %r is not of the slice id form: lower-case words joined by hyphens, as add-a-note"
                      % (ident or ""), reason="id not in the slice id form", names=["parameter:id"])
    _given(job, "job", "the job it is a slice of")
    if job not in product.get("jobs", {}):
        raise Refused("{names} %s is no job of the product: spec job declares one" % job,
                      reason="job outside the product", names=["parameter:job"])
    _given(use_case, "use case name", "the name of its entry use case")
    _given(context, "bounded context", "the bounded context that holds its entry use case")
    if context not in product.get("contexts", {}):
        raise Refused("{names} %s is no bounded context of the product: spec context declares one" % context,
                      reason="bounded context outside the product", names=["parameter:bounded context"])
    entry = {"job": job, "use_case": use_case, "context": context, "mark": "unmarked", "status": "open",
             **({"reworks": reworks} if reworks else {})}
    return {**product, "slices": {**product.get("slices", {}), ident: entry}}


def mark_slice(product, ident, mark, mode=None):
    """The product with the slice `ident`'s mark `mark` (`marked` or `unmarked`: product r119-r121) and, given one, its
    mode `mode` (r152, r166); one the product does not hold refused naming it."""
    entry = held(product, ident)
    entry = {**entry, "mark": mark, **({"mode": mode} if mode else {})}
    return {**product, "slices": {**product["slices"], ident: entry}}


def mode_slice(product, ident, mode):
    """The product with the slice `ident`'s mode `mode`, `involved` or `delegated` (r157, r158); one the product does
    not hold refused naming it."""
    entry = held(product, ident)
    return {**product, "slices": {**product["slices"], ident: {**entry, "mode": mode}}}


def mode_job(product, job, mode):
    """The product with the job `job`'s mode `mode` and that of every slice of it whose status is `open` (r154-r156,
    r164, r165); a job the product does not hold refused naming it."""
    if job not in product.get("jobs", {}):
        raise Refused("{names} %s is no job of the product: spec job declares one" % job,
                      reason="job outside the product", names=["parameter:job"])
    slices = {ident: {**entry, "mode": mode} if entry.get("job") == job and entry.get("status") == "open" else entry
              for ident, entry in product.get("slices", {}).items()}
    return {**product, "jobs": {**product["jobs"], job: {**product["jobs"][job], "mode": mode}}, "slices": slices}


def close_slice(product, ident, transaction):
    """The product with the slice `ident` `closed`, keeping the resolution of the delivered `transaction` (r131); one
    the product does not hold refused naming it."""
    entry = held(product, ident)
    resolution = transaction.get("resolution")
    kept = {"resolution": resolution if isinstance(resolution, str) else json.dumps(resolution)} if resolution else {}
    return {**product, "slices": {**product["slices"], ident: {**entry, "status": "closed", **kept}}}


def held(product, ident):
    """The slice `ident` of the product; one it does not hold refused naming it."""
    if ident not in product.get("slices", {}):
        raise Refused("{names} %s is no slice of the product: spec slice declares one" % ident,
                      reason="slice outside the product", names=["parameter:slice"])
    return product["slices"][ident]


def of_job(product, job):
    """The ids of the slices of the job `job`."""
    return [ident for ident, entry in product.get("slices", {}).items() if entry.get("job") == job]


def order_slice(product, ident, earlier):
    """The product with `earlier` kept as an earlier slice of the slice `ident` (product r142, i1696), in its `after`;
    refused naming the slice or the earlier slice the product does not hold, an earlier slice of another job, and one
    that is the slice itself or comes after it already, so that a goal run of the job never waits on a ring."""
    entry = held(product, ident)
    if earlier not in product.get("slices", {}):
        raise Refused("{names} %s is no slice of the product: spec slice declares one" % earlier,
                      reason="slice outside the product", names=["parameter:earlier slice"])
    if product["slices"][earlier].get("job") != entry.get("job"):
        raise Refused("{names} %s is a slice of the job %s, not of %s" % (
            earlier, product["slices"][earlier].get("job"), entry.get("job")),
            reason="earlier slice of another job", names=["parameter:earlier slice"])
    if earlier == ident or ident in before(product, earlier):
        raise Refused("{names} %s comes after %s already: ordering it before would make a ring" % (earlier, ident),
                      reason="earlier slice after the slice", names=["parameter:earlier slice"])
    after = [*entry.get("after", []), *([] if earlier in entry.get("after", []) else [earlier])]
    return {**product, "slices": {**product["slices"], ident: {**entry, "after": after}}}


def before(product, ident):
    """Every slice the slice `ident` comes after, its earlier slices and theirs, each once."""
    found, todo = [], list(product.get("slices", {}).get(ident, {}).get("after", []))
    while todo:
        earlier = todo.pop(0)
        if earlier not in found:
            found.append(earlier)
            todo += product.get("slices", {}).get(earlier, {}).get("after", [])
    return found


def waits_for(product, ident, closed=()):
    """The earlier slices of the slice `ident` whose status is not `closed` (nor among `closed`): while there is one,
    a goal run does not run the slice."""
    slices = product.get("slices", {})
    return [e for e in slices.get(ident, {}).get("after", [])
            if e not in closed and slices.get(e, {}).get("status") != "closed"]
