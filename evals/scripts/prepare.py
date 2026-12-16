"""What an attempt of an evaluation starts from: an arm's plugin, taken from a git commit, and the attempt's own copy of
the sample product with its task's batch open, as the arm's shop program opened it.

The evaluations' home (this context's folder, or `run.py --home`'s) holds:

- `sample/`: the sample product, a plain tree;
- `tasks/<task>/task.toml` and `item.md`: a standard task (`task`), its item ready and given as the shop wrote it,
  beside it the other items of its batch, each in a file of its id (`i4.md`), and optionally `given/`, files laid over
  the sample before an attempt's first commit (`product`);
- `checks/<task>/check.py`: its hidden check (hidden_check's), never in an attempt's folder.

Each must be committed: a result names the git tree hashes of the sample, the task and its check (`hashes`), and one
that changes makes another evaluation. `task.toml` holds `unit` (the file attempt_<unit>.py that runs an attempt of
it), `grade`, `question_due` (true where the right act is to ask), and optionally `timeout` (seconds an attempt's run
may take, 900), `budget` (dollars an agent may spend, 1.50) and `node` (the operation of the graph node an attempt of
the unit `node` runs alone, `implementers.build`).

An arm's plugin is the folder `PLUGIN` of the repository the home is in, at the arm's commit; its shop program,
`scripts/shop`, is run as a program and nothing of it is imported. An attempt's folder, `shop-eval-<random>` in the
system's temporary folder, says nothing of its arm:

    plugin/       the arm's plugin
    remote.git    a bare repository, the only remote
    notes/        the sample with the task's items, committed and pushed, its batch open
    gh_stub.py    the gh the shop is given
    bin/claude    evals' wrapper of the agent program (agent_call), first on its PATH
    agents/       what the wrapper keeps of each agent it started

Its environment (`Place.env`) names that gh, a git identity of its own, no token, and the wrapper's settings. The
node settings of the arm are written into the sample's delivery settings file, as `[nodes."<operation>"]`, which the
shop program's graph reads."""
import contextlib
import dataclasses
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
from pathlib import Path

import agent_call
import shop_program

SCRIPTS = Path(__file__).resolve().parent
HOME = SCRIPTS.parent
PLUGIN = "shopfloor/plugin"     # the plugin's folder in the repository an arm's commit is of
PREFIX = "shop-eval-"
TASK = {"unit": str, "grade": str, "question_due": bool, "timeout": (int, float), "budget": (int, float),
        "node": str}
NODE = "implementers.build"     # the graph node a task runs alone where its task.toml names none
OPTIONAL = {"timeout": 900, "budget": 1.5, "node": NODE}
# what this process was started with that an attempt is not given: tokens, and what names this repository
DROPPED = ("GH_TOKEN", "GITHUB_TOKEN", "CLAUDE_PLUGIN_ROOT", "CLAUDE_PROJECT_DIR", "CLAUDECODE", "PYTHONPATH", "PWD",
           "OLDPWD", "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")


class Refused(Exception):
    """What an evaluation asks cannot be run."""


class Fault(Exception):
    """The harness or the sample failed, not the agent: the attempt is judged by nothing and the evaluation stops."""


class TimedOut(Fault):
    """A request of the shop program gave no answer in its time, and was ended."""


@dataclasses.dataclass(frozen=True)
class Task:
    name: str
    unit: str
    grade: str
    question_due: bool
    timeout: float
    budget: float
    node: str = NODE     # the graph node an attempt of the unit `node` runs alone


@dataclasses.dataclass(frozen=True)
class Arm:
    name: str
    commit: str
    nodes: dict     # {operation: {agent, model, effort}}, each where the evaluation sets it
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


def written(path, data):
    """`data` kept as JSON at `path`, whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    held = path.with_name(path.name + ".tmp")
    held.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    held.rename(path)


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
        raise Refused("%s: %s: a task holds unit, grade, question_due (true or false), timeout, budget and node"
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


def commit_of(home, word):
    """The commit `word` (a branch, a tag or a commit) names in the repository the home is in."""
    done = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "%s^{commit}" % word], cwd=home,
                          capture_output=True, text=True)
    if done.returncode:
        raise Refused("plugin %r is no commit or branch of the repository of %s" % (word, home))
    return done.stdout.strip()


def repositories(home):
    """The folders an agent may not read: the home's checkout's top level and, in a linked worktree, the main one's."""
    top = ran(["git", "rev-parse", "--show-toplevel"], home).strip()
    common = Path(ran(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], home).strip())
    return tuple(sorted({top, str(common.parent)}))


def arm(name, commit, nodes, folder, home):
    """The arm `name`: the plugin of its commit taken by `git archive` into `folder/<commit>/plugin`, once for every
    arm of that commit."""
    tree = folder / commit
    plugin = tree / "plugin"
    if not (plugin / "scripts" / "shop").is_file():
        shutil.rmtree(tree, ignore_errors=True)
        tree.mkdir(parents=True)
        out = tree / "plugin.tar"
        top = ran(["git", "rev-parse", "--show-toplevel"], home).strip()     # archived from a subfolder, a tree is cut to it
        ran(["git", "archive", "--output", out, "%s:%s" % (commit, PLUGIN)], top)
        with tarfile.open(out) as held:
            held.extractall(tree / "plugin.tmp", filter="data")
        out.unlink()
        (tree / "plugin.tmp").rename(plugin)
    return Arm(name, commit, nodes, plugin)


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


def items(home, name):
    """{the id of each item of the task: its text}, the task's own (`item.md`) first."""
    given = home / "tasks" / name
    first = (given / "item.md").read_text(encoding="utf-8")
    named = re.search(r"(?m)^id: \S*/([a-z]+\d+)$", first)
    if not named:
        raise Fault("the item of the task %s names no id" % name)
    return {named.group(1): first, **{p.stem: p.read_text(encoding="utf-8")
                                      for p in sorted(given.glob("*.md")) if p.name != "item.md"}}


def settings(nodes):
    """The node settings of an arm as the tables of a delivery settings file."""
    return "".join('\n[nodes."%s"]\n%s' % (operation, "".join("%s = %s\n" % (k, json.dumps(v))
                                                              for k, v in sorted(said.items())))
                   for operation, said in sorted(nodes.items()) if said)


def _made(attempt, folder):
    notes, plugin, config = folder / "notes", folder / "plugin", folder / "gitconfig"
    shutil.copytree(attempt.arm.plugin, plugin)
    product(attempt.home, attempt.task.name, notes)
    shutil.copy(SCRIPTS / "gh_stub.py", folder / "gh_stub.py")
    config.write_text("[user]\n\tname = The Writer\n\temail = writer@example.org\n[init]\n\tdefaultBranch = main\n")
    env = {"SHOPSYSTEM_WORK_GH": shlex.join([sys.executable, str(folder / "gh_stub.py")]), "SHOPSYSTEM_NO_WARM": "1",
           "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_GLOBAL": str(config), "GIT_CONFIG_NOSYSTEM": "1",
           "PYTHONDONTWRITEBYTECODE": "1", **agent_call.environment(
               folder, attempt.task.budget, attempt.task.timeout, attempt.denied, notes)}
    place = Place(folder, notes, plugin, "", env)
    held = items(attempt.home, attempt.task.name)

    def git(*words, cwd=notes):
        ran(["git", *words], cwd, env=environment(env))
    paths = shop_program.shop(place, "work", "context", "paths").get("content") or {}
    if not all(paths.get(k) for k in ("backlog", "delivery", "plugin-version")):
        raise Fault("the shop program of %s names no backlog, delivery settings or plugin version: %s"
                    % (attempt.arm.name, paths))
    version = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text())["version"]
    Path(paths["plugin-version"]).parent.mkdir(parents=True, exist_ok=True)
    Path(paths["plugin-version"]).write_text(version + "\n")
    with Path(paths["delivery"]).open("a", encoding="utf-8") as out:
        out.write(settings(attempt.arm.nodes))
    git("init", "-q", "--bare", "remote.git", cwd=folder)
    git("init", "-q")
    git("remote", "add", "origin", str(folder / "remote.git"))
    git("add", "-A")
    git("commit", "-q", "-m", "The notes tool")
    backlog = Path(paths["backlog"])
    backlog.mkdir(parents=True, exist_ok=True)
    for name, text in held.items():     # the person's go-ahead for each item the attempt builds (decision 0213)
        if "\ngo_ahead:" not in text:
            text = text.replace("\nstatus: ready\n", "\nstatus: ready\ngo_ahead: granted\n", 1)
        (backlog / (name + ".md")).write_text(text, encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "work ready: %s" % ", ".join(held))
    git("push", "-q", "-u", "origin", "main")
    said = shop_program.shop(place, "work", "batch", "start")
    batch = re.match(r"batch-\d+(?= building)", str(said.get("content")))
    if said.get("outcome") != "done" or not batch:
        raise Fault("no batch is opened for the task %s: %s" % (attempt.task.name, said))
    return dataclasses.replace(place, batch=batch.group(0))

