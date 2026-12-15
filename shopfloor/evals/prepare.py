"""What an attempt of an evaluation starts from: an arm's plugin and its compiled graph, taken from a git commit, and
the attempt's own copy of the sample product with its task's batch open.

The evaluations' home (this folder, or `run.py --home`'s) holds:

- `sample/`: the sample product, a plain tree;
- `tasks/<task>/task.toml` and `item.md`: a standard task (`task`), its item ready and given as the shop wrote it, and
  optionally `given/`, files laid over the sample before an attempt's first commit (`product`);
- `checks/<task>/check.py`: its hidden check (attempt_node's), never in an attempt's folder.

Each must be committed: a result names the git tree hashes of the sample, the task and its check (`hashes`), and one
that changes makes another evaluation. `task.toml` holds `unit` (the file attempt_<unit>.py that runs an attempt of
it), `grade`, `question_due` (true where the right act is to ask), and optionally `timeout` (seconds an agent may
take, 900) and `budget` (dollars an agent may spend, 1.50).

An attempt's folder, `shop-eval-<random>` in the system's temporary folder, says nothing of its arm:

    plugin/       the arm's plugin
    remote.git    a bare repository, the only remote
    notes/        the sample with the task's item, committed and pushed, its batch open
    gh_stub.py    the gh the shop is given

Its environment (`Place.env`) names that gh, a git identity of its own and no token."""
import contextlib
import dataclasses
import importlib.util
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import uuid
from pathlib import Path

EVALS = Path(__file__).resolve().parent
CONTEXT = EVALS.parent
PLUGIN = CONTEXT / "plugin"
if str(PLUGIN / "scripts") not in sys.path:
    sys.path.insert(0, str(PLUGIN / "scripts"))

from plumbing import layout  # the plugin's, whose scripts are put on the path above

OPERATION = "batches.run"
PREFIX = "shop-eval-"
TASK = {"unit": str, "grade": str, "question_due": bool, "timeout": (int, float), "budget": (int, float)}
OPTIONAL = {"timeout": 900, "budget": 1.5}
# what this process was started with that an attempt is not given: tokens, and what names this repository
DROPPED = ("GH_TOKEN", "GITHUB_TOKEN", "CLAUDE_PLUGIN_ROOT", "CLAUDE_PROJECT_DIR", "CLAUDECODE", "PYTHONPATH", "PWD", "OLDPWD",
           "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
UNREAD = ("records", "backlog", "batches", "quotes")     # folders of the shop no graph is compiled from


class Refused(Exception):
    """What an evaluation asks cannot be run; nothing was started."""


class Fault(Exception):
    """The harness or the sample failed, not the agent: the attempt is judged by nothing and the evaluation stops."""


@dataclasses.dataclass(frozen=True)
class Task:
    name: str
    unit: str
    grade: str
    question_due: bool
    timeout: float
    budget: float


@dataclasses.dataclass(frozen=True)
class Arm:
    name: str
    commit: str
    nodes: dict     # {operation: {agent, model, effort}}, each where the evaluation sets it
    graph: Path   # the compiled graph's file
    plugin: Path    # its plugin's folder


@dataclasses.dataclass(frozen=True)
class Attempt:
    """One attempt to run: its task, arm and number, the evaluations' home, the folders its agent may not read and
    whether its folder is kept."""
    task: Task
    arm: Arm
    number: int
    home: Path
    denied: tuple
    keep: bool = False

    @property
    def ident(self):
        return "%s.%s.%d" % (self.task.name, self.arm.name, self.number)


@dataclasses.dataclass(frozen=True)
class Place:
    """An attempt's folder, opened: its sample's checkout, its plugin, its batch and its environment."""
    folder: Path
    notes: Path
    plugin: Path
    batch: str
    env: dict


def ran(words, cwd, env=None, timeout=900):
    """What a command printed; one that fails is a fault of the harness, naming the command and its last line."""
    try:
        done = subprocess.run([str(w) for w in words], cwd=cwd, env=env, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        raise Fault("%s: no answer in %d s" % (shlex.join(str(w) for w in words), timeout)) from None
    if done.returncode:
        said = (done.stderr.strip() or done.stdout.strip() or "exit %d" % done.returncode).splitlines()[-1]
        raise Fault("%s: %s" % (shlex.join(str(w) for w in words), said))
    return done.stdout


def task(home, name):
    """The standard task `name` of the home; refused, naming the file, when it is out of its form."""
    path = home / "tasks" / name / "task.toml"
    if not path.is_file() or not path.with_name("item.md").is_file():
        raise Refused("%s: no task.toml and item.md there" % path.parent)
    try:
        held = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        raise Refused("%s: %s" % (path, e)) from None
    said = {**OPTIONAL, **held}
    wrong = sorted(set(said) ^ set(TASK)) or [k for k, kind in TASK.items() if not isinstance(said[k], kind)
                                              or (isinstance(said[k], bool) and kind is not bool)]
    if wrong:
        raise Refused("%s: %s: a task holds unit, grade, question_due (true or false), timeout and budget"
                      % (path, ", ".join(wrong)))
    return Task(name=name, **said)


def hashes(home, names):
    """{"sample", "tasks": {name: {"task", "check"}}}: the git tree hash of the sample and of each task and its check as
    committed; refused when one is not committed, or has changed since."""
    def tree(path):
        done = subprocess.run(["git", "rev-parse", "HEAD:./%s" % path], cwd=home, capture_output=True, text=True)
        changed = subprocess.run(["git", "status", "--porcelain", "--", path], cwd=home, capture_output=True, text=True)
        if done.returncode or changed.returncode or changed.stdout.strip():
            raise Refused("%s is not committed as it is: a result names the git tree it was run on" % (home / path))
        return done.stdout.strip()
    return {"sample": tree("sample"),
            "tasks": {n: {"task": tree("tasks/%s" % n), "check": tree("checks/%s" % n)} for n in names}}


def commit_of(word):
    """The commit of this repository `word` (a branch, a tag or a commit) names."""
    done = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "%s^{commit}" % word], cwd=CONTEXT,
                          capture_output=True, text=True)
    if done.returncode:
        raise Refused("plugin %r is no commit or branch of this repository" % word)
    return done.stdout.strip()


def repositories():
    """The folders an agent may not read: this checkout's top level and, in a linked worktree, the main checkout's."""
    top = ran(["git", "rev-parse", "--show-toplevel"], CONTEXT).strip()
    common = Path(ran(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], CONTEXT).strip())
    return tuple(sorted({top, str(common.parent)}))


def arm(name, commit, nodes, folder):
    """The arm `name`: its commit's shop taken by `git archive` into `folder/<commit>/` and its graph compiled there,
    once for every arm of that commit; a node the evaluation sets that the graph does not run is refused."""
    tree = folder / commit
    graph = tree / "graph.py"
    if not graph.is_file():
        shutil.rmtree(tree, ignore_errors=True)
        tree.mkdir(parents=True)
        out = tree / "shop.tar"
        left = layout.default()
        ran(["git", "archive", "--output", out, commit, "--", ".",
             *(":(exclude)%s/%s" % (left.shop.as_posix(), x) for x in UNREAD)], CONTEXT)
        with tarfile.open(out) as held:
            held.extractall(tree / "shop", filter="data")
        out.unlink()
        said = json.loads(ran([sys.executable, tree / "shop" / "plugin" / "scripts" / "shop", "spec", "compile",
                               "--target", "langgraph", "--operation", OPERATION, "--json"], tree / "shop",
                              env=environment({})))
        if not isinstance(said.get("content"), dict) or not said["content"].get("source"):
            raise Fault("the graph of %s at %s is not compiled: %s" % (OPERATION, commit, said.get("errors")))
        (tree / "graph.tmp").write_text(said["content"]["source"], encoding="utf-8")
        (tree / "graph.tmp").rename(graph)
    agents = {n["operation"] for n in module(graph).GRAPH["nodes"] if "plugin agent" in (n.get("invokes") or {})}
    unknown = sorted(set(nodes) - agents)
    if unknown:
        raise Refused("%s.nodes: %s is no agent's node of %s" % (name, ", ".join(unknown), OPERATION))
    return Arm(name, commit, nodes, graph, tree / "shop" / "plugin")


def module(path):
    """A fresh module of the graph at `path`, its own constants set for one attempt alone."""
    spec = importlib.util.spec_from_file_location("evaluated_%s" % uuid.uuid4().hex, path)
    made = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(made)
    if not hasattr(made, "GRAPH"):     # a version before i1492 names it PROGRAM, and its own functions read that
        made.GRAPH = made.PROGRAM
    return made


def graph(attempt, place):
    """The arm's graph pointed at the attempt: its context the sample's checkout, its plugin and scripts the
    attempt's copies, its settings file the sample's, its run folder in the attempt's."""
    made = module(attempt.arm.graph)
    made.CONTEXT, made.PLUGIN = str(place.notes), str(place.plugin)
    made.PROGRAMS = {k: str(place.plugin / Path(v).relative_to(attempt.arm.plugin)) for k, v in made.PROGRAMS.items()}
    if hasattr(made, "SETTINGS"):     # a version whose node runs read their settings (decision 0200)
        made.SETTINGS = str(layout.located(place.notes).delivery)
    made.FOLDER["run"] = str(place.folder / "run")
    (place.folder / "run").mkdir(exist_ok=True)
    return made


def environment(more, given=None):
    """The environment `given` (this process's by default) without what an attempt is not given, and with `more`."""
    return {**{k: v for k, v in (os.environ if given is None else given).items() if k not in DROPPED}, **more}


@contextlib.contextmanager
def opened(attempt):
    """The attempt's Place, made from nothing and deleted at the end unless the attempt keeps it."""
    folder = Path(tempfile.mkdtemp(prefix=PREFIX)).resolve()
    try:
        yield _made(attempt, folder)
    finally:
        if not attempt.keep:
            shutil.rmtree(folder, ignore_errors=True)


def product(home, name, folder):
    """What an attempt of the task `name` starts from, at `folder`: the sample, the task's given/ laid over it."""
    shutil.copytree(home / "sample", folder)
    if (home / "tasks" / name / "given").is_dir():
        shutil.copytree(home / "tasks" / name / "given", folder, dirs_exist_ok=True)


def _made(attempt, folder):
    notes, plugin, config = folder / "notes", folder / "plugin", folder / "gitconfig"
    shutil.copytree(attempt.arm.plugin, plugin)
    product(attempt.home, attempt.task.name, notes)
    shutil.copy(EVALS / "gh_stub.py", folder / "gh_stub.py")
    config.write_text("[user]\n\tname = The Writer\n\temail = writer@example.org\n[init]\n\tdefaultBranch = main\n")
    env = {"SHOPSYSTEM_WORK_GH": shlex.join([sys.executable, str(folder / "gh_stub.py")]), "SHOPSYSTEM_NO_WARM": "1",
           "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_GLOBAL": str(config), "GIT_CONFIG_NOSYSTEM": "1",
           "PYTHONDONTWRITEBYTECODE": "1"}
    place = Place(folder, notes, plugin, "", env)
    item = (attempt.home / "tasks" / attempt.task.name / "item.md").read_text(encoding="utf-8")
    named = re.search(r"(?m)^id: \S*/([a-z]+\d+)$", item)
    if not named:
        raise Fault("the item of the task %s names no id" % attempt.task.name)

    def git(*words, cwd=notes):
        ran(["git", *words], cwd, env=environment(env))
    lay = layout.located(notes)
    version = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text())["version"]
    lay.plugin_version.write_text(version + "\n")
    git("init", "-q", "--bare", "remote.git", cwd=folder)
    git("init", "-q")
    git("remote", "add", "origin", str(folder / "remote.git"))
    git("add", "-A")
    git("commit", "-q", "-m", "The notes tool")
    lay.backlog.mkdir(parents=True, exist_ok=True)
    (lay.backlog / (named.group(1) + ".md")).write_text(item, encoding="utf-8")
    for path in lay.backlog.glob("*.md"):   # the person's go-ahead for each item the attempt builds (decision 0213)
        text = path.read_text(encoding="utf-8")
        if "\ngo_ahead:" not in text:
            path.write_text(text.replace("\nstatus: ready\n", "\nstatus: ready\ngo_ahead: granted\n", 1), encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "work ready: %s" % named.group(1))
    git("push", "-q", "-u", "origin", "main")
    said = shop(place, "work", "batch", "start")
    batch = re.match(r"batch-\d+(?= building)", str(said.get("content")))
    if said.get("outcome") != "done" or not batch:
        raise Fault("no batch is opened for the task %s: %s" % (attempt.task.name, said))
    return dataclasses.replace(place, batch=batch.group(0))


def shop(place, *words):
    """The envelope a command of the attempt's shop answers; one that answers none is a fault."""
    said = ""
    try:
        done = subprocess.run([sys.executable, str(place.plugin / "scripts" / "shop"), *words, "--json"],
                              cwd=place.notes, env=environment(place.env), capture_output=True, text=True, timeout=900)
        said = (done.stderr or done.stdout).strip()[-400:]
        return json.loads(done.stdout)
    except (ValueError, subprocess.TimeoutExpired):
        raise Fault("shop %s: %s" % (" ".join(words), said or "no answer")) from None
