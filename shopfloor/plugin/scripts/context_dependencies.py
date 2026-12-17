"""The external dependencies of a context run's design (context-runs r49, i1720; decision 0220): a library package or a
third-party provider that a bounded context reaches through an adapter, so that it can be switched. A design-decision
names each one its technical design uses as external dependency `<name>`, as the designer is asked to write it
(context_ports' `design`); a bounded context holds those its settings file lists, `[context] dependencies = [...]`.
`unheld` gives each one a design-decision names that its bounded context does not hold, which context_run puts to the
person before the run goes on."""
import re

from langgraph_choices import settings_held, settings_table
from plumbing import layout
from plumbing.shop_refused import Refused

NAMES = re.compile(r"external dependency `(?P<name>[^`]+)`")
UNHELD = "context.unheld external dependencies"


def named(text):
    """[each external dependency `text` names], once each, in order."""
    out = []
    for m in NAMES.finditer(text):
        if m.group("name").strip() not in out:
            out.append(m.group("name").strip())
    return out


def held(root):
    """[each external dependency the bounded context of `root` holds]: its settings file's `[context] dependencies`."""
    listed = settings_table(settings_held(layout.located(root).delivery), "context").get("dependencies") or []
    return [str(n).strip() for n in listed] if isinstance(listed, list) else []


def unheld(root, transaction, decision):
    """[each external dependency the design-decision `decision` names that the bounded context does not hold]; a
    design-decision that is not there fails the request, naming the transaction."""
    import context_ports
    path = context_ports.decision_file(root, decision)
    if path is None:
        raise Refused("{names}: %s failed: no design-decision %s" % (UNHELD, decision), reason="%s failed" % UNHELD,
                      names=["transaction:%s" % transaction["id"]])
    have = set(held(root))
    return [n for n in named(path.read_text(encoding="utf-8")) if n not in have]
