"""The product's domain map, its jobs and actors placed (b675, product r22-r25; decisions 0140, 0141): a job assigned
to the one bounded context whose capabilities serve it (`assign`), kept under the context's `jobs`, a job moved from
its holder to another bounded context (`reassign`, b677, r79-r86), the holder kept last in the job's `earlier`, which
no check reads, and a product actor mapped to the actor a bounded context's model calls it by (`map_actor`), kept
under the context's `actors` as `{product actor: actor}`, in the product dict of product_layer (its `contexts`,
product_map's), kept by the store the caller gives (product_store's). A job is assigned once: one a bounded context
holds already is refused naming the job; one no bounded context holds is not reassigned, the job named, and one is not
reassigned to the bounded context that holds it, which is named; a bounded context whose id is not of the context id
form (product_map's `conformed`, b793) is refused naming the id, and one the product does not hold naming the bounded
context; a job the product does not declare is refused naming the job (b809); a product actor the product does not
hold is refused naming it, and so is a mapping in a bounded context whose id is not of the context id form, naming the
id, in one the product does not hold, naming the bounded context (b824), or in this bounded context to an actor its
domain model does not hold, naming the actor (b798)."""
from plumbing.shop_refused import Refused
from product_map import conformed


def _placed(product, job, context):
    """The bounded contexts that hold `job`, which may be placed in the bounded context `context`; refused naming the
    id when it is not of the context id form, the bounded context when the product does not hold it, and the job when
    it is no job of the product (b809)."""
    conformed(context, "parameter:bounded context")
    held = product.get("contexts", {})
    if context not in held:
        raise Refused("{names} %s is no bounded context of the product" % context,
                      reason="bounded context outside the product", names=["parameter:bounded context"])
    if job not in product.get("jobs", {}):
        raise Refused("{names} %s is no job of the product" % job, reason="job outside the product",
                      names=["parameter:job"])
    return [ident for ident, entry in held.items() if job in entry.get("jobs", [])]


def assign(product, job, context):
    """The product with `job` among the jobs of the bounded context `context`; refused as `_placed`, and naming the
    job when a bounded context holds it already."""
    for ident in _placed(product, job, context):
        raise Refused("{names} %s is assigned to the bounded context %s already: move it with spec reassign"
                      % (job, ident), reason="job assigned already", names=["parameter:job"])
    held = product["contexts"]
    entry = held[context]
    return {**product, "contexts": {**held, context: {**entry, "jobs": entry.get("jobs", []) + [job]}}}


def reassign(product, job, context):
    """The product with `job` among the jobs of the bounded context `context`, out of those of its holder, which is
    kept as the job's last earlier assignment; refused as `_placed`, naming the job when no bounded context holds it
    and the bounded context when it holds the job."""
    was = _placed(product, job, context)
    if not was:
        raise Refused("{names} %s is assigned to no bounded context: assign it with spec assign" % job,
                      reason="job not assigned", names=["parameter:job"])
    if context in was:
        raise Refused("{names} %s holds the job %s already" % (context, job), reason="job assigned already",
                      names=["parameter:bounded context"])
    held = {}
    for ident, entry in product["contexts"].items():
        jobs = [j for j in entry.get("jobs", []) if j != job] + ([job] if ident == context else [])
        held[ident] = {k: v for k, v in entry.items() if k != "jobs"} | ({"jobs": jobs} if jobs else {})
    entry = product["jobs"][job]
    entry = {**entry, "earlier": entry.get("earlier", []) + was}
    return {**product, "contexts": held, "jobs": {**product["jobs"], job: entry}}


def map_actor(product, actor, context, called, here=None):
    """The product with the product actor `actor` among the actors of the bounded context `context`, called `called`
    there; refused naming the id when it is not of the context id form, the product actor when the product does not
    hold it (before the actor, b813), the bounded context when the product does not hold it (b824), and the actor
    when `context` is this bounded context, `here` (its id, the actors its domain model holds), and its domain model
    does not hold it."""
    conformed(context, "parameter:bounded context")
    if actor not in product.get("actors", []):
        raise Refused("{names} %r is no actor of the product" % actor, reason="product actor outside the product",
                      names=["parameter:product actor"])
    held = product.get("contexts", {})
    if context not in held:
        raise Refused("{names} %s is no bounded context of the product" % context,
                      reason="bounded context outside the product", names=["parameter:bounded context"])
    if here and context == here[0] and called not in here[1]:
        raise Refused("{names} %r is no actor of the domain model of %s; it holds %s" % (
            called, context, ", ".join(repr(a) for a in sorted(here[1])) or "no actor"),
            reason="actor outside the domain model", names=["parameter:actor"])
    entry = held.get(context, {})
    return {**product, "contexts": {**held, context: {**entry, "actors": {**entry.get("actors", {}), actor: called}}}}
