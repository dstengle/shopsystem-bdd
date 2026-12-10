"""Which paths the specification service's apply writes is read once per call (i1400, the i1358 re-run's R7): batch_merge's
`_ours`, `clashes` and `_kept` and batch_rebuild's `taken` run `owned_paths` a fixed number of times whatever the
number of paths they decide over, and so does a merge."""
import subprocess

import batch_merge
import batch_rebuild
import pytest
from backlog_testing import git
from plumbing import layout

MANY = 1000


def _files(tmp_path, count, text):
    """`count` files in each of the layout's spec, features and first code folder, each holding `text`."""
    lay = layout.located(tmp_path)
    for folder, suffix in ((lay.spec, ".md"), (lay.features, ".feature"), (lay.code[0], ".py")):
        folder.mkdir(parents=True, exist_ok=True)
        for k in range(count):
            (folder / ("f%d%s" % (k, suffix))).write_text(text)


def _repo(tmp_path, count):
    """`main` and `theirs` changing every file of the spec, features and code folders otherwise from their base, and
    `theirs` changing its code folder again after its lines commit; that commit."""
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.email", "t@ex.com")
    git(tmp_path, "config", "user.name", "t")
    _files(tmp_path, count, "base\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "base")
    git(tmp_path, "checkout", "-q", "-b", "theirs")
    _files(tmp_path, count, "theirs\n")
    git(tmp_path, "commit", "-q", "-am", "theirs: the lines")
    since = git(tmp_path, "rev-parse", "HEAD").strip()
    code = layout.located(tmp_path).code[0]
    for k in range(count):
        (code / ("f%d.py" % k)).write_text("theirs again\n")
    git(tmp_path, "commit", "-q", "-am", "theirs: built")
    git(tmp_path, "checkout", "-q", "main")
    _files(tmp_path, count, "ours\n")
    git(tmp_path, "commit", "-q", "-am", "ours")
    return since


@pytest.fixture
def counted(monkeypatch):
    """The runs of `owned_paths`."""
    runs = {"owned": 0}
    owned_paths = batch_merge.owned_paths

    def owned(tree):
        runs["owned"] += 1
        return owned_paths(tree)

    monkeypatch.setattr(batch_merge, "owned_paths", owned)
    return runs


def test_clashes_reads_the_owned_paths_once(tmp_path, counted):
    _repo(tmp_path, MANY)
    clash = batch_merge.clashes(tmp_path, "main", "theirs")
    assert len(clash) == MANY and counted["owned"] <= 1


def test_ours_and_kept_read_the_owned_paths_once_each(tmp_path, counted):
    since = _repo(tmp_path, MANY)
    subprocess.run(["git", "merge", "-q", "--no-ff", "--no-commit", "theirs"], cwd=tmp_path, capture_output=True)
    batch_merge._ours(tmp_path, ())
    assert counted["owned"] <= 1
    batch_merge._kept(tmp_path, "theirs", since, ())
    assert counted["owned"] <= 2


def test_taken_reads_the_owned_paths_once(tmp_path, counted):
    _repo(tmp_path, MANY)
    batch_rebuild.taken(tmp_path, "theirs", ())
    assert counted["owned"] <= 1
    assert (layout.located(tmp_path).spec / "f0.md").read_text() == "theirs\n"


def test_a_merge_reads_the_owned_paths_a_fixed_number_of_times(tmp_path, counted):
    """A merge whose code conflicts are left is refused, having read the owned paths no more than once a step."""
    since = _repo(tmp_path, MANY)
    with pytest.raises(batch_merge.Refused):
        batch_merge.merge(tmp_path, "theirs", "merge theirs", since=since)
    assert counted["owned"] <= 3
