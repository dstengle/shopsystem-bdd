"""analysis-tools' graph library (toolchain r42-r46, i1547), beside analysis_tools_handlers_grammar.py: `langgraph`
`installed` is the one the interpreter that runs the suite has; `missing`, a module of its name that holds no graph is
found before it, the data directory holds none, and the stand-in interpreter runs `tools`, its pip putting a graph
module into the folder it is given; `unavailable`, that pip refuses it alone. The version a Then names is that of the
provider contract the LangGraph adapter keeps."""
import os
import pathlib
import sys

four =sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from plumbing import layout, plugin_home

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w

LIBRARY = "langgraph"
CODE = "`%s`" % LIBRARY


def pinned():
    """The one version of LangGraph's provider contract in this context (adapters/langgraph)."""
    held = [p.parent for p in (layout.located(plugin_home.PLACE).adapters / LIBRARY).glob("provider/**/contract.toml")
            if p.parent.parent.name == LIBRARY]
    assert len(held) == 1, held
    return held[0].name


def of_library(step):
    return "library" in step.context


def said(step):
    return step.context["result"].stdout


@four("GivenK_A", "graph library", "analysis-tools")
def given_library(step):
    """`the presence of `langgraph` is `missing``, `the availability of `langgraph` is `unavailable``."""
    state = h.bare(step.values[0])
    step.context["library"] = state
    if state == "missing":
        lacking = h.outside(step)
        (lacking / ("%s.py" % LIBRARY)).write_text("")
        step.context.setdefault("env", {})["PYTHONPATH"] = str(lacking)
        h.stand_in(step)
        step.context["runner"] = "stand-in"
    elif state == "unavailable":
        h.stand_in(step)["unavailable"] = [LIBRARY]


@four("ThenDoes", "install", "analysis-tools")
def installs_version(step):
    """`... installs the version v1`: pip was asked for LangGraph at it, into a folder of its own, which the data
    directory then holds; the interpreter's own packages are left."""
    if not of_library(step) or not step.nps[0].startswith("the version "):
        return False
    wanted = "%s==%s" % (LIBRARY, pinned())
    asked = [c for c in w.calls(step.context["python"]) if wanted in c]
    assert len(asked) == 1 and "--target" in asked[0] and "--user" not in asked[0], (step.text, asked, said(step))
    data = pathlib.Path(step.context["env"]["XDG_DATA_HOME"])
    assert len(list(data.glob("shopsystem-bdd/*/%s/graph/__init__.py" % LIBRARY))) == 1, (step.text, said(step))
    h.named(step)[step.names[0]] = pinned()


@four("ThenPrints", "`tools`", "analysis-tools")
@four("ThenDoes", "name", "analysis-tools")
def names_version(step):
    """The version v1, named before the Then that says whose it is: said beside `langgraph`."""
    if of_library(step) and step.nps[0].startswith("the version "):
        assert any(LIBRARY in line and pinned() in line for line in said(step).splitlines()), (step.text, said(step))
        h.named(step)[step.names[0]] = pinned()
    elif of_library(step) and step.nps == [CODE] and step.context["library"] == "missing":
        assert any(LIBRARY in line and "missing" in line for line in said(step).splitlines()), (step.text, said(step))
    return False


@four("ThenDoes", "has", "analysis-tools")
def has_version(step):
    """``langgraph` has the version v1`."""
    if step.subject != CODE:
        return False
    assert h.named(step)[step.names[-1]] == pinned(), (step.text, h.named(step))


@four("ThenDoes", "pin", "analysis-tools")
def pins_version(step):
    """`this plugin pins the version v1`: the version `graph_library` pins."""
    if not of_library(step):
        return False
    import graph_library
    assert h.named(step)[step.names[0]] == graph_library.VERSION, (step.text, graph_library.VERSION)


@four("ThenExitsErr", "`tools`", "analysis-tools")
def fails(step):
    """`... fails this check`, `... fails this request`: its outcome is `failed`, no refusal."""
    assert step.context["result"].gave("failed"), (step.text, step.context["result"].outcome, said(step))
    return False
