"""Handlers of the driving instruction of a batch (batches r466-r469, i1532), first in their keys' chains. Of a batch
opened, LangGraph is installed or missing as batches_handlers_graph_run has it, and the instruction, and the package,
the version and the installation of the toolchain named beside it, are read from what `work batch start` prints. Of a
batch run with the graph runner, the run is batches_handlers_graph_run's, whose graph ends refused on its failed build,
or broken: its stand-in `claude` kills the graph that asked it. Its response then holds no driving instruction, and
the driving run is read from what batch_driving keeps. An instruction holds the whole request: each path it names
exists, or is the run's own log."""
import sys
from pathlib import Path

import batch_driver
import batch_driving
import graph_library
import tools_grammar

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
G = next(m for m in list(sys.modules.values())
         if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_graph_run.py"))
OPENED, RUN = {"g467", "g468"}, {"g466", "g469"}
BATCH, SAID = "batch-1", "driving instruction: "
DRIVER = {"`graph runner`": "graph-runner"}
KILLING = """#!%s
import os, signal
open(%r, "a").write("asked\\n")
os.kill(os.getppid(), signal.SIGKILL)     # %s: never replied
"""


def mine(step, groups=frozenset(OPENED | RUN)):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(groups & set(found.tags))


def first(template, term, groups=frozenset(OPENED | RUN)):
    """`four`, the handler put first in its key's chain, taking the scenarios of `groups` alone."""
    def mark(fn):
        def taking(step):
            return fn(step) if mine(step, groups) else False
        F.four(template, term, "backlog", "batches")(taking)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK_A", "graph library", OPENED)
def given_library(step):
    """`the presence of `langgraph` is `missing`` or `installed`: what batches_handlers_graph_run's environment has over
    the world's. The data directory that holds no LangGraph holds the grammar tools, which a batch's start needs."""
    G.world(step)["library"] = step.values[0]
    world = T.env(step)
    env = step.context["env"] = {k: v for k, v in G._env(step).items() if world.get(k) != v}
    if step.values[0] == "`missing`":
        for home in (tools_grammar.gf_home, tools_grammar.rgl_home):
            home(env).parent.mkdir(parents=True, exist_ok=True)
            home(env).symlink_to(home(world))


@first("GivenK_A", "graph run", RUN)
def given_ending(step):
    """`the ending of the graph run g1 is `refused``, as the failed build ends it, or `broken`."""
    ending = step.context["ending"] = step.values[0].strip("`")
    if ending == "broken":
        step.request.getfixturevalue("monkeypatch").setattr(G, "CLAUDE", KILLING)


def _instruction(step):
    """(its chosen driver, its request) of the driving instruction the When's output holds."""
    done = step.context["result"]
    said = [line for line in done.stdout.splitlines() if line.startswith(SAID)]
    assert len(said) == 1, (step.text, done.stdout, done.stderr)
    driver, _, request = said[0][len(SAID):].partition(": ")
    return driver, request


@first("ThenPrints", "`work`", OPENED)
def returns(step):
    """`the batches service returns the driving instruction d1`: it names the batch and its base checkout."""
    _, request = _instruction(step)
    assert BATCH in request and str(step.repo.resolve()) in request, (step.text, request)


@first("ThenK_A", "driving instruction", OPENED)
def chosen(step):
    """`the chosen driver of the driving instruction d1 is `graph runner``, its request the one that starts it."""
    driver, request = _instruction(step)
    assert driver == DRIVER[step.values[-1]], (step.text, driver)
    log = batch_driver.path(step.repo, BATCH).with_name("node-runs.jsonl")
    assert "work batch run %s --graph-runner`" % BATCH in request and str(log) in request, (step.text, request)


@first("ThenDoes", "name", OPENED)
@first("ThenDoes", "has", OPENED)
@first("ThenDoes", "pin", OPENED)
def names(step):
    """`the batches service names `langgraph``, `... names the version v1`, the one the plugin pins, `... names the
    installation i1`, the toolchain's: one line beside the driving instruction says them."""
    done = step.context["result"]
    beside = [line for line in done.stdout.splitlines() if graph_library.NAME in line and not line.startswith(SAID)]
    assert len(beside) == 1, (step.text, done.stdout, done.stderr)
    if any(np.startswith("the version") for np in step.nps):
        assert "%s %s " % (graph_library.NAME, graph_library.VERSION) in beside[0], (step.text, beside)
    if any(np.startswith("the installation") for np in step.nps):
        assert tools_grammar.install_command() in beside[0], (step.text, beside)


def keeps(step):
    """`the batches service keeps the driving run d1`: the graph run's own, which holds the batch no more; the run's
    response, ended as the Given says, hands the batch to no other driver."""
    assert "driving run" in step.text, step.text
    said = G.world(step)["said"]
    [ran] = G._runs(step)
    assert said["outcome"] == ran["outcome"] == step.context["ending"], (step.text, said, ran)
    assert "driving instruction" not in said["content"], (step.text, said)
    [held] = batch_driving.kept(step.repo, BATCH)
    assert held["by"] == batch_driving.GRAPH_RUNNER, (step.text, held)
    assert batch_driving.holder(step.repo, BATCH) is None, (step.text, held)


for _verb in ("keep", "write", "commit", "post"):      # the adapter's terms of keep
    first("ThenDoes", _verb, RUN)(keeps)


@first("ThenK_A", "driving run", RUN)
def ended(step):
    [held] = batch_driving.kept(step.repo, BATCH)
    assert held["status"] == step.values[-1].strip("`") == "ended", (step.text, held)
