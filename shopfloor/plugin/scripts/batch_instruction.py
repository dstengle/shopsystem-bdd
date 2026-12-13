"""The driving instruction (batches r428-r431, r458, r459, i1475, i1548): what the session that started a batch, or ran
one with the graph runner, is told about driving it: the driver to drive it by and the whole request that starts that
driver, so that the session looks nothing up. `work batch start` gives the chosen driver's (driver_setting), and why it
is the batch workflow where only the missing graph library makes it so (`opened`); `work batch run --graph-runner` the
batch workflow's once its graph run ended refused or broken (batch_graph_run).

The graph runner's is `work batch run <batch> --graph-runner` run in the background, its end waited on and never
polled, by the interpreter running this, the one the graph library was looked for in (graph_library), never the
project's own, with the path of its node runs' log (langgraph_log); the batch workflow's is the Workflow tool with the
path of the plugin's workflow and its args, the person's directives and the run's tag left for the session to fill."""
import json
import shlex
import sys
from pathlib import Path

import batch_driver
import driver_setting
import graph_library
import langgraph_log
from plumbing import plugin_home

WORKFLOW_SCRIPT = plugin_home.HOME / "workflows" / "batch.js"
DIRECTIVES = "<what `shop work directives` prints>"
TAG = "<a value unique to this run, its date and time>"
LACKING = ("%s %s is not installed, so the batch workflow drives this batch, not the graph runner: `shop tools install` "
           "installs it" % (graph_library.NAME, graph_library.VERSION))


def _graph_runner(root, batch):
    command = "%s %s --root %s work batch run %s --graph-runner" % (
        shlex.quote(sys.executable), shlex.quote(str(plugin_home.script("shop"))),
        shlex.quote(str(root)), batch)
    return ("run `%s` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; "
            "its node runs' log: %s" % (command, batch_driver.path(root, batch).with_name(langgraph_log.LOG_FILE)))


def _workflow(root, batch):
    asked = {"scriptPath": str(WORKFLOW_SCRIPT),
             "args": {"batch": batch, "root": str(root), "scripts": str(plugin_home.SCRIPTS), "directives": DIRECTIVES,
                      "tag": TAG}}
    return "run the Workflow tool with %s, its directives and tag filled in" % json.dumps(asked)


def of(root, batch, driver):
    """The driving instruction of the batch named `batch` by `driver`: its chosen driver and its request."""
    root = Path(root).resolve()
    request = _graph_runner if driver == driver_setting.GRAPH_RUNNER else _workflow
    return {"chosen driver": driver, "request": request(root, batch)}


def said(instruction):
    """The driving instruction as one line of a command's output."""
    return "driving instruction: %s: %s" % (instruction["chosen driver"], instruction["request"])


def opened(root, batch):
    """The lines a batch just opened is told with: its driving instruction, and the graph library named where no setting
    chose the batch workflow but its absence did."""
    driver = driver_setting.chosen(root)
    lacking = driver == driver_setting.WORKFLOW and driver_setting.held(root) is None
    return [said(of(root, batch, driver)), *([LACKING] if lacking else [])]
