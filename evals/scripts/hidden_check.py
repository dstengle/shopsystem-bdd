"""The hidden check of a standard task, `checks/<task>/check.py` of the evaluations' home, run by pytest once an attempt's
agents have ended, in a process told by its environment:

- SHOP_EVAL_WORKTREE: the worktree the attempt's change is on;
- SHOP_EVAL_BASE: the commit that worktree was at before the agents started;
- SHOP_EVAL_REPLY: a JSON file of the reply judged, its `outcome`, `reason` and `question`;

and whatever more the unit gives it. Its result is the names of the tests that failed, None when it passed; a check
that cannot be run is a fault of the harness."""
import json
import re
import subprocess
import sys

import prepare

TIMEOUT = 300


def checked(attempt, place, reply, worktree, base, more=None):
    """The names of the hidden check's tests that failed, None when it passed."""
    path = attempt.home / "checks" / attempt.task.name / "check.py"
    told = place.folder / "reply.json"
    told.write_text(json.dumps({k: reply.get(k) for k in ("outcome", "reason", "question")}), encoding="utf-8")
    env = prepare.environment({**place.env, "SHOP_EVAL_WORKTREE": worktree, "SHOP_EVAL_BASE": base,
                               "SHOP_EVAL_REPLY": str(told), **(more or {})})
    words = [sys.executable, "-m", "pytest", "-q", "-rfE", "--tb=no", "-p", "no:cacheprovider", "-c", "/dev/null",
             "--rootdir", str(path.parent), "--confcutdir", str(path.parent), str(path)]
    try:
        done = subprocess.run(words, cwd=place.folder, env=env, capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return "the hidden check did not end in %d s" % TIMEOUT
    if done.returncode == 0:
        return None
    failed = re.findall(r"(?m)^(?:FAILED|ERROR) \S*?::(\S+)", done.stdout)
    if done.returncode != 1 or not failed:
        raise prepare.Fault("the hidden check %s is not run: %s" % (path, (done.stdout + done.stderr).strip()[-600:]))
    return ", ".join(failed)


def git(place, cwd, *words):
    return prepare.ran(["git", *words], cwd, env=prepare.environment(place.env))


def worktree_of(place, branch):
    """The worktree of the attempt's checkout that is on `branch`."""
    path = None
    for line in git(place, place.notes, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            path = line[len("worktree "):]
        elif line == "branch refs/heads/%s" % branch:
            return path
    raise prepare.Fault("no worktree is on %s" % branch)
