"""The driving instruction (batches r426, r428-r431, i1475): what the session that started a batch, or ran one with the
graph runner, is told about driving it: the driver to drive it by and the whole request that starts that driver, so
that the session looks nothing up. `work batch start` gives the driver setting's (driver_setting); `work batch run
--graph-runner` the batch workflow's once its graph run ended refused or broken (batch_graph_run).

The graph runner's is `work batch run <batch> --graph-runner` run in the background, its end waited on and never
polled, with the path of its node runs' log (langgraph_log); the batch workflow's is the Workflow tool with the path of
the plugin's workflow and its args, the person's directives and the run's tag left for the session to fill."""
import json
import shlex
from pathlib import Path

import batch_driver
import driver_setting
import langgraph_log
from batch_command import interpreter
from plumbing import plugin_home

WORKFLOW_SCRIPT = plugin_home.HOME / "workflows" / "batch.js"
DIRECTIVES = "<what `shop work directives` prints>"
TAG = "<a value unique to this run, its date and time>"


def _graph_runner(root, batch):
    command = "%s %s --root %s work batch run %s --graph-runner" % (
        shlex.quote(str(interpreter(root) or "python3")), shlex.quote(str(plugin_home.script("shop"))),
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
