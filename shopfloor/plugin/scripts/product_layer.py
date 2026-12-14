"""The product a bounded context belongs to (b602, product r1-r7; decisions 0141, 0142): its id and purpose, its
actors and its jobs to be done, each job with its id, its actors, its job statement and the jobs it needs. A product
is a dict `{"id", "purpose", "actors": [...], "jobs": {id: {"actors", "statement", "needs"}}}`, read and kept by the
store the caller gives (product_store's). `declare` keeps the product's id and purpose, `declare_actor` an actor,
`declare_job` a job, a job declared again in place of the one of its id (its other keys kept, b673). A job is refused, naming the business
reference, when its id is not of the job id form (`WORDS`: lower-case words joined by hyphens, as `keep-notes`; checked
first, b842, r89; a job kept already under another id is still read), it has no product actor or one the product does
not hold (checked next, b813), its statement is not of the job statement form (`conforms`, its form only), the product actor its
statement mentions is not the product's or not one of the job's actors (b798), an actor of it is not the product's, a need of it is no job the product holds, or a need depends on the job, directly or through the jobs
it needs (`depends`), so that needs never close a cycle. The product is refused, naming the id, when its id is not of
the product id form (`IDENT`: a dotted domain, then a path, as `example.org/notes`) or it has an id and is declared
with another (b827, r70, r71); an actor when the product has no id yet, naming the product file (`identified`, which
product_map's subdomains and bounded contexts call too; r74), or when it is not of the product actor form (`ACTOR`: `the`
and a noun, as `the writer`), naming it. It reads and writes no file: product_use_case loads the product and keeps it."""
import re

from plumbing import layout
from plumbing.shop_refused import Refused

# the product as the product file form names it, a name alone: no folder is read for it (i1545, decision 0208)
REL = layout.default().product.as_posix()
# the job statement form: When <situation>, <actor> wants <motivation>, so they can <outcome>. The situation may hold
# commas (b674): the statement splits at the last ", <actor> wants" before ", so they can", an actor of no comma; a
# situation of one character is one too (b798).
FORM = re.compile(r"When (?P<situation>\S(?:(?:(?!, so they can ).)*\S)?), (?P<actor>\S[^,]*?) wants "
                  r"(?P<motivation>\S.*?), so they can (?P<outcome>\S.*)\.")
SAID = "When <situation>, <actor> wants <motivation>, so they can <outcome>."
# the product id form: a dotted domain, then a path, as the context id form (migrate init's FORM) has them (b827)
IDENT = re.compile(r"[a-z0-9-]+(\.[a-z0-9-]+)+(/[A-Za-z0-9][A-Za-z0-9._-]*)+")
# the product actor form: `the` and a noun of one word or more, as `the writer` (b827)
ACTOR = re.compile(r"the( [A-Za-z0-9][A-Za-z0-9-]*)+")
# the job id form (b842), and the subdomain id form (b827): lower-case words joined by hyphens, as keep-notes
WORDS = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def empty():
    return {"id": None, "purpose": None, "actors": [], "jobs": {}}


def name_of(job):
    """A job's name: the last part of its id, as product_trace's `name_of` reads it."""
    return str(job).strip().rpartition("/")[2]


def conforms(statement):
    """Whether a job statement is of the job statement form."""
    return FORM.fullmatch(statement.strip()) is not None


def depends(jobs, need, job):
    """Whether the job `need` depends on `job`: it is the job, or needs it, directly or through the jobs it needs."""
    seen, todo = set(), [need]
    while todo:
        found = todo.pop()
        if found == job:
            return True
        if found not in seen:
            seen.add(found)
            todo.extend(jobs.get(found, {}).get("needs", []))
    return False


def declare(product, ident, purpose):
    """The product with its id and purpose, its actors and jobs kept; refused naming the id when it is not of the
    product id form or the product has another (r70, r71)."""
    if not IDENT.fullmatch(ident):
        raise Refused("{names} %s is not of the product id form: a dotted domain, then a path, as example.org/notes"
                      % ident, reason="id not in the product id form", names=["parameter:id"])
    if product.get("id") and product["id"] != ident:
        raise Refused("{names} %s is not the product's id %s: a product keeps the id it was declared with" % (
            ident, product["id"]), reason="id other than the product's id", names=["parameter:id"])
    return {**product, "id": ident, "purpose": purpose}


def identified(product):
    """Refused naming the product file while the product has no id (r74, r87, r88)."""
    if not product.get("id"):
        raise Refused("{names} holds a product with no id: declare it first with spec product <id>",
                      reason="product with no id", names=["file:%s" % REL])


def declare_actor(product, actor):
    """The product with the actor among its actors (kept once); refused naming the product file while the product has
    no id (r74), and naming the actor when it is not of the product actor form."""
    identified(product)
    if not ACTOR.fullmatch(actor):
        raise Refused("{names} %r is not of the product actor form: the and a noun, as 'the writer'" % actor,
                      reason="product actor not in the product actor form", names=["parameter:product actor"])
    actors = product["actors"] if actor in product["actors"] else product["actors"] + [actor]
    return {**product, "actors": actors}


def declare_job(product, ident, actors, statement, needs):
    """The product with the job of `ident`; refused naming the id, the job statement, an actor or a need as above, the
    id first (r89), then the product actor: a job with none, or with one the product does not hold (b813)."""
    if not WORDS.fullmatch(ident):
        raise Refused("{names} %s is not of the job id form: lower-case words joined by hyphens, as keep-notes" % ident,
                      reason="id not in the job id form", names=["parameter:id"])
    if not actors:
        raise Refused("a job is declared with its product actor: give {names}, an actor of the product",
                      reason="product actor outside the product", names=["parameter:product actor"])
    for actor in actors:
        if actor not in product["actors"]:
            raise Refused("{names} %r is no actor of the product" % actor, reason="product actor outside the product",
                          names=["parameter:product actor"])
    if not conforms(statement):
        raise Refused("{names} %r is not of the job statement form %s" % (statement, SAID),
                      reason="job statement not in the job statement form", names=["parameter:job statement"])
    said = FORM.fullmatch(statement.strip())["actor"]
    if said not in product["actors"]:
        raise Refused("the job statement mentions %r, no actor of the product: declare it with spec actor, then give it "
                      "as {names}" % said, reason="product actor outside the product", names=["parameter:product actor"])
    if said not in actors:
        raise Refused("{names} %r mentions the product actor %r, not the job's %s" % (
            statement.strip(), said, ", ".join(repr(a) for a in actors)),
            reason="job statement mentioning another product actor", names=["parameter:job statement"])
    for need in needs:
        if need not in product["jobs"]:
            raise Refused("{names} %s is no job of the product" % need, reason="need outside the product",
                          names=["parameter:need"])
    for need in needs:
        if depends(product["jobs"], need, ident):
            raise Refused("{names} %s depends on the job %s, so the needs would close a cycle" % (need, ident),
                          reason="need that depends on the job", names=["parameter:need"])
    job = {"actors": list(dict.fromkeys(actors)), "statement": statement.strip(), "needs": list(dict.fromkeys(needs))}
    return {**product, "jobs": {**product["jobs"], ident: {**product["jobs"].get(ident, {}), **job}}}
