"""The check results of a commit (b1198): what a check of the repository answered when it held, kept for a later check of
the same commit to take, so that one reviewed head is checked once.

Kept under `<git common dir>/shopsystem-bdd/check-results/<commit>/<the context's folder>/`, shared by the worktrees and
never committed: `features.json`, each feature whose audit held (scenarios r101-r104, `Audit`), and `tests.json`, the
tests a submit's whole run passed (reviews r43, `keep_tests`), which `spec decisions --check` reads (decisions r39-r41,
`passed`). A result is kept and taken only while the worktree has no uncommitted change, an untracked file included
(`head`); a check that failed is never kept. What cannot be read or written is a check made again, never an error, and
only the `COMMITS` commits kept last stay."""
import contextlib
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import readiness_before
from batch_git import common_dir, offset
from plumbing.shop_refused import Refused

FOLDER = "shopsystem-bdd/check-results"
FEATURES, TESTS = "features.json", "tests.json"
COMMITS = 20
NAMED = 5


def head(root):
    """The commit checked out in the worktree of `root` when it has no uncommitted change, else None."""
    done = subprocess.run(["git", "--no-optional-locks", "status", "--porcelain=v2", "--branch"], cwd=root,
                          capture_output=True, text=True)
    lines = done.stdout.splitlines() if done.returncode == 0 else []
    if not lines or any(not line.startswith("# ") for line in lines):
        return None
    oid = lines[0].removeprefix("# branch.oid ")
    return None if oid == "(initial)" else oid


def folder(root, commit):
    """Where the check results of the context `root` at `commit` are kept."""
    return common_dir(root) / FOLDER / commit / (offset(root).as_posix().replace("/", "%") + "%")


def _read(path):
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _write(path, found):
    with contextlib.suppress(OSError):
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, own = tempfile.mkstemp(dir=path.parent, prefix=".tmp-")
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            json.dump(found, out)
        os.replace(own, path)
        commits = sorted(path.parents[2].iterdir(), key=lambda p: p.stat().st_mtime, reverse=True)
        for old in commits[COMMITS:]:
            shutil.rmtree(old, ignore_errors=True)


class Audit:
    """The audit of the features `files`, {capability: its feature file}: `held`, the capabilities a kept result of this
    commit answers for, and `keep`, which keeps the ones that held now. A result answers for the feature file's bytes
    and all the generation reads (readiness_before's `key`: the specification, the plugin's scripts and grammar and the
    grammar tools), so one made by another plugin, or of a file git ignores, is never taken."""

    def __init__(self, root, files):
        self.root, self.commit, self.held, self.path, self.digests = root, head(root), [], None, {}
        if self.commit is None:
            return
        try:
            stamp = readiness_before.key(Path(root).resolve())
        except (Refused, OSError):      # a context whose layout cannot be read: audited, and nothing kept
            self.commit = None
            return
        for name, file in files.items():
            text = Path(file).read_bytes() if Path(file).is_file() else None
            self.digests[name] = hashlib.sha256(repr((stamp, os.path.relpath(file, root), text)).encode()).hexdigest()
        self.path = folder(root, self.commit) / FEATURES
        self.read()

    def read(self):
        if self.path is not None:
            kept = _read(self.path)
            self.held = [name for name, digest in self.digests.items() if kept.get(name) == digest]

    def keep(self, names):
        """The features of `names`, which held, kept, unless the worktree is no longer as it was read."""
        if self.path is not None and names and head(self.root) == self.commit:
            _write(self.path, {**_read(self.path), **{name: self.digests[name] for name in names}})

    def said(self):
        """What the audit answers of the features a kept result answers for: each by its name, more than `NAMED` as how
        many there are."""
        return "held at commit %s when audited before: %s" % (
            self.commit[:12], ", ".join(self.held) if len(self.held) <= NAMED else "%d features" % len(self.held))


@contextlib.contextmanager
def audit(root, files):
    """The `Audit` of `files`; while one is not answered for, no other process audits this context at this commit, so
    the one that comes second waits and takes what the first kept."""
    found = Audit(root, files)
    if found.path is None or len(found.held) == len(files):
        yield found
        return
    with readiness_before.locked(found.path.parent, FEATURES):
        found.read()
        yield found


def keep_tests(root, commit, passed, unpassed):
    """The verdicts of a whole test run at `commit`: the ids that passed, and those selected or left out that did not."""
    _write(folder(root, commit) / TESTS, {"passed": sorted(passed), "unpassed": sorted(unpassed)})


def _of(entry, test):
    """Whether the pytest node id `entry` (a file, a class, a test or one case of it) selects `test`."""
    return test == entry or test.startswith((entry + "::", entry + "["))


def passed(root, commit, entries):
    """The node ids of `entries` whose every test passed in the whole test run kept for `commit`; an entry one of whose
    tests failed, was skipped or was left out of that run is not among them."""
    kept = _read(folder(root, commit) / TESTS) if commit and entries else {}
    good, bad = kept.get("passed", ()), kept.get("unpassed", ())
    return [e for e in entries if any(_of(e, t) for t in good) and not any(_of(e, t) for t in bad)]
