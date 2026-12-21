"""An item's chore (capability readiness r51-r54, batches r41-r43; b316): what an item with no behaviour a scenario
checks names in place of requirement lines, the files its work changes and the command whose exit code 0, no outcome
of a `shop` command left unread that is refused, failed or broken (outcome_read), shows it done, kept as the item
file's section `## Chore`:

    Files:
    - scripts/foo.py
    - docs/guide/

    Check: `python3 -m pytest -q tests/scripts/test_foo.py`

`work chore` writes it (and, run again, replaces it) and commits the item; a path under spec/, features/ or .shop/ is
refused (lines own spec/ and features/, `work` owns .shop/). A chore and requirement lines exclude each other:
`work chore` refuses an item that holds a requirement, `work line` one that holds a chore (`refuse_line`). `work
batch done` runs the check in the task's worktree and refuses a commit of the task that touches a path the chore does
not name (`run`, `outside`)."""
import posixpath
import shlex
import subprocess
from pathlib import Path
from typing import NamedTuple

import outcome_read
from backlog_items import Refused, commit, find, label, one_line
from backlog_section import SECTION, takes

HEADING = "Chore"
OWNED = ("spec", "features", ".shop")
TAKES = ("idea", "refined", "shaped")
# the refusals finish declares of a chore item's task (batches r279, r280)
BREAKING, OUTSIDE = "chore breaking", "file outside the chore"
# a ready or in-batch item's chore is replaced (drafting r139, r130): widening it needs neither its batch nor reopen
HELD = TAKES + ("ready", "in-batch")


class Chore(NamedTuple):
    files: tuple
    check: str

    def covers(self, path):
        """Whether `path` is a file the chore names or is under a directory it names."""
        return any(path == f or path.startswith(f.rstrip("/") + "/") for f in self.files)


def name(item, chore):
    """How `work` names an item's chore: `the chore of b3 "Title" (check: `cmd`)`."""
    return "the chore of %s (check: `%s`)" % (label(item), chore.check)


def read(item):
    """The item's chore, or None when it has no `## Chore`; a malformed section is refused, naming the item."""
    text = item.sections.get(HEADING)
    if text is None:
        return None
    files, check = [], None
    for line in text.splitlines():
        if line.startswith("- "):
            files.append(line[2:].strip())
        elif line.startswith("Check: `") and line.endswith("`"):
            check = line[len("Check: `"):-1]
        elif line.strip() and line.strip() != "Files:":
            raise Refused("%s: ## Chore: the line %r is not `Files:`, a `- <path>` bullet or `Check: `<command>``" % (
                label(item), line))
    if not files or not check:
        raise Refused("%s: ## Chore names no %s" % (label(item), "file" if not files else "check"))
    return Chore(tuple(files), check)


def render(chore):
    return "Files:\n%s\n\nCheck: `%s`" % ("\n".join("- %s" % f for f in chore.files), chore.check)


def _path(path):
    """`path` as a repository-relative POSIX path; refused when it leaves the repository or is under spec/, features/
    or .shop/."""
    clean = posixpath.normpath(one_line(path, "file").replace("\\", "/"))
    if clean.startswith(("/", "../")) or clean in (".", ".."):
        raise Refused("work chore: the file %s is not a path inside the repository" % path)
    if clean.split("/")[0] in OWNED:
        raise Refused("work chore: the file %s is under %s/, which %s" % (
            path, clean.split("/")[0], "`work` owns" if clean.startswith(".shop") else "requirement lines own"))
    return clean + ("/" if path.rstrip().endswith("/") else "")


def requirements(item):
    """The item's `## Requirements` text, stripped ("" when it has none)."""
    return (item.sections.get(SECTION) or "").strip()


def write(root, item_name, files, check):
    """`work chore`: the item's `## Chore` written (or replaced) and the item committed; refused while the item holds
    a requirement, naming it. A ready or in-batch item takes one only in place of the chore it holds (r139, r130):
    `work batch done` reads the chore from the base's item."""
    item = find(root, item_name)
    takes(item, "work chore", HELD if read(item) is not None else TAKES)
    held = requirements(item)
    if held:
        import backlog_lines
        ids = backlog_lines.ids(backlog_lines.read(item, "the item")) or [held.splitlines()[0]]
        raise Refused("work chore: %s holds the requirement %s; a chore and requirement lines exclude each other" % (
            label(item), ", ".join(ids)))
    if not files:
        raise Refused("work chore: give the files the work changes, each with --file")
    chore = Chore(tuple(dict.fromkeys(_path(f) for f in files)), one_line(check, "check"))
    item.sections[HEADING] = render(chore)
    commit(root, item, "work chore: %s" % label(item))
    return item, chore


def refuse_line(root, item_name):
    """`work line`'s refusal of an item that holds a chore, naming the chore."""
    item = find(root, item_name)
    chore = read(item)
    if chore is not None:
        raise Refused("work line: %s holds %s; a chore and requirement lines exclude each other" % (
            label(item), name(item, chore)))


def outside(chore, paths):
    """The paths of `paths` the chore does not name, in order."""
    return [p for p in paths if not chore.covers(p)]


def _ran(chore, tree, workspace=None, root=None):
    """The completed run of the chore's check, made in `tree` by the shell in the environment a task's tests run
    in (b771, b784): the plugin's scripts on PYTHONPATH, its leading words read by batch_command's rule over `tree`,
    `workspace` and `root` as `run_tests` reads them, the rest the shell's (b940)."""
    from batch_command import shell
    from batch_git import scripts_env
    return subprocess.run(shell(chore.check, tree, workspace, root), shell=True, cwd=tree, capture_output=True,
                          text=True, env=scripts_env())


def _tail(done):
    return "\n".join((done.stdout + done.stderr).splitlines()[-20:])


def run(chore, tree, workspace=None, root=None):
    """(0 when the chore's check holds, its output's last lines): its exit when that is other than 0, 1 when it exits 0
    and leaves a refused, failed or broken outcome unread (outcome_read, b943)."""
    done = _ran(chore, tree, workspace, root)
    return done.returncode or int(not outcome_read.holds(done)), _tail(done)


def cmd_chore(args):
    item, chore = write(args.root, args.name, args.file, args.check)
    print("%s: %s" % (label(item), name(item, chore)))
    return 0


def add_parser(sub):
    p = sub.add_parser("chore", help="write a chore into an item in place of requirement lines: the files its work "
                       "changes and the command whose exit 0 shows it done, and commit it")
    p.add_argument("name")
    p.add_argument("--file", action="append", default=[], help="a file or directory the work changes (repeatable)")
    p.add_argument("--check", required=True, help="the command whose exit code 0 shows the work done")


def unlined(item):
    """The readiness bar's reasons of an item that holds a chore: none, unless it holds requirement lines too."""
    if requirements(item):
        return ["it holds a chore and requirement lines, which exclude each other: take one of them out"]
    return []


def said(item, tree=None):
    """The chore's lines in a brief, in place of requirement ids: its files and its check; none for an item with no
    chore. Given the task's worktree `tree`, the check names it as its folder, `cd <tree> && <check>`, so it runs as
    given from any folder (batches r391, r393, i1456)."""
    chore = read(item)
    if chore is None:
        return []
    check = chore.check if tree is None else "cd %s && %s" % (shlex.quote(str(Path(tree).absolute())), chore.check)
    return ["Chore: build it until its check passes; `shop work batch done` runs it",
            "Chore files (a commit of the task touches no other path): %s" % ", ".join(chore.files),
            "Chore check: `%s`" % check]


def touched(root, since, branch, item_name):
    """The paths each commit on `branch` after `since` that cites the item `item_name` touches, merges left out and the
    features a finish wrote again (b893), relative to the context folder `root` (one outside it with `..`, b1063)."""
    from batch_commits import NOT_REWRITTEN
    from plumbing import shop_files
    out = shop_files.git(root, "log", "--no-merges", *NOT_REWRITTEN, "--format=%x1e%(trailers:key=Item,valueonly,separator=%x2c)%x00",
                         "--name-only", "%s..%s" % (since, branch))
    prefix = shop_files.git(root, "rev-parse", "--show-prefix").strip()     # git's paths are its top level's
    paths = []
    for entry in filter(str.strip, out.split("\x1e")):
        cited, _, names = entry.partition("\x00")
        if item_name in {c.strip() for c in cited.split(",")}:
            paths += [_placed(p, prefix) for p in names.splitlines() if p.strip()]
    return list(dict.fromkeys(paths))


def _placed(path, prefix):
    """git's `path`, relative to its top level, as a path relative to the folder at `prefix` below it."""
    if path.startswith(prefix):
        return path[len(prefix):]
    return posixpath.relpath(path, prefix)


def in_scope(root, since, branch, item, said_as, own=()):
    """`work batch done`'s refusal of a chore item's commit that touches a path its chore does not name, nor `own`
    (the task's own changelog entry, batches r296), naming it and the `file outside the chore` reason (r280)."""
    chore = read(item)
    if chore is None:
        return
    found = [p for p in outside(chore, touched(root, since, branch, item.name)) if p not in own]
    if found:
        raise Refused("%s: %s: a commit on %s touches %s, which %s does not name" % (
            said_as, OUTSIDE, branch, ", ".join(found), name(item, chore)),
            reason=OUTSIDE, names=["file:%s" % f for f in found])


def passes(item, tree, said_as, workspace=None, root=None):
    """`work batch done`'s refusal of a chore item while its check does not hold in `tree` (with the interpreter
    `run_tests` gets of `tree`, `workspace` and `root`), naming the chore, its check's last lines (`output:<text>`) and the
    `chore breaking` reason (r279)."""
    chore = read(item)
    if chore is None:
        return
    done = _ran(chore, tree, workspace, root)
    if not outcome_read.holds(done):
        named = name(item, chore)
        raise Refused("%s: %s: %s fails in %s (%s):\n%s" % (said_as, BREAKING, named, tree, outcome_read.why(done),
                                                           _tail(done)), reason=BREAKING,
                      names=["chore:%s" % named] + ["output:%s" % text for text in [_tail(done)] if text.strip()])


COMMANDS = {"chore": cmd_chore}
