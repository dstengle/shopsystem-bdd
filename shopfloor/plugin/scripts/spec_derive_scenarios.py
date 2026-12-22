"""The derived requirements (spec_derive) a capability's feature holds a scenario of (i1600, scenarios r107): those
an aggregate's structure gives of the operations of the service it specifies, by its frontmatter's `specifies:`. One a
query gives has none (r106, i1884): one test runs those of every query.

An operation is of one capability (`owner`): one that names it (`service specification: check, consult`), else one that
specifies the whole of its service (`service product`), else one that names any part of the service; of several such,
the first by name; never a retired one (`status: retired`). A scenario's tag is the derived requirement's name,
never an `r<n>` (`@product/reference/product.declare-job/product-actor`), its title what is refused (`title`)."""
import re

import domain_model
import spec_derive
import spec_read
from plumbing import layout

PART = re.compile(r";|,\s*(?=(?:service|object|the)\s)")


def services(specifies):
    """{service: the operations of it named, none for the whole of it} of a capability's `specifies:`."""
    out = {}
    for part in PART.split(str(specifies or "")):
        name, _, operations = part.strip().partition(":")
        if name.startswith("service "):
            out[name[len("service "):].strip()] = [o.strip() for o in operations.split(",") if o.strip()]
    return out


def _specified(root):
    """[(capability, its `services`)] of each service capability of the context that is not retired, by name."""
    read = [spec_read.capability(path) for path in sorted(layout.located(root).capabilities.glob("*.md"))]
    return [(cap.name, services(cap.frontmatter.get("specifies"))) for cap in read
            if cap.frontmatter.get("group") == "service" and cap.frontmatter.get("status") != "retired"]


def owner(specified, operation):
    """The name of the capability whose feature holds the scenarios of `operation`; None with none of its service."""
    service, _, name = operation.rpartition(".")
    for holds in (lambda named: name in named, lambda named: not named, lambda named: True):
        for cap, held in specified:
            if service in held and holds(held[service]):
                return cap
    return None


def of(root, capability):
    """The derived requirements whose scenarios the feature of the capability named `capability` holds."""
    if not domain_model.exists(root):
        return []
    found = [d for d in spec_derive.every(root) if d.basis in spec_derive.BASES]
    specified = _specified(root) if found else []
    return [d for d in found if owner(specified, d.operation) == capability]


def title(derived):
    """What the requirement refuses, up to its response: "Refused when the person drops a job that is not in ..."."""
    condition = derived.text.partition(", then ")[0]
    return "Refused " + re.sub(r"^If ", "when ", re.sub(r"^While ", "while ", condition))
