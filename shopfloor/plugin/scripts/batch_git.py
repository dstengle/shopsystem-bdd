"""The git plumbing of a batch (capability batches; workflow simplification plan 4, D11, D17, D19): git run in a
repository, `.shop/delivery.toml`, the lock every committing batch command of a context holds, the worktrees a
batch's tasks are built in, and the push of a batch's branch. `git` and `GitFailed` were `work run`'s, moved here.
Standard library only."""
import contextlib
import os
import subprocess
import tomllib
from pathlib import Path

from plumbing import layout, plugin_home, repo_lock
from plumbing.shop_files import Refused, push_failure, remote  # noqa: F401 -- `remote` is batch_git's to its importers

SCRIPTS = plugin_home.SCRIPTS


class GitFailed(Refused):
    """A git command that failed, refused with git's first line of complaint."""


def _shares(args):
    """Whether a git command writes what the contexts of a repository share: a worktree or a branch made, moved or
    removed (its record, its ref and its config)."""
    return args[0] == "update-ref" or args[0] in ("worktree", "branch") and args[1] not in ("list", "--list")


def git(root, *args):
    """Run git in `root`, under the repository's shared lock when it writes what the contexts share (i1822); a git
    that fails raises GitFailed, with git's first line of complaint."""
    with repo_lock.shared(root) if _shares(args) else contextlib.nullcontext():
        done = repo_lock.run(root, *args)
    if done.returncode != 0:
        said = (done.stderr.strip() or done.stdout.strip() or "exit %d" % done.returncode).splitlines()[0]
        raise GitFailed("git %s failed: %s" % (" ".join(args), said))
    return done


def delivery(root):
    """`.shop/delivery.toml` of `root`, read; {} when there is none."""
    path = layout.located(root).delivery
    if not path.is_file():
        return {}
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as err:
        raise Refused(".shop/delivery.toml: %s" % err) from None


def scripts_env():
    """The environment with the plugin's scripts directory last on PYTHONPATH, so `-p work_items` and the scripts'
    modules are found in a worktree."""
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([p for p in env.get("PYTHONPATH", "").split(os.pathsep) if p] + [str(SCRIPTS)])
    return env


def common_dir(root):
    found = Path(git(root, "rev-parse", "--git-common-dir").stdout.strip())
    return found if found.is_absolute() else Path(root) / found


@contextlib.contextmanager
def locked(root, writes=True):
    """The exclusive lock of the bounded context `root`, held from a batch command's first read to its commit (D17),
    so one context's commands run at once (several subagents' `done`) land one after another, and another context's
    never wait for them (i1822); what the contexts share is written under `repo_lock.shared`, taken after it. With it
    the context's lock of writes (`writing`), so no item it read changes before it is written (i1893), but with no
    `writes`: a command that runs for long and writes no file but its batch's own."""
    with repo_lock.context(common_dir(root), offset(root).as_posix()), \
            writing(root) if writes else contextlib.nullcontext():
        yield


def writing(root):
    """The lock every command that writes the shop of the bounded context `root` holds from the reading its write rests
    on to its commit (shop_writes, i1893), a batch command's `locked` with it."""
    return repo_lock.context(common_dir(root), offset(root).as_posix(), repo_lock.WRITES)


def current_branch(root):
    """The branch checked out in `root`, or None on a detached HEAD."""
    done = subprocess.run(["git", "symbolic-ref", "-q", "--short", "HEAD"], cwd=root, capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 and done.stdout.strip() else None


def has_branch(root, branch):
    return subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/%s" % branch], cwd=root,
                          capture_output=True).returncode == 0


def trees_path(root):
    """Where a batch's worktrees go: `[batch] worktrees` of `.shop/delivery.toml` (relative to the root, or
    absolute), else `.shop/worktrees/` (D19)."""
    given = delivery(root).get("batch", {}).get("worktrees")
    return Path(root) / given if given else layout.located(root).worktrees


def trees_dir(root):
    """`trees_path`, made with a `.gitignore` of `*`, so the base checkout stays clean (D19)."""
    path = trees_path(root)
    path.mkdir(parents=True, exist_ok=True)
    ignore = path / ".gitignore"
    if not ignore.is_file():
        ignore.write_text("*\n")
    return path


def offset(root):
    """The context folder `root` relative to the top level of its git repository (plumbing/layout's `top_level`):
    `.` when it is the top level, `p1` when it is the project folder `p1` below it (b1063)."""
    top = layout.top_level(root)
    here = Path(root).resolve()
    return here.relative_to(top.resolve()) if top is not None else Path(".")


def place(root):
    """The name of the folder in the git dir, which the contexts share, that holds what is kept of the bounded context
    `root` alone (i1870): its `offset` in one path segment, ended by a `%` no batch's or commit's name has."""
    return offset(root).as_posix().replace("/", "%") + "%"


def tree_path(root, name):
    """The workspace of the worktree `name` (`batch-<n>-t<k>`, `batch-<n>`): the context folder in it, the worktree's
    top level `trees_dir(root)/name` and the context at the same place below it as `root` below its own (b1063)."""
    return trees_dir(root) / name / offset(root)


def top_of(root, path):
    """The top level of the worktree whose workspace is `path`: `path` with the context's offset taken off."""
    path = Path(path)
    for _ in offset(root).parts:
        path = path.parent
    return path


def add_tree(root, path, branch, start=None):
    """A worktree whose workspace is `path` on `branch`: an existing branch is checked out there, else the branch is
    made at `start`. The path."""
    git(root, "worktree", "prune")
    top = top_of(root, path)
    if has_branch(root, branch):
        git(root, "worktree", "add", "-q", str(top), branch)
    else:
        git(root, "worktree", "add", "-q", "-b", branch, str(top), start or "HEAD")
    return Path(path)


def _in_linked(path):
    """Whether `path` is in a linked worktree of its repository (not the main checkout, not outside git)."""
    done = subprocess.run(["git", "-C", str(path), "rev-parse", "--absolute-git-dir", "--git-common-dir"],
                          capture_output=True, text=True)
    if done.returncode != 0:
        return False
    own, common = done.stdout.splitlines()
    return Path(own).resolve() != (Path(path) / common).resolve()


def is_tree(path, branch=None):
    """Whether `path` is a worktree's workspace, in a worktree of its own (not a directory inside the base
    checkout), on `branch` when one is given (plan 4 review, S1; b1063)."""
    path = Path(path)
    if not path.is_dir() or not _in_linked(path):
        return False
    return branch is None or current_branch(path) == branch


def tree_for(root, path, branch, command, start=None):
    """The worktree of `branch` whose workspace is `path`, made when it is not there: an empty directory there is
    replaced, anything else that is not that worktree is refused, naming the path. Whether it was made."""
    path = Path(path)
    if is_tree(path, branch):
        return False
    for folder in (path, top_of(root, path)):
        if folder.exists():
            if not folder.is_dir() or any(folder.iterdir()):
                raise Refused("%s: %s is not the worktree of %s; move it away, then run %s again" % (
                    command, folder, branch, command))
            folder.rmdir()
    add_tree(root, path, branch, start)
    return True


def uncommitted(tree):
    """The paths a worktree has changed and not committed, untracked files included (`.shop/scratch/` left out)."""
    out = git(tree, "status", "--porcelain", "--untracked-files=all").stdout.splitlines()
    top = layout.top_level(tree)
    scratch = Path(os.path.relpath(layout.located(tree).scratch, top)).as_posix()     # git's paths are the top's
    return [line[3:] for line in out if not line[3:].startswith(scratch)]


def discard(tree):
    """The worktree put back to its last commit: every change not committed, staged or not, and every untracked file
    discarded (`.shop/scratch/` and ignored files left), as `uncommitted` reads them (reviews r34, i1434)."""
    top = layout.top_level(tree)
    scratch = Path(os.path.relpath(layout.located(tree).scratch, top)).as_posix()
    git(top, "reset", "-q", "--hard", "HEAD")
    git(top, "clean", "-fdq", "-e", "/%s/" % scratch)


def remove_tree(root, path):
    """The worktree whose workspace or top level is `path` removed, its changes with it, and git's record of it
    pruned; a missing path is no error, an empty directory is removed, and a directory that is not a worktree is left
    alone (S1)."""
    path = Path(path)
    if is_tree(path):
        git(root, "worktree", "remove", "--force", str(layout.top_level(path)))
    elif path.is_dir() and not any(path.iterdir()):
        path.rmdir()
    git(root, "worktree", "prune")


def remote_head(root, remote_name, branch):
    """The sha `branch` is at on `remote_name`, or None when it is not there (or the remote cannot be read)."""
    done = subprocess.run(["git", "ls-remote", remote_name, "refs/heads/%s" % branch], cwd=root, capture_output=True,
                          text=True)
    return done.stdout.split()[0] if done.returncode == 0 and done.stdout.split() else None


def push(root, remote_name, branch, command="work batch"):
    """`git push -u <remote> <branch>`; refused under `command`, naming the branch, the remote and git's reason."""
    said = push_failure(root, remote_name, branch)
    if said is not None:
        raise Refused("%s: the push of %s to %s failed: %s" % (command, branch, remote_name, said))
