"""The product's features (i1611, product r105-r108; decisions 0206, 0209): something the product can do that a job
needs, each by its id with the jobs it serves and the use cases and queries it is made of, by name, of this bounded
context or of another, in the product dict of product_layer, kept by the store the caller gives (product_store's) as
`features = {id: {"serves", "use_cases", "queries"}}`. `declare_feature` keeps one, declared again in place of the one
of its id, keeping its mark; `mark_feature` sets its mark, `marked` or `unmarked` (product r111-r114, decision 0213:
a ready item that moves forward a marked one may be built); `drop_feature` takes one out. A product feature is refused naming the id when it has none or it is not of
the product feature id form (product_layer's `WORDS`, a job's id form), the job when it serves none or one the product
does not hold, and the product feature when it has no use case name and no query name; a drop of a product feature
the product does not hold refused naming it. It reads and writes no file: product_use_case loads the product and
keeps it."""
from plumbing.shop_refused import Refused
from product_layer import WORDS


def declare_feature(product, ident, jobs, use_cases, queries):
    """The product with the product feature of `ident`; refused as above, in that order."""
    if not ident or not WORDS.fullmatch(ident):
        raise Refused("{names} %r is not of the product feature id form: lower-case words joined by hyphens, as "
                      "browse-items" % (ident or ""), reason="id not in the product feature id form",
                      names=["parameter:id"])
    if not jobs:
        raise Refused("a product feature serves a job of the product: give {names}", reason="product feature with no job",
                      names=["parameter:job"])
    for job in jobs:
        if job not in product.get("jobs", {}):
            raise Refused("{names} %s is no job of the product: spec job declares one" % job,
                          reason="job outside the product", names=["parameter:job"])
    if not use_cases and not queries:
        raise Refused("the product feature {names} is made of no use case and no query: give --use-case or --query",
                      reason="product feature with no use case name and no query name",
                      names=["product feature:%s" % ident])
    feature = {"serves": list(dict.fromkeys(jobs)), "use_cases": list(dict.fromkeys(use_cases)),
               "queries": list(dict.fromkeys(queries))}
    mark = product.get("features", {}).get(ident, {}).get("mark")
    feature.update({"mark": mark} if mark else {})      # declared again, it keeps its mark (decision 0213)
    return {**product, "features": {**product.get("features", {}), ident: feature}}


def mark_feature(product, feature, mark):
    """The product with the product feature `feature`'s mark `mark` (`marked` or `unmarked`: product r111-r114,
    decision 0213); one the product does not hold refused naming it."""
    if feature not in product.get("features", {}):
        raise Refused("{names} %s is no product feature of the product" % feature,
                      reason="product feature outside the product", names=["parameter:product feature"])
    return {**product, "features": {**product["features"], feature: {**product["features"][feature], "mark": mark}}}


def drop_feature(product, feature):
    """The product without the product feature `feature`; one the product does not hold refused naming it."""
    if feature not in product.get("features", {}):
        raise Refused("{names} %s is no product feature of the product" % feature,
                      reason="product feature outside the product", names=["parameter:product feature"])
    return {**product, "features": {k: v for k, v in product["features"].items() if k != feature}}
