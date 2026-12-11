"""analysis-tools' size rule in the lint (code-analysis r28, i1441): a Python file that differs from this base branch
and exceeds a code limit (`300`) is src/big.py, at the limit on `main` and five lines longer on `work`
(analysis_tools_world's `branched` with `added`); the settings file that holds the size rule is the default layout's
`.shop/delivery.toml` with `[code] rules = ["size"]`; the line count the Python file has is its count on `work`. The
stand-in's ruff finds nothing, so the size rule alone decides the check. Each handler is put first in its key's chain
(analysis_tools_handlers' own "holds" and "has" take any noun phrase)."""
import sys

from plumbing import layout
from vocab import handler

F = sys.modules["shop_world_four"]
four = F.four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h

BIG, OVER = "src/big.py", 5

for _kind in ("size rule", "settings file", "line count"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


def first(template, term):
    """`four` of analysis-tools, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "analysis-tools")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "exceed")
def given_exceeds_limit(step):
    """`the Python file p1 exceeds `300``: src/big.py, of the limit's lines on `main` and OVER more on `work`."""
    if step.subject.startswith("no ") or len(step.names) != 1 or not step.nps[0].startswith("`"):
        return False
    limit = int(h.bare(step.nps[0]))
    h.files(step)[BIG] = "x = 1\n" * limit
    step.context.setdefault("added", {})[BIG] = "x = 1\n" * OVER
    step.context["size_count"] = limit + OVER
    h.named(step)[step.names[0]] = BIG
    h.stand_in(step)["ruff"] = ""


@first("GivenDoes", "holds")
def given_holds_rule(step):
    """`the settings file s1 holds the size rule s2`: the settings file's `[code] rules` is `["size"]`."""
    if not step.nps[0].startswith("the size rule"):
        return False
    path = layout.default().delivery.as_posix()
    h.named(step)[step.names[0]] = path
    h.files(step)[path] = '[code]\nrules = ["size"]\n'


@first("GivenDoes", "has")
def given_has_count(step):
    """`the Python file p1 has the line count l1`: l1 is the count the Python file has on `work`."""
    if not step.nps[0].startswith("the line count"):
        return False
    h.named(step)[step.names[-1]] = str(step.context["size_count"])
