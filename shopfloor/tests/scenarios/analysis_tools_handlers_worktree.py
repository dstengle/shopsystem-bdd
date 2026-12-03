"""analysis-tools' main checkout (toolchain r20-r22, code-analysis r17, b941), beside analysis_tools_handlers.py: a
Given that names an interpreter of `<main-checkout>` makes the scenario's repository a linked worktree of a main checkout
that holds it, or not, and `tools` is run there by an interpreter with no analysis tool of its own."""
import pathlib
import sys
import venv

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_world as w
from scenarios.analysis_tools_handlers import outside

MAIN = {"`<main-checkout>/.venv/bin/python`": ".venv", "`<main-checkout>/venv/bin/python`": "venv"}


def main_checkout(step):
    """The main checkout the scenario's repository is a linked worktree of, made on first use."""
    if "main" not in step.context:
        step.context["main"] = outside(step)
        w.started(step.context["main"])
        w.git(step.context["main"], "worktree", "add", "-q", "-b", "task", str(step.repo))
    return step.context["main"]


def bare_python(where):
    """An interpreter with no package of its own, whose analysis tools are all missing."""
    venv.create(where, symlinks=True, with_pip=False)
    return where / "bin" / "python"


@four("GivenDoes", "exist", "analysis-tools")
def given_main_exists(step):
    where = next((MAIN[code] for code in MAIN if code in step.subject), None)
    if where is None:
        return False
    w.fake(main_checkout(step) / where, log=outside(step) / "calls.log")
    step.context["runner"] = str(bare_python(outside(step) / "bare"))


@four("GivenDoesNot", "exist", "analysis-tools")
def given_main_exists_not(step):
    if not any(code in step.subject for code in MAIN):
        return False
    main_checkout(step)
