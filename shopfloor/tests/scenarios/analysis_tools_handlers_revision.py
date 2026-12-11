"""analysis-tools' revisions, beside analysis_tools_handlers.py: a base revision (code-analysis r26) is `HEAD`, which
the lint request gives as `--base`; the coverage map with no revision file (code-analysis r24, r25):
`the coverage map c1 has no revision file` makes the map before the run and takes out the revision file `tools map`
wrote beside it (analysis_tools_world.mapped); `the revision file r1` a Then names is that file, as `tools` prints it
relative to the context folder, bound before analysis_tools_handlers_thens' name runs on it (its handler, after this
one in the glob), and `the coverage map c1 has the revision file r1` holds when the map's revision file is it. A Python
file that has an uncommitted change (code-analysis r27) is src/fresh.py, written on the branch `work` and never
committed (analysis_tools_world.branched's `uncommitted`), the finding it holds the stand-in ruff's of it."""
import sys

from vocab import handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w

REVISION = w.MAP + ".at"
BASE = "HEAD"


@four("GivenK", "base revision", "analysis-tools")
def given_base(step):
    h.named(step)[step.names[0]] = BASE


@four("GivenDoes", "has", "analysis-tools")
def given_no_revision(step):
    if step.nps[0] != "no revision file":
        return False
    step.context.update(map=True, no_revision=True)


@handler("GivenK", "uncommitted change")
def given_uncommitted(step):
    """An uncommitted change is made by what the Givens say of it."""


@four("GivenDoes", "has", "analysis-tools")
def given_uncommitted_file(step):
    if not step.nps[0].startswith("the uncommitted change "):
        return False
    h.named(step)[step.names[0]] = w.UNCOMMITTED
    step.context.update(branch="uncommitted", finding=w.UNCOMMITTED + ":1:8: F401 `os` imported but unused")


def _bind(step, np):
    name = h.name_of(np)
    if np.startswith("the revision file ") and name:
        assert h.named(step).setdefault(name, REVISION) == REVISION, (np, h.named(step)[name])
        return True
    return False


@four("ThenDoes", "name", "analysis-tools")
def names_revision(step):
    """Binds the revision file a refusal names, then leaves the step to analysis_tools_handlers_thens' name."""
    for np in step.nps:
        _bind(step, np)
    return False


@four("ThenDoes", "has", "analysis-tools")
def has_revision(step):
    if not step.nps[0].startswith("the revision file "):
        return False
    assert step.context.get("no_revision"), (step.text, "no Given took the revision file out")
    _bind(step, step.nps[0])
