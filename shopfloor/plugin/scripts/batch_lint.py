"""The lint check `work batch done` runs itself (i1464, batches r438-r440), where the settings file of the task's
workspace holds the code rule `layout`: a finding of an analysis tool a kept change adds to a Python file it touches
refuses the finish, naming the finding, the Python file and the `Python file adding a finding` reason.

`adding` runs `shop tools check` in the workspace against the batch's base revision and reads the findings of ruff, vulture
and import-linter in what it prints; the layout and size findings it prints too have reasons of their own (batch_finish's).
Only where there is one does it lint the same files as the base revision holds them, a moved file under its old name,
in a detached worktree taken away again. A finding is added when the base gives its file no such finding, whatever
line either is on. A tool that is missing is said on stderr and finds nothing; a lint that could not run refuses."""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import tools_env
from batch_git import SCRIPTS, git, offset, remove_tree
from plumbing.shop_files import Refused

ADDING = "Python file adding a finding"
MISSING = "analysis tool missing"
TOOLS = ("ruff", "vulture", "import-linter")
SPOT = re.compile(r"(?P<path>[^:\s][^:]*\.pyi?):(?P<line>\d+):(?:\d+:)? (?P<text>.+)")     # ruff's and vulture's
IMPORT = re.compile(r"[-\s]*(?P<text>(?P<module>[\w.]+) -> [\w.]+) \(l\.(?P<line>\d+)")     # an import of a broken contract
LINE = re.compile(r"\bline \d+")      # a line a finding's text names


def changed(tree, since):
    """{Python file: the name the commit `since` holds it by, None when it holds none} of the files the change of the
    clean worktree `tree` touches, relative to it."""
    out = git(tree, "diff", "--name-status", "--relative", "-M", "--diff-filter=d", since, "HEAD").stdout
    rows = [line.split("\t") for line in out.splitlines()]
    return {row[-1]: None if row[0] == "A" else row[1] for row in rows if row[-1].endswith(".py")}


def linted(tree, *args):
    """What `shop tools check` prints of the workspace `tree`."""
    tree = Path(tree).resolve()
    python = tools_env.project_python(str(tree))[0]
    done = subprocess.run([sys.executable, str(SCRIPTS / "shop"), "tools", "check", "--json", "--root", str(tree),
                           "--python", python, *args], cwd=tree, capture_output=True, text=True,
                          env=dict(os.environ, RUFF_NO_CACHE="true"))     # the workspace left as it was
    try:
        said = json.loads(done.stdout)
    except ValueError:
        said = {"outcome": "broken"}
    text = said.get("content") or ""
    if said["outcome"] == "broken" or "== %s ==" % TOOLS[-1] not in text:
        raise Refused("the lint of %s could not run: %s" % (tree, done.stderr.strip() or text))
    for error in said.get("errors") or []:
        if error["reason"] == MISSING:
            sys.stderr.write("work batch done: linted without a missing analysis tool: %s\n" % ", ".join(
                n.split(":", 1)[-1] for n in error["names"]))
    return text


def findings(text, files):
    """[(Python file, line, finding)] of the analysis tools in what a lint printed, of the Python files `files`."""
    found, tool = [], None
    for line in text.splitlines():
        if line.startswith("== ") and line.endswith(" =="):
            tool = line[3:-3]
            continue
        match = (IMPORT if tool == TOOLS[-1] else SPOT).match(line) if tool in TOOLS else None
        if match is None:
            continue
        path = _file(match["module"], files) if tool == TOOLS[-1] else os.path.normpath(match["path"])
        one = (path, int(match["line"]), match["text"])
        if path in files and one not in found:
            found.append(one)
    return found


def _file(module, files):
    """The Python file of `files` the dotted `module` is, or None."""
    ends = ["%s%s" % (module.replace(".", "/"), end) for end in (".py", "/__init__.py")]
    return next((f for f in files if any(f == e or f.endswith("/" + e) for e in ends)), None)


def _at_base(root, batch, names):
    """The findings of the Python files `names` as the batch's base revision holds them; none where it holds none."""
    if not names:
        return []
    with tempfile.TemporaryDirectory(prefix="lint-") as folder:
        top = Path(folder).resolve() / "base"      # macOS reaches it through a symbolic link; `linted` resolves its tree
        git(root, "worktree", "add", "-q", "--detach", str(top), batch.forked_from)
        try:
            tree = top / offset(root)
            return findings(linted(tree, *[str(tree / name) for name in names]), names)
        finally:
            remove_tree(root, top)


def adding(root, batch, tree):
    """[(Python file, line, finding)] of each finding the task's change in its workspace `tree` adds."""
    files = changed(tree, batch.forked_from)
    here = findings(linted(tree, "--base", batch.forked_from), files) if files else []
    if not here:
        return []
    before = {(path, LINE.sub("line", text)) for path, _, text in _at_base(
        root, batch, sorted(name for name in files.values() if name))}
    return [one for one in here if (files[one[0]], LINE.sub("line", one[2])) not in before]


def refuse(root, batch, tree, branch, said):
    """Refused when a kept change adds a finding to a Python file, naming each finding and each file (r438)."""
    found = adding(root, batch, tree)
    if found:
        files = list(dict.fromkeys(path for path, _, _ in found))
        raise Refused("%s: %s: a kept change on %s adds a finding of an analysis tool, which the batch's base does not "
                      "have: %s" % (said, ADDING, branch, "; ".join("%s:%d: %s" % one for one in found)),
                      reason=ADDING, names=["finding:%s:%d: %s" % one for one in found]
                      + ["Python file:%s" % path for path in files])
