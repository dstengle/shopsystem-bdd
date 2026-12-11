"""tools size: the tracked Python files over a line limit, as the working tree has them; `exceeding`, those a change
touches that are over it (batches r300)."""
import os
import subprocess
import sys

DEFAULT_LIMIT = 300


def tracked():
    """The tracked paths, read from git NUL-separated so a name with a space is whole."""
    done = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True)
    if done.returncode != 0:
        sys.stderr.write(done.stderr)
        sys.exit(1)
    return sorted(path for path in done.stdout.split("\0") if path)


def is_python(path):
    if path.endswith(".py"):
        return True
    try:
        with open(path, "rb") as handle:
            first = handle.readline(200)
    except OSError:
        return False
    return first.startswith(b"#!") and b"python" in first


def line_count(path):
    with open(path, "rb") as handle:
        data = handle.read()
    return data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)


def cmd_size(args):
    os.chdir(getattr(args, "root", None) or ".")   # the context folder `--root` names, its paths relative to it (i1424)
    over = 0
    for path in tracked():
        try:
            if not is_python(path):
                continue
            count = line_count(path)
        except OSError:  # deleted in the working tree: the scenarios are silent
            continue
        if count > args.limit:
            print("%s %d" % (path, count))
            over += 1
    return 1 if over else 0


def exceeding(tree, since, limit=DEFAULT_LIMIT):
    """[(Python file, line count)] of each Python file the change of the clean worktree `tree` since the commit
    `since` touches that is over `limit` lines at its head (batches r300, i1343: `work batch done`), its paths
    relative to `tree`."""
    done = subprocess.run(["git", "diff", "--name-only", "--relative", "--diff-filter=d", since, "HEAD"],
                          capture_output=True, text=True, cwd=tree)
    found = []
    for path in done.stdout.splitlines():
        full = os.path.join(tree, path)
        if is_python(full) and line_count(full) > limit:
            found.append((path, line_count(full)))
    return found
