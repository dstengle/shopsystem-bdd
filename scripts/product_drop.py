"""The product's declarations taken back (b795, product r45-r57): a job unassigned from the bounded context that holds
it (`unassign`), and a job, a product actor, a subdomain or a bounded context dropped from the product (`drop_job`,
`drop_actor`, `drop_subdomain`, `drop_context`), in the product dict of product_layer, kept by the store the caller
gives (product_store's). Nothing is dropped while something still refers to it: a job a job needs is refused naming
that job, one a bounded context holds naming the bounded context, one a subdomain serves naming the subdomain; a
product actor a job has (among its actors or in its job statement) naming the job, one a bounded context maps naming
the bounded context; a subdomain a bounded context addresses naming the bounded context; a bounded context that holds
a job naming the job. A job unassigned from a bounded context that does not hold it is refused naming the job; a drop
of what the product does not hold is refused naming it (b812, product r64-r67), the reason `<what> outside the
product`, and a bounded context whose id is not of the context id form naming the id (r63)."""
from model_product import name_of
from plumbing.shop_refused import Refused
from product_layer import FORM
from product_map import conformed


def outside(product, job):
    """Refused naming `job`, with the reason `job outside the product`, when the product has no job of its name
    (`name_of`; r90, r91)."""
    if name_of(job) not in {name_of(j) for j in product.get("jobs", {})}:
        raise Refused("{names} %s is a job outside the product: spec job declares one" % job,
                      reason="job outside the product", names=["parameter:job"])


def unassign(product, job, context):
    """The product with `job` out of the jobs of the bounded context `context`; refused naming the job when it is no
    job of the product, compared by its name (`outside`, b842, r90), or the bounded context does not hold it."""
    outside(product, job)
    held = product.get("contexts", {})
    entry = held.get(context, {})
    if job not in entry.get("jobs", []):
        raise Refused("{names} %s is not assigned to the bounded context %s" % (job, context),
                      reason="job not assigned to the bounded context", names=["parameter:job"])
    jobs = [j for j in entry["jobs"] if j != job]
    entry = {k: v for k, v in entry.items() if k != "jobs"} | ({"jobs": jobs} if jobs else {})
    return {**product, "contexts": {**held, context: entry}}


def _held(held, ident, what):
    """`ident` when the product holds it among `held`; else refused naming it, the parameter `what`."""
    if ident not in held:
        raise Refused("{names} %s is no %s of the product" % (ident, what), reason="%s outside the product" % what,
                      names=["parameter:%s" % what])


def _free(found):
    """Refused naming everything that still refers to what is dropped: `found`, each its reason, its name and what to
    do of it, the refusal's reason the first's (b842, r92-r95)."""
    if found:
        raise Refused("; ".join(said for _, _, said in found), reason=found[0][0], names=[name for _, name, _ in found])


def drop_job(product, job):
    """The product without the job `job`; refused as above."""
    _held(product.get("jobs", {}), job, "job")
    found = [("job a job needs", "job:%s" % other,
              "the job %s needs %s: drop it first, or declare it again without the need" % (other, job))
             for other, entry in product.get("jobs", {}).items() if job in entry.get("needs", [])]
    found += [("job a bounded context holds", "bounded context:%s" % context,
               "the bounded context %s holds the job %s: unassign it first" % (context, job))
              for context, entry in product.get("contexts", {}).items() if job in entry.get("jobs", [])]
    found += [("job a subdomain serves", "subdomain:%s" % subdomain,
               "the subdomain %s serves the job %s: declare it again without the job first" % (subdomain, job))
              for subdomain, entry in product.get("subdomains", {}).items() if job in entry.get("serves", [])]
    _free(found)
    return {**product, "jobs": {k: v for k, v in product.get("jobs", {}).items() if k != job}}


def _speaker(statement):
    found = FORM.fullmatch((statement or "").strip())
    return found and found["actor"]


def drop_actor(product, actor):
    """The product without the product actor `actor`; refused as above."""
    _held(product.get("actors", []), actor, "product actor")
    found = [("product actor of a job", "job:%s" % job,
              "the job %s has the product actor %r: declare it again without it, or drop it first" % (job, actor))
             for job, entry in product.get("jobs", {}).items()
             if actor in entry.get("actors", []) or _speaker(entry.get("statement")) == actor]
    found += [("product actor a bounded context holds", "bounded context:%s" % context,
               "the bounded context %s maps the product actor %r: drop it first, its jobs unassigned, and declare it "
               "again" % (context, actor))
              for context, entry in product.get("contexts", {}).items() if actor in entry.get("actors", {})]
    _free(found)
    return {**product, "actors": [a for a in product.get("actors", []) if a != actor]}


def drop_subdomain(product, subdomain):
    """The product without the subdomain `subdomain`; refused as above."""
    _held(product.get("subdomains", {}), subdomain, "subdomain")
    for context, entry in product.get("contexts", {}).items():
        if subdomain in entry.get("addresses", []):
            raise Refused("the bounded context {names} addresses the subdomain %s: declare it again without it, or "
                          "with another subdomain when it addresses no other, or drop it first" % subdomain,
                          reason="subdomain a bounded context addresses", names=["bounded context:%s" % context])
    return {**product, "subdomains": {k: v for k, v in product.get("subdomains", {}).items() if k != subdomain}}


def drop_context(product, context):
    """The product without the bounded context `context`; refused as above, and naming the id when it is not of the
    context id form (product_map's `conformed`, b812, product r63)."""
    conformed(context, "parameter:bounded context")
    _held(product.get("contexts", {}), context, "bounded context")
    jobs = product.get("contexts", {}).get(context, {}).get("jobs", [])
    if jobs:
        raise Refused("the bounded context %s holds the job {names}: unassign it first" % context,
                      reason="bounded context that holds a job", names=["job:%s" % jobs[0]])
    return {**product, "contexts": {k: v for k, v in product.get("contexts", {}).items() if k != context}}
