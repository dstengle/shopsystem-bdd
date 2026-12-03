"""analysis-tools' layout paths (code-analysis r19-r21, b1022): a Python file of the project's code, or a path module,
that holds a layout path on the base branch `main` (analysis_tools_world's `branched`) or adds one, or adds a line
with none, on the branch `work`; the stand-in's ruff finds nothing, so the layout rule alone decides the check."""
import sys
from pathlib import Path

from scenarios.conftest import SCRIPTS

if str(SCRIPTS) not in sys.path:
    sys.path.append(str(SCRIPTS))

import tools_layout
from plumbing import layout
from vocab import handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h

for _kind in ("layout path", "path module"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


def python_file(step):
    """The path of the Python file or path module the step's subject names, written on `main` first."""
    name = step.names[0]
    if name not in h.named(step):
        module = step.subject.startswith("the path module")
        h.named(step)[name] = tools_layout.PATH_MODULES[0] if module else Path(
            layout.DEFAULT["code"][0], "%s.py" % name).as_posix()
        h.files(step)[h.named(step)[name]] = '"""%s."""\n' % name
    h.stand_in(step)["ruff"] = ""
    return h.named(step)[name]


def layout_path(step):
    """The layout path the step's object names: the index file of the default layout, written as a literal."""
    name = step.names[-1]
    h.named(step).setdefault(name, Path(layout.DEFAULT["spec"], "index.md").as_posix())
    return "\nINDEX = Path(%r)\n" % h.named(step)[name]


@four("GivenDoes", "holds", "analysis-tools")
def given_holds(step):
    """The Python file holds the layout path on `main`."""
    if not step.nps[0].startswith("the layout path"):
        return False
    path = python_file(step)
    h.files(step)[path] = "from pathlib import Path\n" + h.files(step)[path] + layout_path(step)


@four("GivenDoes", "add", "analysis-tools")
def given_adds(step):
    """The Python file adds the layout path, or a line with no layout path, on `work`."""
    path = python_file(step)
    step.context.setdefault("branch", "same")
    if step.nps[0] == "no layout path":
        text = "\nVALUE = 1\n"
    else:
        h.files(step)[path] = "from pathlib import Path\n" + h.files(step)[path]
        text = layout_path(step)
    added = step.context.setdefault("added", {})
    added[path] = added.get(path, "") + text
