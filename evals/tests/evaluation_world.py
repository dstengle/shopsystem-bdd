"""What the tests of an evaluation's run share: a repository of its own holding an evaluations' home (`evals/`) and, as
the plugin of every arm (`shopfloor/plugin`), a stand-in shop program (`SHOP`), and run.py run over them (`World`).

The stand-in answers what an attempt asks of a shop program: `work context paths`, `work batch start` (a batch of every
item of the backlog, numbered across every attempt, on a branch with a worktree of its own), `work show` and `work
batch run`, which writes the batch's run log in its driver folder from `behaviour.json` beside it, or refuses for
want of its toolchain, naming it. Each request it is given is kept as a line of `$EVALS_SHOP_CALLS`. No agent runs."""
import json
import subprocess
import sys

import run

ITEM = """---
id: item/example.org/notes/notes-cli/i1
kind: item
status: ready
provenance: own
depends_on: []
---

# A greeting is kept
"""
TASK = 'unit = "graph"\ngrade = "easy"\nquestion_due = %s\ntimeout = %d\nbudget = 0.5\n'
CHECK = """import os
import pathlib

def test_the_batch_has_its_worktree():
    assert pathlib.Path(os.environ["SHOP_EVAL_WORKTREE"]).is_dir()
"""
EVALUATION = 'tasks = ["greet"]\nattempts = 1\nspend_limit = 10\n[baseline]\nplugin = "HEAD"\n' \
             '[variation]\nplugin = "HEAD"\n[variation.nodes."implementers.build"]\nmodel = "sonnet"\n'
SHOP = r'''import fcntl, json, os, pathlib, re, subprocess, sys, time
here, cwd, argv = pathlib.Path(__file__).resolve().parent, pathlib.Path.cwd(), [a for a in sys.argv[1:] if a != "--json"]
behaviour = json.loads((here.parent / "behaviour.json").read_text())
calls = pathlib.Path(os.environ["EVALS_SHOP_CALLS"])
def said(outcome, content=None, errors=()):
    print(json.dumps({"outcome": outcome, "content": content, "errors": list(errors), "notices": []}))
    sys.exit(0)
def git(*words):
    return subprocess.run(["git", *words], cwd=cwd, check=True, capture_output=True, text=True).stdout
with open(str(calls) + ".lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    before = [json.loads(x) for x in calls.read_text().splitlines()] if calls.is_file() else []
    with calls.open("a") as out:
        out.write(json.dumps({"argv": argv, "cwd": str(cwd)}) + "\n")
backlog, trees = cwd / ".shop" / "backlog", cwd / ".shop" / "worktrees"
if argv[:3] == ["work", "context", "paths"]:
    said("returned", {"backlog": str(backlog), "delivery": str(cwd / ".shop" / "delivery.toml"),
                      "plugin-version": str(cwd / ".shop" / "plugin-version"), "scratch": str(cwd / ".shop" / "scratch")})
if argv[:3] == ["work", "batch", "start"]:
    batch = "batch-%d" % (1 + sum(c["argv"][:3] == ["work", "batch", "start"] for c in before))
    for path in backlog.glob("*.md"):
        path.write_text(path.read_text().replace("status: ready", "status: in-batch"))
    git("branch", batch)
    git("worktree", "add", "-q", str(trees / batch), batch)
    said("done", "%s building: %s" % (batch, ", ".join(sorted(p.stem for p in backlog.glob("*.md")))))
if argv[:2] == ["work", "show"]:
    text = (backlog / (argv[2] + ".md")).read_text()
    said("returned", {"item": {"status": re.search(r"(?m)^status: (\S+)$", text).group(1)}})
if argv[:3] == ["work", "batch", "run"]:
    if behaviour.get("toolchain") == "missing":
        said("refused", None, [{"reason": "graph library missing", "names": ["graph library:langgraph",
                                                                            "version:1.3.0"]}])
    driver = trees / ("%s-driver" % argv[3])
    driver.mkdir(parents=True, exist_ok=True)
    with (driver / "node-runs.jsonl").open("a") as out:
        for entry in behaviour.get("node runs", []):
            out.write(json.dumps(entry) + "\n")
    time.sleep(behaviour.get("sleep", 0))
    outcome = behaviour.get("outcome", "done")
    (driver / "graph-run-1.json").write_text(json.dumps({"shipped graph": "graph-shipped.py", "outcome": outcome,
                                                         "runs": behaviour.get("runs", [])}))
    said(outcome, {"batch": argv[3], "status": "awaiting-merge", "graph run": str(driver / "graph-run-1.json")},
         [] if outcome == "done" else [{"reason": "a task failed", "names": ["task:t1"]}])
said("refused", None, [{"reason": "no such request", "names": argv}])
'''


def git(folder, *words):
    return subprocess.run(["git", *words], cwd=folder, check=True, capture_output=True, text=True).stdout


class World:
    """The repository at `folder`: the home with the task `greet` and the evaluation `e`, the stand-in shop program
    behaving as `behave` says, and the store run.py keeps the evaluation in."""

    def __init__(self, folder, timeout=60, due=False):
        self.top, self.store, self.calls = folder / "repo", folder / "store", folder / "calls.jsonl"
        self.home, self.plugin = self.top / "evals", self.top / "shopfloor" / "plugin"
        for path, text in ((self.home / "sample" / "notes.py", "print('notes')\n"),
                           (self.home / "sample" / ".shop" / "delivery.toml", "# settings\n"),
                           (self.home / "tasks" / "greet" / "task.toml", TASK % (str(due).lower(), timeout)),
                           (self.home / "tasks" / "greet" / "item.md", ITEM),
                           (self.home / "checks" / "greet" / "check.py", CHECK),
                           (self.home / "evaluations" / "e.toml", EVALUATION),
                           (self.plugin / "scripts" / "shop", SHOP),
                           (self.plugin / ".claude-plugin" / "plugin.json", '{"version": "9.9.9"}\n')):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        (folder / "claude").mkdir()
        self.env = {"EVALS_SHOP_CALLS": str(self.calls), "CLAUDE_CONFIG_DIR": str(folder / "claude")}
        self.behave({})

    def behave(self, behaviour):
        """The stand-in's behaviour, committed, as an arm's plugin is taken from a commit."""
        (self.plugin / "behaviour.json").write_text(json.dumps(behaviour))
        if not (self.top / ".git").is_dir():
            git(self.top, "init", "-q", "-b", "main")
        git(self.top, "add", "-A")
        git(self.top, "-c", "user.name=T", "-c", "user.email=t@example.org", "commit", "-q", "--allow-empty", "-m", "home")

    def run(self, monkeypatch, capsys, *more):
        """(run.py's exit, what it printed, what it printed as an error) of the evaluation `e`."""
        for name, value in self.env.items():
            monkeypatch.setenv(name, value)
        monkeypatch.setattr(sys, "argv", ["run.py"])
        code = run.main(["e", "--home", str(self.home), "--store", str(self.store), *more])
        out, err = capsys.readouterr()
        return code, out, err

    @property
    def folder(self):
        [found] = self.store.iterdir()
        return found

    def kept(self):
        """{ident: the attempt's end} the evaluation's folder keeps."""
        return {p.stem: json.loads(p.read_text()) for p in sorted((self.folder / "attempts").glob("*.json"))}

    def recorded(self):
        """The attempts as the report's record holds them."""
        text = (self.folder / "report.md").read_text()
        return json.loads(text.split("```json\n", 1)[1].rsplit("\n```", 1)[0])["ends"]

    def requests(self, *words):
        """Each request of the stand-in that begins with `words`, as {argv, cwd}."""
        held = [json.loads(x) for x in self.calls.read_text().splitlines()] if self.calls.is_file() else []
        return [c for c in held if c["argv"][:len(words)] == list(words)]
