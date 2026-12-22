"""The plumbing of .shop/ that every command shares: the one refusal, frontmatter read with scripts/spec's own reader
(so the two never disagree on a file), the context's path, a file's text, git, a commit of named files only and its
push (U4, backlog r18; to the branch's upstream, r21; refused on a task's branch, r20), bounded in time (r19), and an
append to a log whole or not at all. Standard library and the plumbing's shop_refused, frontmatter, layout and
repo_lock."""
import os
import re
import signal
import subprocess
import sys
from pathlib import Path

# where the context keeps its parts: its index file among them (context_path)
from plumbing import layout, repo_lock

# scripts/spec's own reader (the plumbing's, which model_parse re-exports), not the whole of scripts/spec, which
# imports every check: so the two never disagree on a file, and a command starts without the checks
from plumbing.frontmatter import frontmatter

# the one refusal, re-exported (b145): shop_files.Refused is shop_refused.Refused
from plumbing.shop_refused import Refused

# A task's branch, `batch-<n>-i<j>` (`batch-<n>-b<j>` of an item of the earlier id form, b1097), or in a shop of
# several contexts `<context name>/batch-<n>-i<j>` (batch_branches, b1027), on which no command of .shop/ commits
# (backlog r20, batches r488). Its groups: the batch and the item.
TASK_BRANCH = re.compile(r"(?:[^/\s]+/)?(batch-[1-9]\d*)-([ib][1-9]\d*)")
# Unicode's mandatory line breaks: LF, VT, FF, CR, NEL, LS, PS.
LINE_BREAKS = "\n\x0b\x0c\r\x85  "



def context_path(root):
    """The <owner>/<product>/<context name> of the bounded-context id of the index file, spec/index.md of the spec
    folder the layout of the context folder `root` gives (plumbing/layout)."""
    index = layout.located(root).index
    shown = os.path.relpath(index, root)
    if not index.is_file():
        raise Refused("%s, which names the context, is missing" % shown)
    data, _ = frontmatter(read(index, root))
    ident = data.get("id")
    if not isinstance(ident, str) or "/" not in ident:
        raise Refused("%s gives no bounded-context id (bounded-context/<owner>/<product>/<context>)" % shown)
    return ident.split("/", 1)[1]


def read(path, root):
    """The text of `path`; a file that is not UTF-8 text is refused, naming it."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise Refused("%s is not UTF-8 text" % path.relative_to(root)) from None


def append(log, data):
    """Append `data` to `log` whole or not at all: a write that fails part-way is cut back to the size before it."""
    fd = os.open(log, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        size = os.fstat(fd).st_size
        try:
            written = 0
            while written < len(data):
                written += os.write(fd, data[written:])
        except OSError:
            os.ftruncate(fd, size)
            raise
    finally:
        os.close(fd)


def git(root, *args):
    """Run git in `root`; a git that fails is refused, naming the repository, with git's first line of complaint
    (requests r88-r90)."""
    done = repo_lock.run(root, *args)
    if done.returncode != 0:
        said = (done.stderr.strip() or done.stdout.strip() or "exit %d" % done.returncode).splitlines()[0]
        raise Refused("git %s failed in the repository %s: %s" % (args[0], Path(root).resolve(), said))
    return done.stdout


def committed(root, rels, message, write, empty=False):
    """Make the change `write` makes to the files `rels` (relative to `root`), then commit them, and only them, on the
    current branch; with `empty`, the commit is made though they did not change. A repository git cannot commit in is
    refused before anything is written, and a commit that fails puts the files back as they were. The commit and its
    push hold the repository's shared lock (repo_lock), the writing before them does not: the caller holds its
    context's lock from before the reading the write rests on (shop_writes)."""
    git(root, "rev-parse", "--is-inside-work-tree")
    refuse_task_branch(root)
    refuse_no_identity(root)
    paths = [Path(root) / rel for rel in rels]
    before = [p.read_bytes() if p.exists() else None for p in paths]
    write()
    with repo_lock.shared(root):
        try:
            git(root, "add", "--", *rels)
            git(root, "commit", "-q", *(["--allow-empty"] if empty else []), "-m", message, "--", *rels)
        except Refused:
            for path, data in zip(paths, before):
                path.unlink(missing_ok=True) if data is None else path.write_bytes(data)
            repo_lock.run(root, "reset", "-q", "--", *rels)
            raise
        pushed(root)


def refuse_no_identity(root):
    """Refused, naming the git identity, when git has no author or committer to commit with in `root` (items r117):
    nothing is written, and the person is told how to set one, not git's own complaint."""
    if not all(subprocess.run(["git", "var", var], cwd=root, capture_output=True).returncode == 0
               for var in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT")):
        raise Refused('the git identity is missing: git has no author to commit with; set one with git config '
                      'user.name "..." and git config user.email "..."; nothing written',
                      reason="git identity missing", names=["git identity"])


def remote(root, branch):
    """The remote `branch` pushes to: its upstream's, else `origin` (D11)."""
    done = subprocess.run(["git", "config", "branch.%s.remote" % branch], cwd=root, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 and done.stdout.strip() else "origin"


def _config(root, key):
    done = subprocess.run(["git", "config", key], cwd=root, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 else ""


def refspec(root, remote_name, branch):
    """What `git push` is given after the remote: a branch with an upstream on `remote_name` to that upstream,
    `<branch>:<its merge ref>`, leaving its config alone; a branch with none `-u <branch>`, so it gets one (b57)."""
    merge = _config(root, "branch.%s.merge" % branch)
    if merge and _config(root, "branch.%s.remote" % branch) == remote_name:
        return ["%s:%s" % (branch, merge)]
    return ["-u", branch]


def push_failure(root, remote_name, branch):
    """`branch` pushed to `remote_name` (`refspec`), never asking for credentials nor waiting past the push's timeout
    (backlog r19), under the repository's shared lock (`-u` writes its config): None when it is pushed, else git's
    reason (`rejection`), or that it timed out."""
    seconds = push_timeout()
    with repo_lock.shared(root):
        done = bounded(["git", "push", "-q", remote_name, *refspec(root, remote_name, branch)], root, push_env(root),
                       seconds)
    if done is None:
        return "timed out after %d s" % seconds
    if done.returncode == 0:
        return None
    return rejection(done.stderr.strip() or done.stdout.strip() or "exit %d" % done.returncode)


BEHIND = ("fetch first", "non-fast-forward")
PULL_FIRST = ("pull first: the shared store holds a change this repository does not hold; take it in "
              "(`git pull`), then share again")


def rejection(said):
    """The line of git's answer to a push that says why the shared store took no change (items r120, r121): the
    store's own words (`remote: ...`), else the reason of a refused ref (`rejected (fetch first)`), else git's
    complaint (`fatal: ...`), never `To <url>`, a hint nor `failed to push some refs`; a store that holds a change this
    repository lacks adds `pull first`."""
    lines = [line.strip() for line in said.splitlines() if line.strip()]
    store = [line[len("remote:"):].strip() for line in lines if line.startswith("remote:")]
    refs = [re.search(r"\(([^)]*)\)\s*$", line) for line in lines if line.startswith("! [")]
    reasons = [found.group(1) for found in refs if found]
    complaint = [line for line in lines if line.startswith(("fatal:", "error:"))
                 and "failed to push some refs" not in line]
    words = next((s for s in store if s), None) or (reasons and "rejected (%s)" % reasons[0]) or \
        (complaint and complaint[0]) or (lines[0] if lines else said)
    return words + ("; " + PULL_FIRST if any(r in BEHIND for r in reasons) else "")


def push_env(root=None):
    """The environment of a push: no prompt for credentials, and ssh in batch mode (no passphrase nor host key asked),
    the option added to the command git would use: `$GIT_SSH_COMMAND`, else `core.sshCommand` of `root` (else of the
    current directory); a `$GIT_SSH` with neither left alone; else `ssh`."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    ssh = os.environ.get("GIT_SSH_COMMAND", "").strip()
    if not ssh:
        done = subprocess.run(["git", "config", "core.sshCommand"], cwd=root, capture_output=True, text=True)
        ssh = done.stdout.strip() if done.returncode == 0 else ""
    if not ssh and os.environ.get("GIT_SSH", "").strip():
        return env
    env["GIT_SSH_COMMAND"] = (ssh or "ssh") + " -o BatchMode=yes"
    return env


def push_timeout():
    """The seconds a push may take: `$SHOPSYSTEM_PUSH_TIMEOUT`, a positive whole number, else 60."""
    value = os.environ.get("SHOPSYSTEM_PUSH_TIMEOUT", "").strip()
    return int(value) if value.isdigit() and int(value) > 0 else 60


def bounded(argv, root, env, seconds):
    """`argv` run in `root` in its own process group, its output captured: the completed process, or None when it ran
    past `seconds`, the whole group killed (git's children, a remote's hook, hold the pipes open past git itself); a
    process outside the group that still holds the pipes (an ssh ControlPersist master in a session of its own) waited
    for a few seconds at most, then the pipes closed (b59)."""
    proc = subprocess.Popen(argv, cwd=root, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        out, err = proc.communicate(timeout=seconds)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        try:
            proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            proc.stdout.close()
            proc.stderr.close()
            proc.wait()
        return None
    return subprocess.CompletedProcess(argv, proc.returncode, out, err)


def pushed(root):
    """The branch checked out in `root` pushed to its remote (U4); nothing on a detached HEAD or when the repository has
    no such remote. A push git refuses keeps the commit: it is printed on stderr as `not pushed: <remote>: <git's
    reason>` (`timed out after <n> s` for a remote that does not answer) and the command goes on to succeed (backlog
    r18, r19)."""
    found = subprocess.run(["git", "symbolic-ref", "-q", "--short", "HEAD"], cwd=root, capture_output=True, text=True)
    branch = found.stdout.strip()
    if found.returncode != 0 or not branch:
        return
    name = remote(root, branch)
    if name not in git(root, "remote").split():
        return
    said = push_failure(root, name, branch)
    if said is not None:
        print("not pushed: %s: %s" % (name, said), file=sys.stderr)


def branch_of(root):
    """The branch checked out in `root`, or None on a detached HEAD."""
    found = subprocess.run(["git", "symbolic-ref", "-q", "--short", "HEAD"], cwd=root, capture_output=True, text=True)
    return found.stdout.strip() if found.returncode == 0 and found.stdout.strip() else None


def task_of(root, branch):
    """`task t<k> of batch-<n>` when `branch` is a task's branch, named by its context or not, its `t<k>` read from the
    batch's plan in the main worktree, where the batch commands keep it (`a task of batch-<n>` when the plan does not
    say); else None."""
    match = TASK_BRANCH.fullmatch(branch or "")
    if match is None:
        return None
    listed = subprocess.run(["git", "worktree", "list", "--porcelain"], cwd=root, capture_output=True, text=True)
    main = listed.stdout.split("\n", 1)[0].removeprefix("worktree ") if listed.returncode == 0 else ""
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], cwd=root, capture_output=True, text=True)
    here = Path(main) / prefix.stdout.strip() if main and prefix.returncode == 0 else Path(root)     # b1063
    plan = layout.located(here).batches / match.group(1).split("-")[1] / "plan.md"
    text = plan.read_text(encoding="utf-8", errors="replace") if plan.is_file() else ""
    row = re.search(r"^\| (t[1-9]\d*) \| %s \| \S+ \| %s \|$" % (match.group(2), re.escape(branch)), text, re.MULTILINE)
    return ("task %s of %s" % (row.group(1), match.group(1))) if row else "a task of %s" % match.group(1)


def refuse_task_branch(root):
    """Refused when the branch checked out in `root` is a task's: a task's commits are its item's work, and what work
    commits under .shop/ belongs on the base branch, so nothing is written there and the task branch is never pushed
    (backlog r20; every command that keeps a change, U20)."""
    branch = branch_of(root)
    task = task_of(root, branch)
    if task is not None:
        raise Refused("%s is the branch of %s; work commits nothing on a task's branch: run it in the base "
                      "branch's checkout" % (branch, task))
