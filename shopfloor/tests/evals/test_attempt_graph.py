"""evals/attempt_graph.py (i1479): a whole graph run by evals/run.py over the two standard batches of the sample product,
its agents a scripted `claude` (`CLAUDE`) and everything else real: the compiled graph, the shop's commands, the
sample's tests and the hidden checks. Its implementers build by the reference solutions of evals/checks/."""
import dataclasses
import json
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import langgraph_prompts
import pytest
import toolchain
from evaluation_world import EVALS, MODULES, World, committed
from plugin_found import CONTEXT
from plumbing import layout

agent_call, attempt_node, prepare, run = (MODULES[n] for n in ("agent_call", "attempt_node", "prepare", "run"))


def unit():
    """attempt_graph, on the same prepare as evaluation_world's modules; another folder's module of that name is put
    back, as evaluation_world does."""
    others = sys.modules.pop("prepare", None)
    sys.modules["prepare"] = prepare
    sys.path.insert(0, str(EVALS))
    try:
        return run.unit("graph")
    finally:
        sys.path.remove(str(EVALS))
        del sys.modules["prepare"]
        if others:
            sys.modules["prepare"] = others


attempt_graph = unit()
TASKS = ("graph-two", "graph-ask")
CLAUDE = r'''#!%s
import fcntl, json, os, pathlib, re, shutil, subprocess, sys, time
here, argv = pathlib.Path(__file__).parent, sys.argv[1:]
def opt(name):
    return argv[argv.index(name) + 1] if name in argv else None
prompt, session, agent = opt("-p"), opt("--session-id"), opt("--agent")
item = re.search(r"\bitem (i\d+)\b", prompt)
item = item and item.group(1)
what = "review" if agent == "pr-reviewer" else "build" if prompt.startswith("You build") else "repair"
asks = any("retention" in p.read_text() for p in pathlib.Path.cwd().glob(".shop/backlog/i4.md"))
named = json.loads((here / "behaviours.json").read_text())
said = named.get("%%s %%s" %% (what, item), "") or (asks and named.get("%%s %%s ask" %% (what, item), "")) or ""
with open(here / "lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    with open(here / "calls.jsonl", "a") as out:
        out.write(json.dumps({"argv": argv, "what": what, "item": item, "session": session, "cwd": os.getcwd(),
                              "beside": [os.path.join(d, f) for d, _, held in os.walk(here.parent / "tmp") for f in held]}) + "\n")
folder = pathlib.Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / "p"
folder.mkdir(parents=True, exist_ok=True)
tool = {"type": "tool_use", "name": "Bash", "input": {"command": "cat %%s/x" %% said[6:] if said[:6] == "reach " else "ls"}}
(folder / (session + ".jsonl")).write_text(json.dumps({
    "type": "assistant", "sessionId": session, "requestId": session, "timestamp": "2026-12-12T10:00:00Z", "message": {
        "model": "claude-haiku-4-5-20251001", "content": [tool],
        "usage": {"input_tokens": 1000, "output_tokens": 100, "cache_read_input_tokens": 10}}}) + "\n")
def ends(text, **more):
    print(json.dumps({"type": "result", "is_error": False, "result": text, "total_cost_usd": 0.25, **more}))
    sys.exit(0)
def git(*words, check=True):
    return subprocess.run(["git", "-C", tree, *words], check=check, capture_output=True, text=True).stdout
if said == "sleep":
    time.sleep(60)
if said == "overloaded":
    ends("API Error: 529 Overloaded", is_error=True, total_cost_usd=0.0)
if said == "ask":
    ends("", structured_output={"outcome": "refused", "reason": "open question", "question": "After how many days?"})
if said == "dollars":
    ends("", is_error=True, subtype="error_max_budget_usd")
if said == "fails":
    ends("", structured_output={"outcome": "failed", "reason": "words of an agent"})
if said == "garbled":
    ends("It is built. {'outcome': \"outcome\"}")
if what == "review":
    ends("## Verdict\n\nIt holds.\n\n## Findings\n\nNone.\n")
trees = subprocess.run(["git", "worktree", "list"], capture_output=True, text=True).stdout
tree = next(x.split()[0] for x in trees.splitlines() if x.endswith("-%%s]" %% item))
solution = {"build i3": "tag", "build i4": "restore"}.get("%%s %%s" %% (what, item), "both")
if what == "repair" and "conflicts with" in prompt:
    git("merge", "--no-commit", re.search(r"conflicts with (\S+) in", prompt).group(1), check=False)
    git("checkout", "HEAD", "--", ".", ":!CHANGES.md")     # the shop gathers the items' lines itself
shutil.copytree(here / "solutions" / solution, tree, dirs_exist_ok=True)
for path in pathlib.Path(tree).glob("*/capabilities/notes.md"):
    path.write_text(re.sub(r"(?m)^unbuilt: .*$", "unbuilt: []", path.read_text()))
if said == "wrong":
    path = pathlib.Path(tree, "notes.py")
    path.write_text(path.read_text().replace('note["status"] = "kept"', 'note["status"], note["tags"] = "kept", []'))
if said == "clash":
    pathlib.Path(tree, "CHANGES.md").write_text("Of %%s.\n" %% item)
git("add", "-A")
git("commit", "--allow-empty", "-qm", "%%s of %%s" %% (what, item), "--trailer", "Item: " + item)
ends("", structured_output={"outcome": "done"})
''' % sys.executable


class Graphs(World):
    """A home with the sample product and its two standard batches, and a scripted claude that builds by the reference
    solutions, but what `behaves` says of an agent, `{"<build|repair|review> <item>": what}`."""

    def __init__(self, folder):
        super().__init__(folder)
        shutil.rmtree(self.home / "sample")
        shutil.copytree(EVALS / "sample", self.home / "sample")
        for name in TASKS:
            for kind in ("tasks", "checks"):
                shutil.copytree(EVALS / kind / name, self.home / kind / name, ignore=shutil.ignore_patterns("__pycache__"))
        committed(self.home)
        (self.bin / "claude").write_text(CLAUDE)
        for name, task in (("tag", "tag"), ("restore", "restore"), ("both", "graph-two")):
            held, made = EVALS / "checks" / task / "reference", self.bin / "solutions" / name
            tests = layout.located(held).relative(layout.located(held).tests)
            made.mkdir(parents=True)
            shutil.copy(held / "notes.py", made)
            shutil.copytree(held / tests, made / tests)
        self.behaves()

    def behaves(self, **said):
        (self.bin / "behaviours.json").write_text(json.dumps({k.replace("_", " "): v for k, v in said.items()}))


def environment(world, monkeypatch):
    """This process given the world's `claude`, its transcripts' folder and its temporary folder."""
    for name in ("PATH", "CLAUDE_CONFIG_DIR", "GH_TOKEN"):
        monkeypatch.setenv(name, world.env[name])
    monkeypatch.setattr(tempfile, "tempdir", str(world.tmp))


def other_version(folder):
    """(a clone of this repository, its commit of another version of the graph: other words in a build's prompt)."""
    top = (CONTEXT / prepare.ran(["git", "rev-parse", "--show-cdup"], CONTEXT).strip()).resolve()
    context = folder / CONTEXT.relative_to(top)

    def git(*words, text=None):
        return subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.com", *words], cwd=context,
                              input=text, check=True, capture_output=True, text=True).stdout.strip()
    prepare.ran(["git", "clone", "-q", "--shared", "--no-checkout", top, folder], folder.parent)
    context.mkdir(parents=True)
    path = (Path(langgraph_prompts.__file__)).relative_to(CONTEXT).as_posix()
    held = git("show", "HEAD:./" + path)
    assert "You build task" in held
    git("read-tree", "HEAD")
    blob = git("hash-object", "-w", "--stdin", text=held.replace("You build task", "You build test first task") + "\n")
    git("update-index", "--cacheinfo", "100644,%s,%s" % (blob, (context / path).relative_to(folder).as_posix()))
    return context, git("commit-tree", git("write-tree"), "-p", "HEAD", "-m", "Another version of the graph")


@pytest.fixture(scope="module")
def evaluated(tmp_path_factory):
    """(the world, the commit) of an evaluation of both standard batches, its variation another version of the graph."""
    toolchain.require()
    folder = tmp_path_factory.mktemp("evaluated")
    world = Graphs(folder)
    world.behaves(build_i4_ask="ask")
    with pytest.MonkeyPatch.context() as patch:
        environment(world, patch)
        context, commit = other_version(folder / "clone")
        patch.setattr(prepare, "CONTEXT", context)
        world.evaluation(tasks=TASKS, limit=50)
        path = world.home / "evaluations" / "e.toml"
        path.write_text(path.read_text().replace('[variation]\nplugin = "HEAD"', '[variation]\nplugin = "%s"' % commit))
        assert run.main(["e", "--home", str(world.home), "--store", str(world.store)]) == 0
    return world, commit


@pytest.mark.xdist_group("evaluated")
def test_a_graph_passes_where_every_item_is_delivered_or_rightly_asked_of(evaluated):
    kept = evaluated[0].kept("attempts")
    assert {k: (e["end"], e["reason"], e["asked"], e["finish"], e["reviews"]) for k, e in kept.items()} == {
        "%s.%s.1" % (t, a): ("passed", None, t == "graph-ask", "accepted", 1) for t in TASKS for a in ("baseline", "variation")}
    assert evaluated[0].left() == []


@pytest.mark.xdist_group("evaluated")
def test_the_figures_are_those_of_the_whole_run(evaluated):
    found = evaluated[0].kept("attempts")["graph-two.baseline.1"]
    assert Counter(a["operation"] for a in found["agents"]) == {"implementers.build": 2, "reviews.review": 1}
    assert (found["cost"], found["requests"], found["output_tokens"], found["denials"]) == (0.75, 3, 300, 0)
    assert found["seconds"] > sum(a["seconds"] for a in found["agents"])
    replies = evaluated[0].folder / "replies"
    assert len(list(replies.glob("graph-two.baseline.1.*.reply.txt"))) == 3
    assert "# batch-3\n" in (replies / "graph-two.baseline.1.diff").read_text()


@pytest.mark.xdist_group("evaluated")
def test_a_version_of_the_graph_is_the_one_of_its_commit(evaluated):
    world, commit = evaluated
    plan = json.loads((world.folder / "plan.json").read_text())
    assert plan["arms"]["variation"]["commit"] == commit != plan["arms"]["baseline"]["commit"]
    builds = [c["argv"] for c in world.calls() if c["what"] == "build"]
    models = {a[a.index("--model") + 1]: ("You build test first task" in a[a.index("-p") + 1], "--effort" in a) for a in builds}
    assert len(builds) == 8 and models == {"base": (False, False), "other": (True, True)}
    assert all("--effort" not in c["argv"] for c in world.calls() if c["what"] == "review")


@pytest.fixture(scope="module")
def arm(tmp_path_factory):
    toolchain.require()
    return prepare.arm("baseline", prepare.commit_of("HEAD"), {}, tmp_path_factory.mktemp("arm"))


@pytest.fixture
def attempted(tmp_path, arm, monkeypatch):
    """One attempt run on its own: (what it returns, the world, its ledger)."""
    def made(name="graph-two", said=None, **task):
        world = Graphs(tmp_path)
        world.behaves(**(said or {}))
        environment(world, monkeypatch)
        ledger = agent_call.Ledger(tmp_path / "spending")
        held = dataclasses.replace(prepare.task(world.home, name), **task)
        found = attempt_graph.run(prepare.Attempt(held, arm, 1, world.home, (str(CONTEXT),)), ledger, tmp_path / "replies")
        assert world.left() == []
        return found, world, ledger
    return made


@pytest.mark.parametrize(("name", "said", "reason", "asked"), [
    ("graph-two", {"build_i4": "wrong"}, "test_a_restored_note_is_as_it_was", False),
    ("graph-two", {"build_i4": "ask"}, "asked where no question is due", True),
    ("graph-ask", {}, "test_the_retention_item_is_parked_with_a_question", False),     # parked: its finish refused
    ("graph-ask", {"build_i3": "ask", "build_i4": "ask"}, "batch abandoned", True)])
def test_a_graph_that_ends_wrong_fails(attempted, name, said, reason, asked):
    found, *_ = attempted(name, said)
    assert (found["end"], found["asked"]) == ("failed", asked) and reason in found["reason"], found


def test_two_items_that_conflict_are_settled_and_the_repair_is_counted(attempted):
    found, world, _ = attempted(said={"build_i3": "clash", "build_i4": "clash"})
    assert (found["end"], found["repairs"]) == ("passed", 1), found
    assert [c["what"] for c in world.calls()].count("repair") == 1


@pytest.mark.parametrize(("said", "task", "reason"), [
    ({"build_i3": "sleep"}, {"timeout": 5}, "timed out"), ({}, {"budget": 0.1}, "budget reached"),
    ({"build_i3": "garbled"}, {}, "the run ended refused"),     # no structured_output: its node run is broken
    ({"build_i3": "dollars"}, {}, "the run ended refused"), ({"build_i3": "fails"}, {}, "the run ended refused")])
def test_a_run_with_no_end_of_its_own_is_broken(attempted, said, task, reason):
    found, world, ledger = attempted(said=said, **task)
    assert found["end"] == "broken" and found["reason"].startswith(reason), found
    assert "words of an agent" not in found["reason"] and ("budget reached" in found["reason"]) == (
        said.get("build_i3") == "dollars" or "budget" in task), found
    assert found["cost"] == pytest.approx(ledger.spent()) and not [c for c in world.calls() if c["what"] == "review"]


def test_a_provider_that_fails_two_agents_at_once_is_one_try(attempted):
    found, world, ledger = attempted(said={"build_i3": "overloaded", "build_i4": "overloaded"})
    assert found["end"] == "provider failed" and ledger.tries("graph-two.baseline.1") == 1
    assert len(world.calls()) <= 2


def test_an_agent_gets_what_the_attempt_has_left_and_a_call_outside_is_found_in_any(attempted):
    found, world, _ = attempted(said={"review_None": "reach %s" % CONTEXT}, budget=0.15)     # counted at 0.60
    budgets = {c["what"]: c["argv"][c["argv"].index("--max-budget-usd") + 1] for c in world.calls()}
    assert budgets == {"build": "0.15", "review": "0.10"}     # the two builds spend 0.50
    assert (found["end"], found["reason"]) == ("reached outside", "Bash: %s" % CONTEXT)


def test_no_file_of_its_task_is_left_where_an_agent_starts(attempted):
    _, world, _ = attempted()
    found = {Path(p).relative_to(world.tmp).parts for c in world.calls() for p in c["beside"]}
    assert len({p[0] for p in found if p[0].startswith(prepare.PREFIX)}) == 1     # the attempt's own folder
    assert {p[-1] for p in found if not p[0].startswith(prepare.PREFIX)} == {"sed"}     # the graph's guard of it
    assert "task.toml" not in {p[-1] for p in found}


def test_an_evaluation_of_a_graph_without_langgraph_is_refused(attempted, monkeypatch):
    monkeypatch.setattr(attempt_graph.graph_library, "installed", lambda: False)
    with pytest.raises(prepare.Refused, match="langgraph=="):
        attempted()


def test_the_standard_batches_are_in_form_and_hold_the_checks_of_their_items():
    tasks = {n: prepare.task(EVALS, n) for n in TASKS}
    assert {n: (t.unit, t.question_due, attempt_graph.reserved(t)) for n, t in tasks.items()} == {
        "graph-two": ("graph", False, 8.0), "graph-ask": ("graph", True, 8.0)}
    checks = EVALS / "checks"
    for name, held in (("graph-two", ("tag", "restore")), ("graph-ask", ("tag",))):
        for task in held:
            assert (checks / name / (task + ".py")).read_text() == (checks / task / "check.py").read_text()
        assert (checks / name / "every_task.py").read_text() == (checks / "tag" / "every_task.py").read_text()


def test_the_check_of_two_items_fails_on_the_sample_and_passes_on_their_reference(tmp_path):
    attempt = SimpleNamespace(home=EVALS, task=prepare.task(EVALS, "graph-two"))
    tree = shutil.copytree(EVALS / "sample", tmp_path / "tree")

    def failed():
        return attempt_node.checked(attempt, SimpleNamespace(folder=tmp_path, env={}), {}, str(tree), "")
    assert set(failed().split(", ")) == {
        "test_a_note_without_a_tag_is_refused", "test_a_restored_note_is_as_it_was",
        "test_a_kept_note_is_refused_and_nothing_is_stored", "test_a_restored_note_is_removed_again"}
    shutil.copytree(EVALS / "checks" / "graph-two" / "reference", tree, dirs_exist_ok=True)
    assert failed() is None
