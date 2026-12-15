"""Handlers of a batch run with the graph runner (batches r420-r423, r455-r457, i1470), first in their keys' chains. The
repository holds a copy of this context's own specification with the plugin at its place (or another, the world's
`spec`, batches_handlers_graph_shipped's), so `work batch run --graph-runner` compiles batches.run from the batch's base
revision and runs the graph on the batch b1, batch-1 of one task: a building one, or one in review with its pull request.
The graph runs the real `work batch` commands; its agents are a stand-in `claude` on the PATH: an implementer whose build
fails, ending the run refused naming the task, and a reviewer with no finding, ending it done. LangGraph is installed, or
`missing`: a module of its name that holds no graph, found before it. A change of the specification after the batch's
base that no compile takes (a graph adapter contract out of its form) shows which revision a graph is compiled for.
A run the graph ends refused has changed the batch's worktrees, which are the batches service's, so they are kept
outside the repository whose files U17 reads, as batches_handlers_reach's are; where LangGraph is missing they stay in it.
The Thens read the driver folder's compiled graph and graph runs, and the run's response."""
import json
import os
import sys
from pathlib import Path

import batch_driver
import batch_plan
from plumbing import layout, plugin_home

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
GROUPS = {"g420", "g421", "g422", "g423", "g455", "g456", "g457", "g466", "g469"}
BATCH, ITEM, URL = "batch-1", "i1", T.URL % 1
LIBRARY = "langgraph"
FAILURE = "the build cannot go on"
TEXT = "While an item is `ready`, when the person parks the item, the backlog service shall name the item."
CLAUDE = """#!%s
import json, sys
agent = sys.argv[sys.argv.index("--agent") + 1]
with open(%r, "a") as f:
    f.write(agent + "\\n")
said = {"structured_output": {"outcome": "failed", "reason": %r}}
if agent == "pr-reviewer":
    text = "## Verdict\\n\\nReviewed.\\n\\n## Findings\\n\\nNone.\\n\\n" + json.dumps({"outcome": "done"})
    said = {"result": text}
print(json.dumps({"type": "result", "total_cost_usd": 0.0, "is_error": False, **said}))
"""


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("graph run driven", {"holds": set(), "library": "`installed`"})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "batch")
@first("GivenK", "graph run")
@first("GivenK", "operation outcome")
@first("GivenK", "pull request")
@first("GivenDoes", "has")
def given_thing(step):
    """A thing of the batch: its proposed change makes it in review with one; its graph run and the outcome of it are
    what the When's run leaves (r407, r408), or an earlier run's (r410)."""
    if not mine(step):
        return False
    if step.template == "GivenK":
        world(step)["holds"].add(step.kind)
    return None


@first("GivenK_A", "batch")
def given_status(step):
    """The status of the batch b1; `awaiting-merge`, the one it is not, leaves it as the world makes it."""
    if not mine(step):
        return False
    if step.values[0] != "`awaiting-merge`":
        world(step)["status"] = step.values[0].strip("`")
    return None


@first("GivenK_A", "graph library")
def given_library(step):
    if not mine(step):
        return False
    world(step)["library"] = step.values[0]
    return None


def _git(step, *args):
    return T.git(step, *args).strip()


def _made(step):
    """The repository with the batch b1 on it: its base revision this context's specification, a contract out of its
    form on main after it."""
    w, repo = world(step), step.repo
    w.get("spec", layout.located(plugin_home.PLACE)).copy_spec(repo)
    lay = layout.located(repo)
    if "spec" not in w:
        os.symlink(plugin_home.HOME, repo / Path(plugin_home.HOME).relative_to(plugin_home.PLACE))
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    trees = (T.outside(step) / "worktrees").as_posix()
    lay.delivery.write_text(T.DELIVERY + ("" if w["library"] == "`missing`" else "worktrees = '%s'\n" % trees))
    lay.backlog.mkdir(parents=True, exist_ok=True)
    (lay.backlog / ("%s.md" % ITEM)).write_text(
        "---\nid: item/ex.com/prod/ctx/%s\nkind: item\nstatus: in-batch\nprovenance: own\n---\n\n# An item\n\n"
        "## Requirements\n\n### backlog\n\n#### [g900] An item\n- [r900] %s\n" % (ITEM, TEXT))
    W.init(repo)
    bare = T.outside(step) / "origin.git"
    W.git(T.outside(step), "init", "-q", "--bare", str(bare))
    _git(step, "remote", "add", "origin", str(bare))
    base, branch = _git(step, "rev-parse", "HEAD"), "%s-%s" % (BATCH, ITEM)
    reviewed = w.get("status") == "in-review" or "pull request" in w["holds"]
    _git(step, "branch", BATCH, base)
    _git(step, "checkout", "-q", "-b", branch)
    (repo / "built.txt").write_text("the lines\n")
    _git(step, "add", "built.txt")
    _git(step, "commit", "-q", "-m", "%s: the requirement lines of %s\n\nItem: %s" % (BATCH, ITEM, ITEM))
    if reviewed:
        _git(step, "branch", "-f", BATCH, branch)
    _git(step, "checkout", "-q", "main")
    plan = repo / batch_plan.rel_of(repo, BATCH)
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(batch_plan.render(batch_plan.Batch(
        BATCH, "batch/ex.com/prod/ctx/%s" % BATCH, "in-review" if reviewed else "building", "main", base, BATCH,
        URL if reviewed else None, [batch_plan.Task("t1", ITEM, "done" if reviewed else "running", branch)])))
    (lay.adapter_contracts / "graph.toml").write_text("nodes = 1\n")
    W.init(repo)
    _git(step, "push", "-q", "origin", "main", BATCH)
    w["base"] = base


def _env(step):
    """The run's environment: the stand-in `claude` first on the PATH, and LangGraph as the Given has it."""
    stand_in = (where := T.outside(step)) / "bin" / "claude"
    stand_in.parent.mkdir(exist_ok=True)
    stand_in.write_text(CLAUDE % (sys.executable, str(where / "asked.txt"), FAILURE))
    stand_in.chmod(0o755)
    env = dict(T.env(step), PATH=os.pathsep.join([str(stand_in.parent), os.environ["PATH"]]))
    if world(step)["library"] == "`missing`":
        (where / "lacking").mkdir(exist_ok=True)
        (where / "lacking" / ("%s.py" % LIBRARY)).write_text("")
        env.update(PYTHONPATH=str(where / "lacking"), XDG_DATA_HOME=str(where / "lacking"))     # nor `tools install`'s
    return env


def _folder(step):
    return batch_driver.path(step.repo, BATCH).parent


def _runs(step):
    """Each graph run kept in the batch's driver folder, its final state."""
    return [json.loads(p.read_text()) for p in sorted(_folder(step).glob("graph-run-*.json"))]


def _kept(step):
    """{path: content} of the batch's driver folder."""
    folder = _folder(step)
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1 with (without) the graph runner`: `work batch run batch-1 --json`, with
    `--graph-runner` when it is with it; a Given's earlier run without it made first, with the graph runner."""
    if not mine(step):
        return False
    w = world(step)
    _made(step)
    said = [s.name for s in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps]
    env, driven = _env(step), "the person runs the batch b1 with the graph runner" in said
    if not driven:
        step.run("work", "batch", "run", BATCH, "--graph-runner", "--json", env=env, timeout=300)
        assert _runs(step), "the earlier graph run is not kept"
    w["before"], w["head"] = _kept(step), _git(step, "rev-parse", "HEAD")
    words = ["batch", "run", BATCH, *(["--graph-runner"] if driven else []), "--json"]
    done = step.context["result"] = step.run("work", *words, env=env, timeout=300)
    try:
        w["said"] = json.loads(done.stdout)
    except ValueError:
        w["said"] = {"outcome": None, "content": None, "errors": [], "stdout": done.stdout}
    w["ran"] = (done.stdout, done.stderr)
    return None


def _graph(step):
    """The compiled graph kept: the one file of it in the batch's driver folder."""
    found = sorted(_folder(step).glob("graph-*.py"))
    assert len(found) == 1, (step.text, found, world(step)["ran"])
    return found[0]


@first("ThenDoes", "write")
def keeps(step):
    """`the batches service keeps the compiled graph c1`, a Python graph of batches.run; `... the graph run p1`:
    one, whose agents ran."""
    if not mine(step):
        return False
    if step.names[-1].startswith("c"):
        compile(source := _graph(step).read_text(), "graph", "exec")
        assert '"entry": "batches.run"' in source, step.text
        return None
    ran = _runs(step)
    assert len(ran) == 1 and ran[0]["runs"], (step.text, ran, world(step)["ran"])
    assert (T.outside(step) / "asked.txt").read_text().split(), step.text
    return None


@first("ThenDoes", "for")
def is_for(step):
    """`the compiled graph c1 is for the base revision b2`: named by it; main's later contract compiles to none."""
    if not mine(step):
        return False
    assert _graph(step).stem.split("-", 1)[1] == world(step)["base"][:12], (step.text, _graph(step))
    return None


@first("ThenDoes", "pin")
@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the base revision b2`; `the compiled graph c1 has the graph run p1`: the run names it;
    `langgraph has (this plugin pins) the version v1`: that of LangGraph's provider contract, the one named."""
    if not mine(step):
        return False
    if step.names == ["v1"]:
        _version(step)
    elif step.names[0] == "b1":
        assert batch_plan.find(step.repo, BATCH).forked_from == world(step)["base"], step.text
    else:
        assert [r["compiled graph"] for r in _runs(step)] == [_graph(step).name], (step.text, _runs(step))
    return None


def _version(step):
    """The one version of LangGraph's provider contract in this context (adapters/langgraph), named by the refusal."""
    held = [p.parent for p in (layout.located(plugin_home.PLACE).adapters / LIBRARY).glob("provider/**/contract.toml")
            if p.parent.parent.name == LIBRARY]
    assert len(held) == 1, held
    said = [n for e in world(step)["said"]["errors"] for n in e["names"]]
    assert "version:%s" % held[0].name in said, (step.text, held, said)


@first("ThenPrints", "`work`")
def returns(step):
    """`the batches service returns the operation outcome o1`: the response's outcome the one the graph run ended
    with, its reason and names with it: done of a batch reviewed with no finding, else refused for the failed build."""
    if not mine(step):
        return False
    said, [ran] = world(step)["said"], _runs(step)
    assert said["outcome"] == ran["outcome"], (step.text, said, ran["outcome"])
    if "pull request" in world(step)["holds"]:
        assert said["outcome"] == "done", (step.text, world(step)["ran"], ran)
        return None
    assert said["outcome"] == "refused", (step.text, said)
    assert said["errors"] == [{"reason": FAILURE, "names": ["task:t1"]}], (step.text, said)
    return None


@first("ThenDoes", "refuse")
def refuses(step):
    """`the batches service refuses this request`: refused before a thing is compiled, kept or changed (U17)."""
    if not mine(step):
        return False
    w = world(step)
    assert w["said"]["outcome"] == "refused", (step.text, w["ran"])
    assert _kept(step) == w["before"] and _git(step, "rev-parse", "HEAD") == w["head"], step.text
    assert _git(step, "status", "--porcelain") == "", step.text
    return None


@first("ThenDoes", "name")
def names(step):
    """The refusal names `langgraph`, and the version v1; the response names the proposed change p2."""
    if not mine(step):
        return False
    w = world(step)
    said = [n for e in w["said"]["errors"] for n in e["names"]]
    if step.names == ["v1"]:
        _version(step)
    elif step.names:
        assert "proposed change:%s" % URL in w["said"]["content"]["names"], (step.text, w["said"]["content"])
    else:
        assert "graph library:%s" % LIBRARY in said, (step.text, said)
    return None


@first("ThenDoesNot", "write")
def keeps_none(step):
    """`the batches service does not keep the graph run p1`: the run without the graph runner ran the batch as it
    does today, with nothing compiled, run or logged beside the earlier run's."""
    if not mine(step):
        return False
    w = world(step)
    assert w["said"]["outcome"] == "returned" and w["said"]["content"]["instruction"], (step.text, w["ran"])
    assert {k: v for k, v in _kept(step).items() if k.startswith("graph-") or k.endswith(".jsonl")} == {
        k: v for k, v in w["before"].items() if k.startswith("graph-") or k.endswith(".jsonl")}, step.text
    return None
