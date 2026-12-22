"""The aggregates and the use cases of a domain model's block (i1598; decisions 0207, 0208): `aggregate <object>`, named
after the object that is its root, its members `holds: <element>; <element>` the parts changed and saved with it; and
the one-line `use case <service>.<operation>: adds <element>` or `removes <element>`, what carries out the operation:
load the aggregate that holds the element, ask it for the change, save it; or, of a query, `use case
<service>.<operation>: reads <element>`, which gives the element or a part of it and changes nothing (i1884). Read for domain_model_parse's Reader
(`element`, `member`), and given as facts of where each is declared (checking r204-r210; `model_facts`):
`aggregate_holds(A, E)`, `use_case(U, O)`, `use_case_adds(U, E)`, `use_case_removes(U, E)`, `use_case_reads(U, E)`, A and U each naming its
declaration by where it is (`<file>:<line>: use case <service>.<operation>`), so that one declared twice is two, and
`model_element(E)` of each object, actor and service the model declares; `aggregate_root(A, R)` of the name R each
aggregate has (checking r211). model.lp reads them: v_aggregate_undeclared, v_aggregate_rootless, v_aggregate_shared, v_use_case_no_operation, v_use_case_twice, v_use_case_adds_unheld and v_use_case_removes_unheld.
"""
import re
from dataclasses import dataclass, field

USE_CASE = re.compile(r"^case ([^.:]+)\.([^:]+): (adds|removes|reads) (.+)$")
HOLDS = "holds:"


@dataclass
class Aggregate:
    name: str               # the object that is its root
    module: str = ""
    where: str = ""
    holds: list = field(default_factory=list)       # the elements that are its parts, in order


@dataclass(frozen=True)
class UseCase:
    operation: str          # `<service>.<operation>`
    change: str             # adds, removes or reads
    element: str
    module: str = ""
    where: str = ""


def element(reader, n, body):
    """The aggregate or the use case the header line `body` declares, added to the reader; what the lines indented under
    it are members of: the aggregate, or None."""
    word, _, rest = body.partition(" ")
    rest = " ".join(rest.split())
    if word == "aggregate" and rest:
        reader.aggregates.append(Aggregate(rest, reader.module, reader.where))
        return reader.aggregates[-1]
    if word == "use" and rest.startswith("case "):
        found = USE_CASE.match(rest)
        if not found:
            reader.refuse(n, "a use case is `use case <service>.<operation>: adds <element>`, `removes <element>` or "
                          "`reads <element>`: %s" % body)
        service, operation, change, part = (text.strip() for text in found.groups())
        reader.use_cases.append(UseCase("%s.%s" % (service, operation), change, part, reader.module, reader.where))
        return None
    return reader.refuse(n, "not an object, a service, an event, an actor, a graph, an aggregate or a use case: %s" % body)


def member(reader, n, indent, body):
    """The line `body` under the reader's aggregate: its `holds:` line, one or more."""
    parts = [part.strip() for part in body[len(HOLDS):].split(";") if part.strip()]
    if indent != 2 or not body.startswith(HOLDS) or not parts:
        reader.refuse(n, "an aggregate's member is `holds: <element>; <element>`: %s" % body)
    reader.current.holds += [part for part in parts if part not in reader.current.holds]


def model_facts(model):
    """(name, *args) of each fact of the model's aggregates and use cases, and of the elements they may name."""
    out = [("model_element", name) for name in sorted({*model.objects, *model.actors, *model.services})]
    for a in model.aggregates:
        name = "%s: aggregate %s" % (a.where, a.name)
        out += [("aggregate_root", name, a.name)] + [("aggregate_holds", name, part) for part in a.holds]
    for u in model.use_cases:
        name = "%s: use case %s" % (u.where, u.operation)
        out += [("use_case", name, u.operation), ("use_case_%s" % u.change, name, u.element)]
    return out
