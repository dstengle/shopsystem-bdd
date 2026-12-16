"""Context packages (toolchain r47, batches r489, r490, i1656): a dependency file of the project holds a package the
context's program needs beyond the plugin's own. Its Givens are shared: the file the dependency file's Given writes
(analysis_tools_handlers' `given_manifest`), else HELD, and the context package c1 the package that file holds. In
analysis-tools' scenarios the stand-in interpreter lacks it where it is `missing`, and `tools install` asks the
stand-in's pip for it as the dependency file holds it; batches_handlers_packages reads the same world."""
import re
import sys

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w

FEATURES = ("analysis-tools", "batches")
HELD = {"requirements.txt": "pyyaml>=6\n"}     # the dependency file of a scenario whose Givens write none


def package(step):
    """(dependency file, its requirement, the package's name) of the context package the scenario names."""
    return step.context.get("context package")


def holding(step):
    """The dependency file the Givens wrote, else HELD's, and its first requirement with the package it names."""
    written = {name: text for name, text in h.files(step).items() if name in HELD} or dict(HELD)
    h.files(step).update(written)
    name, text = next(iter(written.items()))
    requirement = text.splitlines()[0].strip()
    return name, requirement, re.match(r"[A-Za-z0-9][A-Za-z0-9._-]*", requirement).group(0)


for _kind in ("context package", "dependency file"):
    four("GivenK", _kind, *FEATURES)(lambda step: None)     # made by what the Givens say of it


@four("GivenDoes", "holds", *FEATURES)
def given_holds(step):
    """`the dependency file d1 holds the context package c1`: the package the file holds."""
    if not step.nps or not step.nps[0].startswith("the context package"):
        return False
    step.context["context package"] = found = holding(step)
    h.named(step).update({step.names[0]: found[0], step.names[1]: found[2]})


@four("GivenK_A", "context package", *FEATURES)
def given_presence(step):
    """`the presence of the context package c1 is `missing`` (or `installed`): the stand-in interpreter lacks it or
    has it."""
    if h.bare(step.values[0]) == "missing":
        h.stand_in(step).setdefault("missing", []).append(package(step)[2])


@four("ThenDoes", "install", "analysis-tools")
def installs(step):
    """`the toolchain service installs the context package c1`: the stand-in's pip was asked for it once, as the
    dependency file holds it, into the interpreter itself."""
    if not step.nps or not step.nps[0].startswith("the context package"):
        return False
    asked = [c for c in w.calls(step.context["python"]) if c[:3] == ["python", "pip", "install"]
             and package(step)[1] in c]
    assert len(asked) == 1 and "--target" not in asked[0], (step.text, w.calls(step.context["python"]))
