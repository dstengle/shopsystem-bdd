"""The driving instruction (batches r467, r468, i1475, i1548, i1532): what the session that started a batch is told
about driving it: the driver to drive it by, the graph runner alone, and the whole request that starts it, so that the
session looks nothing up. Where the graph library is missing, `work batch start` names it beside the instruction, with
its pinned version and the installation of the toolchain that brings it, and so each context package missing from
the project's interpreter (`opened`); no other driver is offered.

The request is `work batch run <batch>` run in the background, its end waited on and never polled, by
the interpreter running this, the one the graph library is looked for in (graph_library), never the project's own,
with the path of its node runs' log (langgraph_log)."""
import shlex
import sys
from pathlib import Path

import batch_driver
import context_packages
import graph_library
import langgraph_log
import tools_grammar
from batch_driving import GRAPH_RUNNER
from plumbing import plugin_home


def lacking():
    """The line that names the missing graph library, its pinned version and the installation that brings it."""
    return ("%s %s is not installed, so the graph runner cannot run this batch until the toolchain is installed: run "
            "`%s`" % (graph_library.NAME, graph_library.VERSION, tools_grammar.install_command()))


def _graph_runner(root, batch):
    command = "%s %s --root %s work batch run %s" % (
        shlex.quote(sys.executable), shlex.quote(str(plugin_home.script("shop"))),
        shlex.quote(str(root)), batch)
    return ("run `%s` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; "
            "its node runs' log: %s" % (command, batch_driver.path(root, batch).with_name(langgraph_log.LOG_FILE)))


def of(root, batch):
    """The driving instruction of the batch named `batch`: its chosen driver and its request."""
    return {"chosen driver": GRAPH_RUNNER, "request": _graph_runner(Path(root).resolve(), batch)}


def said(instruction):
    """The driving instruction as one line of a command's output."""
    return "driving instruction: %s: %s" % (instruction["chosen driver"], instruction["request"])


def opened(root, batch):
    """The lines a batch just opened is told with: its driving instruction, the graph library named where it is
    missing, and each context package missing from the project's interpreter (context_packages, i1656)."""
    packages = context_packages.lacking(root)
    return [said(of(root, batch)), *([] if graph_library.installed() else [lacking()]), *filter(None, [packages])]
