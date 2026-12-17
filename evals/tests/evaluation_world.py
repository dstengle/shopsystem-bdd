"""What the tests of an evaluation's run share: a repository of its own holding an evaluations' home (`evals/`) and, as
the plugin of every arm (`shopfloor/plugin`), a stand-in shop program (`SHOP`), and run.py run over them (`World`).
The plugin's graph holds the graph nodes `World`'s `held` names.

The stand-in answers what an attempt asks of a shop program: `work context paths`, `work batch start` (a batch of every
item of the backlog, numbered across every attempt, on a branch with a worktree of its own, and so each item's task,
`<batch>-<item>`), `work show`, `work batch run` and `work batch node`, which write the batch's run log in its driver
folder from `behaviour.json` beside it, or refuse for want of its toolchain, naming it (the node's response holds its
node run, with the `reply` behaviour.json gives, done by default), and `work batch done`, which answers the
`acceptance` behaviour.json gives, done by default, and `work batch findings`, which reads a reply whose text is a JSON
object of its `findings` and refuses any other as outside the findings form. Each request it is given is kept as a line of `$EVALS_SHOP_CALLS`, with the arm it
is of (the variation's checkout has node settings). Where `behaviour.json` names an agent, the batch's run starts
`claude`, which the attempt's PATH finds as evals' wrapper, and behind it a stand-in agent program (`AGENT`), first
on the PATH the run is given, which keeps how it was started in `$EVALS_AGENT_CALLS` (`World.agents`). No real agent
runs."""
import json
import os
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
TASK = 'unit = "%s"\ngrade = "easy"\nquestion_due = %s\ntimeout = %d\nbudget = 0.5\n'
NODE = "implementers.build"     # the graph node a task of the unit `node` names
CHECK = """import os
import pathlib

def test_the_batch_has_its_worktree():
    assert pathlib.Path(os.environ["SHOP_EVAL_WORKTREE"]).is_dir()
"""
UNMET = "def test_the_greeting_is_kept():\n    assert False\n"
CHANGE = "print('notes, the greeting kept')\n"     # the prepared change of a review task: its notes.py
EVALUATION = 'tasks = ["greet"]\nattempts = 1\nspend_limit = %s\n[baseline]\nplugin = "HEAD"\n' \
             '[variation]\nplugin = "HEAD"\n[variation.nodes."implementers.build"]\nmodel = "sonnet"\n'
PROVIDER_FAILED = {"operation": "implementers.build", "start": "2026-12-16T10:00:00.000+00:00", "duration": 1.0,
                   "outcome": "broken", "reason": "API Error: 529 Overloaded", "cost": 0.01, "tokens": None,
                   "permission denials": None, "session": "9c3f4e5d-0000-4c4a-9d3e-2a7b9c1d0e14"}
SHOP = r'''import fcntl, json, os, pathlib, re, subprocess, sys, time
here, cwd, argv = pathlib.Path(__file__).resolve().parent, pathlib.Path.cwd(), [a for a in sys.argv[1:] if a != "--json"]
behaviour = json.loads((here.parent / "behaviour.json").read_text())
PROVIDER_FAILED = behaviour["provider run"]     # the node run of a try whose provider failed
calls = pathlib.Path(os.environ["EVALS_SHOP_CALLS"])
def said(outcome, content=None, errors=()):
    print(json.dumps({"outcome": outcome, "content": content, "errors": list(errors), "notices": []}))
    sys.exit(0)
def git(*words):
    return subprocess.run(["git", *words], cwd=cwd, check=True, capture_output=True, text=True).stdout
settings = cwd / ".shop" / "delivery.toml"
held = settings.read_text() if settings.is_file() else None     # the delivery settings of the checkout
arm = "variation" if held and "[nodes." in held else "baseline"
with open(str(calls) + ".lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    before = [json.loads(x) for x in calls.read_text().splitlines()] if calls.is_file() else []
    with calls.open("a") as out:
        out.write(json.dumps({"argv": argv, "cwd": str(cwd), "arm": arm, "settings": held}) + "\n")
backlog, trees = cwd / ".shop" / "backlog", cwd / ".shop" / "worktrees"
if argv[:3] == ["work", "context", "paths"]:
    said("returned", {"backlog": str(backlog), "delivery": str(cwd / ".shop" / "delivery.toml"),
                      "plugin-version": str(cwd / ".shop" / "plugin-version"), "scratch": str(cwd / ".shop" / "scratch")})
if argv[:3] == ["work", "batch", "start"]:
    batch = "batch-%d" % (1 + sum(c["argv"][:3] == ["work", "batch", "start"] for c in before))
    for path in backlog.glob("*.md"):
        path.write_text(path.read_text().replace("status: ready", "status: in-batch"))
    for name in [batch] + ["%s-%s" % (batch, p.stem) for p in sorted(backlog.glob("*.md"))]:     # its tasks' too
        git("branch", name)
        git("worktree", "add", "-q", str(trees / name), name)
    said("done", "%s building: %s" % (batch, ", ".join(sorted(p.stem for p in backlog.glob("*.md")))))
if argv[:2] == ["work", "show"]:
    text = (backlog / (argv[2] + ".md")).read_text()
    said("returned", {"item": {"status": re.search(r"(?m)^status: (\S+)$", text).group(1)}})
if argv[:3] == ["work", "batch", "findings"]:     # a reply in the form is a JSON list of its review findings
    reply = pathlib.Path(argv[argv.index("--reply") + 1])
    try:
        findings = json.loads(reply.read_text())["findings"]
    except (OSError, ValueError, KeyError, TypeError):
        said("refused", None, [{"reason": "reply outside the findings form", "names": ["file:%s" % reply]}])
    said("returned", {"reply": str(reply), "verdict": None, "earlier": [], "findings": findings})
if argv[:3] == ["work", "batch", "done"]:
    outcome = behaviour.get("acceptance", "done")
    said(outcome, {"batch": argv[3], "task": argv[4]}, [] if outcome == "done" else [{"reason": "tests failed",
                                                                                      "names": ["test_x"]}])
def ran(batch):
    """The run log of `batch` written as behaviour.json says, its agent run; whether its provider failed."""
    if behaviour.get("toolchain") == "missing":
        said("refused", None, [{"reason": "graph library missing", "names": ["graph library:langgraph",
                                                                            "version:1.3.0"]}])
    driver = trees / ("%s-driver" % batch)
    driver.mkdir(parents=True, exist_ok=True)
    tried = sum(c["argv"][:3] == argv[:3] and c["arm"] == arm for c in before)
    failed = tried < behaviour.get("provider failed", 0)
    with (driver / "node-runs.jsonl").open("a") as out:
        for entry in [PROVIDER_FAILED] if failed else behaviour.get("node runs", []):
            out.write(json.dumps(entry) + "\n")
    if behaviour.get("agent") is not None:     # one agent, which runs that many seconds
        subprocess.run(["claude", "-p", "sleep %s" % behaviour["agent"], "--max-budget-usd", "9", "--output-format",
                        "json"], cwd=cwd, capture_output=True)
    time.sleep(0 if failed else behaviour.get("sleep", 0))
    return driver, failed
if argv[:3] == ["work", "batch", "node"]:
    node, batch = argv[argv.index("--node") + 1], argv[argv.index("--request") + 1]
    driver, failed = ran(batch)
    reply = PROVIDER_FAILED if failed else behaviour.get("reply") or {"outcome": "done", "reason": None, "content": {}}
    said("done", {"batch": batch, "graph node": node, "run log": str(driver / "node-runs.jsonl"),
                  "node runs": [{"node": node, "model": "sonnet", "effort": "high", "content": None, **reply}]})
if argv[:3] == ["work", "batch", "run"]:
    driver, failed = ran(argv[3])
    outcome = "broken" if failed else behaviour.get("outcome", "done")
    (driver / "graph-run-1.json").write_text(json.dumps({"shipped graph": "graph-shipped.py", "outcome": outcome,
                                                         "runs": behaviour.get("runs", [])}))
    said(outcome, {"batch": argv[3], "status": "awaiting-merge", "graph run": str(driver / "graph-run-1.json")},
         [] if outcome == "done" else [{"reason": "a task failed", "names": ["task:t1"]}])
said("refused", None, [{"reason": "no such request", "names": argv}])
'''
# the agent program the wrapper starts: it keeps how it was started and sleeps as its prompt says
AGENT = r'''import json, os, sys, time
with open(os.environ["EVALS_AGENT_CALLS"], "a") as out:
    out.write(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd(), "pid": os.getpid(),
                          "settings": sorted(k for k in os.environ if k.startswith("SHOP_EVAL_"))}) + "\n")
words = sys.argv[sys.argv.index("-p") + 1].split()
time.sleep(float(words[1]) if words[0] == "sleep" else 0)
print(json.dumps({"type": "result", "result": "done"}))
'''


def git(folder, *words):
    return subprocess.run(["git", *words], cwd=folder, check=True, capture_output=True, text=True).stdout


class World:
    """The repository at `folder`: the home with the task `greet` and the evaluation `e`, the stand-in shop program
    behaving as `behave` says, and the store run.py keeps the evaluation in."""

    def __init__(self, folder, timeout=60, due=False, spend_limit=10, meets=True, unit="graph", seeds=None,
                 held=(NODE,), evaluation=EVALUATION):
        """`held` the operations of the graph nodes the plugin holds, `evaluation` the text of the file `e`."""
        self.top, self.store, self.calls = folder / "repo", folder / "store", folder / "calls.jsonl"
        self.home, self.plugin = self.top / "evals", self.top / "shopfloor" / "plugin"
        task = TASK % (unit, str(due).lower(), timeout) + ('node = "%s"\n' % NODE if unit == "node" else "")
        if unit == "review":     # its prepared change and its planted findings, {name: {file, lines, names}}
            for path, text in ((self.home / "tasks" / "greet" / "change" / "notes.py", CHANGE),
                               (self.home / "checks" / "greet" / "seeds.toml", "".join(
                                   '[%s]\nfile = "%s"\nlines = %s\nnames = \'%s\'\n' % (
                                       name, s["file"], s["lines"], s["names"]) for name, s in (seeds or {}).items()))):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
        for path, text in ((self.home / "sample" / "notes.py", "print('notes')\n"),
                           (self.home / "sample" / ".shop" / "delivery.toml", "# settings\n"),
                           (self.home / "tasks" / "greet" / "task.toml", task),
                           (self.home / "tasks" / "greet" / "item.md", ITEM),
                           (self.home / "checks" / "greet" / "check.py", CHECK if meets else UNMET),
                           (self.home / "evaluations" / "e.toml", evaluation % spend_limit),
                           (self.plugin / "scripts" / "shop", SHOP),
                           (self.plugin / "graphs" / "batches.run.json",
                            json.dumps({"entry": "batches.run", "nodes": [{"operation": n} for n in held]})),
                           (self.plugin / ".claude-plugin" / "plugin.json", '{"version": "9.9.9"}\n')):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        self.claude, self.agent_calls = folder / "claude", folder / "agents.jsonl"
        self.claude.mkdir()
        agent = folder / "agent" / "claude"
        agent.parent.mkdir()
        agent.write_text("#!%s\n%s" % (sys.executable, AGENT))
        agent.chmod(0o755)
        self.env = {"EVALS_SHOP_CALLS": str(self.calls), "CLAUDE_CONFIG_DIR": str(self.claude),
                    "EVALS_AGENT_CALLS": str(self.agent_calls),
                    "PATH": os.pathsep.join([str(agent.parent), os.environ.get("PATH", "")])}
        self.behave({})

    def behave(self, behaviour):
        """The stand-in's behaviour, committed, as an arm's plugin is taken from a commit; `provider failed` is how
        many first runs of each arm's batches fail for their provider."""
        (self.plugin / "behaviour.json").write_text(json.dumps({**behaviour, "provider run": PROVIDER_FAILED}))
        self.commit()

    def commit(self):
        if not (self.top / ".git").is_dir():
            git(self.top, "init", "-q", "-b", "main")
        git(self.top, "add", "-A")
        git(self.top, "-c", "user.name=T", "-c", "user.email=t@example.org", "commit", "-q", "--allow-empty", "-m", "home")

    def changed(self, name, old, new):
        """The file `name` of the home with `old` made `new`, committed."""
        path = self.home / name
        path.write_text(path.read_text().replace(old, new))
        self.commit()

    def transcript(self, session, read):
        """The transcript of `session` in Claude Code's store, one tool call of it reading `read`; its path."""
        path = self.claude / "projects" / "-tmp-attempt" / (session + ".jsonl")
        path.parent.mkdir(parents=True, exist_ok=True)
        row = {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read",
                                                             "input": {"file_path": str(read)}}]}}
        path.write_text(json.dumps(row) + "\n")
        return path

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
        """Each request of the stand-in that begins with `words`, as {argv, cwd, arm, settings}."""
        held = [json.loads(x) for x in self.calls.read_text().splitlines()] if self.calls.is_file() else []
        return [c for c in held if c["argv"][:len(words)] == list(words)]

    def agents(self):
        """Each start of the agent program, as {argv, cwd, pid, settings}."""
        return [json.loads(x) for x in self.agent_calls.read_text().splitlines()] if self.agent_calls.is_file() else []
