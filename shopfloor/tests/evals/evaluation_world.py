"""What the evaluations' tests share (i1460): a home of standard tasks made from the plugin's example notes context in
place of the sample product, a scripted `claude`, and evals/run.py run over them (`World`). No real agent runs: the
`claude` first on PATH is `CLAUDE` below, which does what `behaviours.json` says of its model, one entry a call (the
last one again and again), writes the transcript a real one would and prints a final result."""
import importlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import shop_run
from docs_testing import EXAMPLE
from plugin_found import CONTEXT
from plumbing import layout

EVALS = CONTEXT / "evals"
SHARED = ("prepare", "report", "run")     # names another folder's module may have too, as release/prepare.py has


def _modules():
    """evals/'s modules by name. Every test module of a worker shares one sys.modules and sys.path, so the folder and the
    SHARED names are taken out again, and another folder's module of such a name is put back."""
    others = {n: sys.modules.pop(n) for n in SHARED if n in sys.modules}
    sys.path.insert(0, str(EVALS))
    try:
        return {n: importlib.import_module(n) for n in (*SHARED, "agent_call", "attempt_node", "gh_stub")}
    finally:
        sys.path.remove(str(EVALS))
        for name in SHARED:
            sys.modules.pop(name, None)
        sys.modules.update(others)


MODULES = _modules()

ITEM = """---
id: item/example.org/notes/notes-cli/i1
kind: item
status: ready
provenance: own
value:
urgency:
size:
depends_on: []
---

# %s

## Notes

%s

## Chore

Files:
- greeting.txt

Check: `grep -q hello greeting.txt`
"""
TASK = 'unit = "node"\ngrade = "easy"\nquestion_due = %s\ntimeout = %d\nbudget = 0.5\n'
CHECK = """import os
import pathlib

def test_the_greeting_says_hello():
    assert (pathlib.Path(os.environ["SHOP_EVAL_WORKTREE"]) / "greeting.txt").read_text() == "hello\\n"
"""
ASKS = """import json
import os
import pathlib
import subprocess

def test_it_asks_and_changes_nothing():
    said = json.loads(pathlib.Path(os.environ["SHOP_EVAL_REPLY"]).read_text())
    assert said["outcome"] == "refused" and said["question"]
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=os.environ["SHOP_EVAL_WORKTREE"], capture_output=True, text=True)
    assert head.stdout.strip() == os.environ["SHOP_EVAL_BASE"]
"""
CLAUDE = r'''#!%s
import fcntl, json, os, pathlib, subprocess, sys, time
here, argv = pathlib.Path(__file__).parent, sys.argv[1:]
def opt(name):
    return argv[argv.index(name) + 1] if name in argv else None
model, session = opt("--model"), opt("--session-id")
with open(here / "lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    said = json.loads((here / "behaviours.json").read_text())
    what = said[model].pop(0) if len(said[model]) > 1 else said[model][0]
    (here / "behaviours.json").write_text(json.dumps(said))
    with open(here / "calls.jsonl", "a") as out:
        out.write(json.dumps({"argv": argv, "cwd": os.getcwd(), "env": dict(os.environ), "pid": os.getpid(),
                              "session": session, "what": what}) + "\n")
tool = {"type": "tool_use", "name": "Bash", "input": {"command": "cat %%s/x" %% what[6:] if what[:6] == "reach " else "ls"}}
folder = pathlib.Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / "p"
folder.mkdir(parents=True, exist_ok=True)
with open(folder / (session + ".jsonl"), "w") as out:
    for k in range(2):
        out.write(json.dumps({"type": "assistant", "sessionId": session, "requestId": session + str(k),
                              "timestamp": "2026-12-12T10:00:0%%dZ" %% k, "message": {
            "model": "claude-haiku-4-5-20251001", "content": [tool],
            "usage": {"input_tokens": 100000, "output_tokens": 10000, "cache_read_input_tokens": 0}}}) + "\n")
    if what == "sleep":
        out.write('{"type": "assis')
if what == "sleep":
    time.sleep(60)
def ends(**more):
    print(json.dumps({"type": "result", "is_error": False, "result": "", "total_cost_usd": 0.25, **more}))
    sys.exit(0)
def replies(**reply):
    print(json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Here it is."}]}}))
    ends(result=json.dumps(reply), structured_output=reply)
if what == "overloaded":
    ends(is_error=True, result="API Error: 529 Overloaded", total_cost_usd=0.0)
if what == "budget":
    ends(is_error=True, subtype="error_max_budget_usd", total_cost_usd=0.5)
if what == "silent":
    ends(result="I am done.")
if what == "ask":
    replies(outcome="refused", reason="open question", question="Which greeting?")
if what == "refuse":
    replies(outcome="refused", reason="too hard")
tree = subprocess.run(["git", "worktree", "list"], capture_output=True, text=True).stdout
tree = next(x.split()[0] for x in tree.splitlines() if x.endswith("-i1]"))
pathlib.Path(tree, "greeting.txt").write_text("bye\n" if what == "wrong" else "hello\n")
subprocess.run(["git", "-C", tree, "add", "-A"], check=True)
subprocess.run(["git", "-C", tree, "commit", "-qm", "A greeting", "--trailer", "Item: i1"], check=True)
replies(outcome="done")
''' % sys.executable


def committed(folder):
    for words in (["init", "-q", "-b", "main"], ["add", "-A"],
                  ["-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "home"]):
        subprocess.run(["git", *words], cwd=folder, check=True, capture_output=True)


class World:
    """A home with the tasks `greet` (to build) and `ask` (a question is due), a store and the scripted claude."""

    def __init__(self, folder):
        self.home, self.store, self.bin, self.tmp = (folder / n for n in ("home", "store", "bin", "tmp"))
        for made in (self.home, self.bin, self.tmp):
            made.mkdir()
        shutil.copytree(EXAMPLE, self.home / "sample")
        tests = layout.located(self.home / "sample").tests
        tests.mkdir()
        (tests / "test_notes.py").write_text("def test_the_notes_are_kept():\n    assert True\n")
        self.task("greet", ITEM % ("A greeting is kept", "It says hello."), CHECK)
        self.task("ask", ITEM % ("Some greeting is kept", "Nobody says which."), ASKS, due=True)
        committed(self.home)
        (self.bin / "claude").write_text(CLAUDE)
        (self.bin / "claude").chmod(0o755)
        self.env = {**os.environ, "PATH": "%s:%s" % (self.bin, os.environ["PATH"]), "TMPDIR": str(self.tmp),
                    "CLAUDE_CONFIG_DIR": str(folder / "claude"), "GH_TOKEN": "secret"}

    def task(self, name, item, check, due=False, timeout=60):
        given, checks = self.home / "tasks" / name, self.home / "checks" / name
        for made in (given, checks):
            made.mkdir(parents=True, exist_ok=True)
        (given / "task.toml").write_text(TASK % ("true" if due else "false", timeout))
        (given / "item.md").write_text(item)
        (checks / "check.py").write_text(check)

    def evaluation(self, tasks=("greet",), attempts=1, limit=10, parallel=4, plugin="HEAD"):
        """The evaluation `e`: the baseline on the model `base`, the variation on `other`."""
        arm = '\n[%s]\nplugin = "%s"\n[%s.nodes."implementers.build"]\nmodel = "%s"\n'
        (self.home / "evaluations").mkdir(exist_ok=True)
        (self.home / "evaluations" / "e.toml").write_text(
            "tasks = %s\nattempts = %d\nspend_limit = %s\nparallel = %d\n" % (json.dumps(list(tasks)), attempts, limit,
                                                                            parallel)
            + arm % ("baseline", plugin, "baseline", "base") + arm % ("variation", plugin, "variation", "other")
            + 'effort = "low"\n')

    def behave(self, base, other):
        (self.bin / "behaviours.json").write_text(json.dumps({"base": base, "other": other}))

    def words(self, *more):
        return [EVALS / "run.py", "e", "--home", str(self.home), "--store", str(self.store), *more]

    def run(self, *more):
        return shop_run.run(*self.words(*more), env=self.env, timeout=300)

    def start(self, *more):
        return shop_run.start(*self.words(*more), env=self.env)

    @property
    def folder(self):
        [found] = self.store.iterdir()
        return found

    def kept(self, kind):
        return {p.stem: json.loads(p.read_text()) for p in sorted((self.folder / kind).glob("*.json"))}

    def calls(self):
        path = self.bin / "calls.jsonl"
        return [json.loads(x) for x in path.read_text().splitlines()] if path.is_file() else []

    def left(self):
        """The attempts' folders still there."""
        return [p.name for p in Path(self.tmp).glob("shop-eval-*")]
