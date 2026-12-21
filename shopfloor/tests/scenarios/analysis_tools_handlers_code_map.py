"""analysis-tools' code map (code-analysis r29-r33, i1783): the Givens record the lookup's texts and the code map's rows,
the When writes the map (none where a Given says that none exists) with a row OTHER that holds no lookup text, and runs
`tools code-map` with each lookup text; the Thens hold each row as a whole line of the output, OTHER's absent, in the
order of the row numbers. Each handler is put first in its key's chain (analysis_tools_handlers' own "holds" and
"exist" take any noun phrase)."""
import sys

from plumbing import layout
from vocab import handler

F = sys.modules["shop_world_four"]
four = F.four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w
from scenarios import world_order

HEAD = "# Code map\n\nEach file.\n\n| File | Concern |\n|---|---|\n"
OTHER = "| `src/other.py` | the concern no lookup asks for |"
ABSENT = "absent-everywhere"     # the text of a lookup whose texts no Given says
BARE = "src/bare.py"             # the Python file with no row

for _kind in ("code map", "code map row", "lookup", "lookup text"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


def first(template, term):
    """`four` of analysis-tools, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "analysis-tools")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    """The scenario's code map: whether it exists, each row's texts and number, and the lookup's texts by name."""
    return step.context.setdefault("code_map", {"exists": True, "rows": {}, "numbers": {}, "texts": {}, "held": []})


def text_of(step, name):
    """The lookup text `name`: words of a concern, unless a Given says it identifies a Python file."""
    return world(step)["texts"].setdefault(name, "concern %s of a row" % name)


@first("GivenDoes", "exist")
def given_exists(step):
    if not step.subject.split("code map")[0] in ("no ", "the ", "this ") or "row" in step.subject:
        return False
    world(step)["exists"] = not step.subject.startswith("no ")


@first("GivenDoes", "holds")
def given_holds(step):
    """`the lookup l1 holds the lookup text l2`."""
    if not step.subject.startswith("the lookup ") or not step.nps[0].startswith("the lookup text"):
        return False
    world(step)["held"].append(step.names[-1])


@first("GivenDoes", "contain")
def given_contains(step):
    """`the code map row c1 contains the lookup text l2`, or `a code map row contains no lookup text in the lookup
    l1`: OTHER, the map's one row, holds none."""
    if "code map row" not in step.subject:
        return False
    if step.nps[0].startswith("no lookup text"):
        return
    world(step)["rows"].setdefault(step.names[0], []).append(step.names[1])


@first("GivenDoes", "identify")
def given_identifies(step):
    """`the lookup text l2 identifies the Python file p1`: the text is the file name of src/bare.py."""
    if not step.subject.startswith("the lookup text"):
        return False
    world(step)["texts"][step.names[0]] = BARE.split("/")[-1]
    h.named(step)[step.names[1]] = BARE
    h.files(step)[BARE] = "x = 1\n"


@first("GivenDoes", "describe")
def given_describes(step):
    """`no code map row describes the Python file p1`: OTHER, the map's one row, describes another."""
    assert step.subject == "no code map row" and h.named(step)[step.names[-1]] == BARE, step.text


@first("GivenK_A", "code map row")
def given_number(step):
    """`the row number of the code map row c1 is `2``."""
    world(step)["numbers"][step.names[0]] = int(h.bare(step.values[0]))


@first("WhenRuns", "`tools code-map`")
def searches(step):
    said, ctx = world(step), step.context
    rows = {}
    for name in sorted(said["rows"], key=lambda n: said["numbers"].get(n, 1)):
        texts = [text_of(step, text) for text in said["rows"][name]]
        rows[name] = "| `src/%s.py` | %s, with a tail of its own |" % (name, " and ".join(texts))
        h.named(step)[name] = rows[name]
    path = layout.default().code_map.as_posix()
    if said["exists"]:
        h.files(step)[path] = HEAD + "\n".join([*rows.values(), OTHER]) + "\n"
    ctx["map_rows"] = {rows[name]: said["numbers"].get(name, 1) for name in rows}
    ctx["map_path"] = path
    w.started(step.repo, h.files(step))
    texts = [text_of(step, name) for name in said["held"]] or [ABSENT]
    ctx["result"] = w.invoke(step.run, step.repo, ctx, ["code-map", *texts], lambda: h.outside(step))


@first("ThenPrints", "`tools`")
def returns_rows(step):
    """`returns the code map row c1`: the whole row, a line of its own; `returns every code map row, ordered by row
    number, in ascending order`: each in its order, and none that holds no lookup text."""
    if "map_rows" not in step.context or "code map row" not in step.nps[0]:
        return False
    out = step.context["result"].stdout
    if step.order is not None:
        world_order.ordered(out, step.context["map_rows"], step.order[1])
    else:
        assert h.named(step)[step.names[-1]] in out.splitlines(), (step.text, out)
    assert OTHER not in out, out


@first("ThenDoes", "name")
def names_map(step):
    """`names this code map`: the refusal names the path of the code map the context lacks."""
    if "map_path" not in step.context or not step.nps[0].endswith("code map"):
        return False
    assert step.context["map_path"] in step.context["result"].stderr, step.context["result"].stderr
