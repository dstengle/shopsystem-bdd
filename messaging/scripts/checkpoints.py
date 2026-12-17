"""checkpoints: where a run stands on the branch of its conversation, marked without a commit. A checkpoint is a hidden
git ref, `refs/checkpoints/<branch>/<run>/<n>`, of the git repository the run runs in, made a git repository when it is
none: the ref names a blob, never a commit, so the branch's commits and their trees never hold it and no branch moves.
The blob is a JSON object: the branch, the run's folder, the number of the message the run's turn answers, the
commit the branch stood at (or None), the partial work done so far (or None) and when it was kept."""
import json
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

PREFIX = "refs/checkpoints/"


@dataclass(frozen=True)
class Checkpoint:
    """A checkpoint kept: its ref and what its blob holds."""
    ref: str
    branch: str
    run: str
    message: int
    head: str = None
    work: str = None
    at: float = 0.0


def _git(repository, *args, given=None):
    done = subprocess.run(["git", "-C", str(repository), *args], input=given, capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError("git %s: %s" % (" ".join(args), done.stderr.strip()))
    return done.stdout.strip()


def _repository(repository):
    """The git repository at or above `repository`, made one when there is none."""
    probe = subprocess.run(["git", "-C", str(repository), "rev-parse", "--git-dir"], capture_output=True, text=True)
    if probe.returncode:
        _git(repository, "init", "-q")
    return Path(repository)


def _head(repository, branch):
    probe = subprocess.run(["git", "-C", str(repository), "rev-parse", "-q", "--verify",
                            "refs/heads/%s^{commit}" % branch], capture_output=True, text=True)
    return probe.stdout.strip() or None


def keep(repository, branch, run, message, work=None):
    """Keep a checkpoint of the run on `branch`, at the turn answering the message numbered `message`, with the partial
    work `work` done so far; the checkpoint."""
    repository = _repository(repository)
    _git(repository, "check-ref-format", "--branch", branch)
    head = _head(repository, branch)
    held = {"branch": branch, "run": str(run), "message": int(message), "head": head, "work": work, "at": time.time()}
    blob = _git(repository, "hash-object", "-w", "--stdin", given=json.dumps(held, sort_keys=True))
    home = "%s%s/%s/" % (PREFIX, branch, Path(run).name)
    taken = [int(ref.rsplit("/", 1)[1]) for ref in _refs(repository, home) if ref.rsplit("/", 1)[1].isdigit()]
    ref = home + str(max(taken, default=0) + 1)
    _git(repository, "update-ref", ref, blob)
    return Checkpoint(ref=ref, **held)


def _refs(repository, prefix):
    listed = _git(repository, "for-each-ref", "--format=%(refname)", prefix)
    return [line for line in listed.splitlines() if line]


def on(repository, branch):
    """Every checkpoint on `branch`, in the order kept."""
    probe = subprocess.run(["git", "-C", str(repository), "rev-parse", "--git-dir"], capture_output=True, text=True)
    if probe.returncode or not branch:
        return []
    found = []
    for ref in _refs(repository, PREFIX + branch + "/"):
        held = json.loads(_git(repository, "cat-file", "blob", ref))
        if held.get("branch") == branch:
            found.append(Checkpoint(ref=ref, **held))
    return sorted(found, key=lambda checkpoint: (checkpoint.at, checkpoint.ref))


def of_run(repository, branch, run):
    """Every checkpoint the run kept on `branch`, in the order kept."""
    return [checkpoint for checkpoint in on(repository, branch) if checkpoint.run == str(run)]
