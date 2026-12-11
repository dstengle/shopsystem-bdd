"""tools: the layout rule of `check` (decision 0168, b1022, code-analysis r19-r21): each layout path a change adds to a
Python file under `scripts`, `hooks` or `tests`, read with ast on the lines the diff against the base adds (`git diff
-U0`), the two path modules apart (`PATH_MODULES`). A layout path is a text of a layout folder (`FOLDERS`) used as a
path segment (joined with `/`, `os.path.join`, `Path(...)`, `joinpath`, `open`) or a path text opening with one, and
`__file__`, `Path.cwd()`, `os.getcwd()` and `--show-toplevel`, which only an entry point (a script with no `.py`, which
the rule never reads) may use; a subcommand's name in an argument list is no path segment."""
import ast
import functools
import re
import subprocess
from pathlib import Path

from plumbing import layout, plugin_home

# the two Python files every other one gets its file paths from, as paths in the plugin's folder
PATH_MODULES = tuple(Path(m.__file__).resolve().relative_to(plugin_home.SCRIPTS.parent).as_posix()
                     for m in (layout, plugin_home))
FOLDERS = frozenset(("spec", "features", "tests", ".shop", "capabilities", "vocabulary", "decisions", "modules",
                     "adapters", "backlog", "records", "quotes", "scripts", "grammar"))
UNDER = frozenset(("scripts", "hooks", "tests"))
JOINS = frozenset(("Path", "PurePath", "PosixPath", "join", "joinpath", "open"))
ROOTS = frozenset(("cwd", "getcwd"))
PATHLIKE = re.compile(r"[\w.\-<>*{}%]*(?:/[\w.\-<>*{}%]*)+")
TOPLEVEL = re.compile(r"-{2}show-toplevel")    # git's option, a pattern that is not itself the text
HUNK = re.compile(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", re.MULTILINE)


def ruled(path, folder=None):
    """Whether the rule reads the Python file `path` (relative to the context folder `folder`; one of the plugin's, in
    a context whose layout keeps the plugin in a folder of its own, relative to that folder: shopfloor's `plugin/`,
    plugin_home.plugin_folder, b1020)."""
    found = plugin_home.plugin_folder(folder) if folder is not None else None
    path = Path(path).as_posix()
    home = Path(found).resolve().relative_to(Path(folder).resolve()).as_posix() if found else "."
    inner = path[len(home) + 1:] if home != "." and path.startswith(home + "/") else path
    parts = Path(inner).parts
    return bool(parts) and parts[0] in UNDER and inner not in PATH_MODULES


def added(since, path, folder):
    """The numbers of the lines of `path` (relative to the context folder `folder`) the diff against `since` adds; a
    file moved is diffed against where it was, so a move adds only the lines it changes (b1020)."""
    return _added(since, str(folder)).get(Path(path).as_posix(), set())


@functools.cache
def _added(since, folder):
    """{Python file relative to `folder`: the numbers of the lines the diff against `since` adds}, renames followed
    over the whole repository, so a file moved into the folder from above it is a rename."""
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], capture_output=True, text=True,
                            cwd=folder).stdout.strip()
    done = subprocess.run(["git", "-c", "diff.renameLimit=0", "diff", "-U0", "-M", since, "--", ":(top)*.py"],
                          capture_output=True, text=True, errors="replace", cwd=folder)
    out, path = {}, None
    for line in done.stdout.splitlines():
        if line.startswith("+++ "):
            path = line[len("+++ b/") + len(prefix):] if line.startswith("+++ b/" + prefix) else None
        elif path is not None and (found := HUNK.match(line)):
            start = int(found.group(1))
            out.setdefault(path, set()).update(range(start, start + int(found.group(2) or 1)))
    if "..." not in since:     # against a revision, the working tree's: a file no commit holds adds every line
        for path in untracked(folder):
            out[path] = set(range(1, len((Path(folder) / path).read_text(encoding="utf-8").splitlines()) + 1))
    return out


def untracked(folder):
    """The Python files no commit holds and git does not ignore, relative to the context folder `folder`: of it alone,
    when it is below the top level of its repository (code-analysis r27)."""
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], capture_output=True, text=True,
                            cwd=folder).stdout.strip()
    done = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--full-name", "--", ":(top)*.py"],
                          capture_output=True, text=True, cwd=folder)
    return [path[len(prefix):] for path in done.stdout.splitlines() if path.startswith(prefix)]


def source(since, path, folder):
    """The text of `path` the diff's added lines are numbered in: the commit's for a range of commits, else the file;
    `path` relative to the context folder `folder`, which git reads it below (`HEAD:./<path>`, b1064)."""
    if "..." not in since:
        return (Path(folder) / path).read_text(encoding="utf-8")
    done = subprocess.run(["git", "show", "HEAD:./%s" % path], capture_output=True, text=True, cwd=folder)
    return done.stdout


def name_of(func):
    return func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else ""


def opens_folder(text):
    """A path text whose first segment is a layout folder (`spec/index.md`, `/.shop/backlog`)."""
    if "/" not in text or not PATHLIKE.fullmatch(text):
        return False
    return next((s for s in text.split("/") if s not in ("", ".")), "") in FOLDERS


def segment(node, parent):
    """Whether the text `node` is used as a path segment in `parent`."""
    if isinstance(parent, ast.BinOp):
        return isinstance(parent.op, ast.Div)
    return isinstance(parent, ast.Call) and node in parent.args and name_of(parent.func) in JOINS


def layout_paths(text):
    """[(line, layout path)] of the Python source `text`, in order; none when it does not parse."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return []
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == "__file__":
            found.append((node.lineno, "__file__"))
        elif isinstance(node, ast.Call) and name_of(node.func) in ROOTS and not node.args:
            found.append((node.lineno, ast.unparse(node.func) + "()"))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            value = node.value
            if TOPLEVEL.fullmatch(value) or opens_folder(value) or (
                    value in FOLDERS and segment(node, parents.get(node))):
                found.append((node.lineno, value))
    return sorted(found)


def check(since, paths, folder="."):
    """Print each layout path the change adds as `<path>:<line>: layout path <text>`, `paths` relative to the context
    folder `folder`; whether there was any."""
    print("== layout ==")
    ruled_paths = [p for p in paths if ruled(p, folder)]
    if not ruled_paths:
        print("no changed Python file under scripts, hooks or tests")
        return False
    found = []
    for path in ruled_paths:
        lines = added(since, path, folder)
        found += ["%s:%d: layout path %s" % (path, n, text) for n, text in layout_paths(source(since, path, folder))
                  if n in lines]
    print("\n".join(found) or "clean")
    return bool(found)


def adding(tree, since):
    """[(Python file, line, layout path)] of each layout path the change of the clean worktree `tree` since the commit
    `since` adds (batches r228, b1055: `work batch done`), its paths relative to `tree` (`--relative`, b1064)."""
    done = subprocess.run(["git", "diff", "--name-only", "--relative", "--diff-filter=d", since, "HEAD"],
                          capture_output=True, text=True, cwd=tree)
    found = []
    for path in (p for p in done.stdout.splitlines() if p.endswith(".py") and ruled(p, tree)):
        lines = added(since, path, tree)
        found += [(path, n, text) for n, text in layout_paths(source(since, path, tree)) if n in lines]
    return found
