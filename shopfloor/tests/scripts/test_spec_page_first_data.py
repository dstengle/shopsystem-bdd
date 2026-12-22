"""The first data the pages' server gives after it starts (i1890): what is kept on disk from one start to the next
(spec_page_kept) is not read again, also after a commit, of which the new commits alone are read, and after a changed
file, whose text alone is; the data is the same as with nothing kept, and with a cache that cannot be read or written.
Beside it, the data around a file that is not UTF-8: that file spoils its own page and no other."""
import subprocess
import sys

import pages_artifact_testing as A
import pages_testing as P
import pytest
import spec_code_files
import spec_page_artifact_data
import spec_page_html
import spec_page_kept
import spec_page_names
from plumbing import layout, plugin_home

NAMES = (A.ITEM, "i1", "kitchen", "kitchen#r1", "quote-5")


@pytest.fixture(autouse=True)
def cache(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    return tmp_path / "cache"


@pytest.fixture
def shop(tmp_path):
    root = tmp_path / "kitchens"
    root.mkdir()
    A.write(root)
    return root


@pytest.fixture
def started(shop, monkeypatch):
    """`started()`: (the data of NAMES a server that starts now gives, the artifacts whose mentions it finds, the
    commits of each log of git it reads)."""
    run = subprocess.run

    def start():
        noted, logs = [], []

        def running(command, *args, **more):
            if command[0] == "git" and "log" in command and "--topo-order" in command:
                logs.append(command[command.index("--") - 1])
            return run(command, *args, **more)

        def noting(artifact):
            noted.append(artifact.name)
            return spec_page_html.noted(artifact)
        monkeypatch.setattr(subprocess, "run", running)
        names = spec_page_names.Names(shop, noting)
        data = [spec_page_artifact_data.gathered(names, name) for name in NAMES]
        monkeypatch.setattr(subprocess, "run", run)
        return data, noted, logs
    return start


def head(shop):
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=shop, capture_output=True, text=True, check=True).stdout.strip()


def anew(started, monkeypatch, tmp_path):
    """The data with nothing kept."""
    with monkeypatch.context() as other:
        other.setenv("XDG_CACHE_HOME", str(tmp_path / "another"))
        return started()[0]


def test_the_next_start_finds_no_mention_and_reads_no_log_again(shop, started):
    first, noted, logs = started()
    assert A.ITEM in noted and logs == [head(shop)] * 2
    assert started() == (first, [], [])


def test_after_a_commit_the_new_commits_alone_are_read(shop, started, monkeypatch, tmp_path):
    started()
    before, lay = head(shop), layout.located(shop)
    (shop / "utensils" / "spoon.py").rename(shop / "utensils" / "scoop.py")
    P.commit(shop, "i1")
    (shop / "utensils" / "whisk").unlink()
    kitchen = lay.capability("kitchen")
    kept = kitchen.read_text()
    kitchen.write_text(kept + "\n### [r8] A drawer is painted\nThe kitchen service shall paint the drawer.\n")
    P.commit(shop)
    kitchen.write_text(kept.replace("retired: [", "retired: [r8, "))
    P.commit(shop, A.ITEM)
    data, noted, logs = started()
    assert logs == ["%s..%s" % (before, head(shop))] * 2
    assert set(noted) == {"kitchen", "kitchen#r8"}
    assert "utensils/scoop.py" in A.connected(data[1])["Python files"]
    assert data == anew(started, monkeypatch, tmp_path)


def test_a_last_commit_that_does_not_follow_the_kept_one_is_read_whole(shop, started, monkeypatch, tmp_path):
    P.code(shop, "utensils/cup.py", "CUP = 1")
    P.commit(shop, "i1")
    assert "utensils/cup.py" in A.connected(started()[0][1])["Python files"]
    subprocess.run(["git", "reset", "-q", "--hard", "HEAD~1"], cwd=shop, check=True)
    data, _, logs = started()
    assert logs == [head(shop)] * 2 and data == anew(started, monkeypatch, tmp_path)


def test_after_a_changed_file_the_mentions_of_its_text_alone_are_found(shop, started, monkeypatch, tmp_path):
    started()
    path = layout.located(shop).backlog / "i27.md"
    path.write_text(path.read_text().replace("i20", "i1"))
    data, noted, logs = started()
    assert (noted, logs) == (["i27"], [])
    assert "i27" not in A.connected(data[0]).get("named by", []) and "i27" in A.connected(data[1])["named by"]
    assert data == anew(started, monkeypatch, tmp_path)


def test_what_is_kept_of_python_files_is_of_the_files_git_lists_now(shop, started):
    """i1892: a file changed or gone leaves nothing behind in what is kept, and what still stands is kept."""
    def kept():
        return spec_page_kept.read(shop, "python", spec_code_files.BY)
    started()
    first = kept()
    path = layout.located(shop).backlog / "i27.md"
    path.write_text(path.read_text() + "\nLook a third time.\n")
    (shop / "utensils" / "whisk").unlink()
    P.commit(shop)
    started()
    listed = subprocess.run(["git", "ls-files", "-s", "--full-name", ":/"], cwd=shop, capture_output=True, text=True,
                            check=True).stdout.splitlines()
    now = {"%s\t%s" % (said, shop.resolve() / name) for said, name in (line.split("\t") for line in listed)}
    assert set(first) - now and set(kept()) <= now
    assert set(kept()) & set(first) and any(what.endswith("/i27.md") for what in kept())


def test_a_cache_that_cannot_be_read_or_written_is_passed_over(started, cache, monkeypatch, tmp_path):
    first = started()[0]
    kept = list(cache.rglob("*.json"))
    assert sorted(path.stem for path in kept) == ["changed", "mentions", "python", "taken"]
    for path in kept:
        path.write_bytes(b"\xff{")
    assert started()[0] == first
    (tmp_path / "a file").write_text("")
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "a file"))
    assert started()[0] == started()[0] == first


def test_what_other_code_made_is_passed_over(started, monkeypatch):
    first, noted, logs = started()
    monkeypatch.setattr(spec_page_kept, "_made_by", lambda by: "other code")
    assert started() == (first, noted, logs)


def test_the_code_that_finds_the_mentions_is_all_among_what_they_are_kept_by(shop):
    ran = set()
    artifacts = list(spec_page_names.Names(shop, None).shop().every())
    sys.setprofile(lambda frame, *_: ran.add(frame.f_code.co_filename))
    try:
        for artifact in artifacts:
            spec_page_html.noted(artifact)
    finally:
        sys.setprofile(None)
    own = {path.name for path in plugin_home.SCRIPTS.glob("*.py") if str(path) in ran}
    assert own and own <= set(spec_page_names.BY)


def test_what_is_kept_of_a_shop_that_is_gone_is_taken_out(shop, started, cache, tmp_path):
    started()
    shop.rename(tmp_path / "moved")
    spec_page_kept.write(tmp_path / "moved", "mentions", spec_page_names.BY, {})
    assert [path.read_text() for path in cache.rglob(spec_page_kept.SHOP)] == [str(tmp_path / "moved")]


@pytest.mark.parametrize("name,file", [
    ("i1", lambda lay: lay.backlog / "i1.md"), ("i21", lambda lay: lay.backlog / "i21.md"),
    ("quote-5", lambda lay: lay.quotes / "5.md"), ("kitchen", lambda lay: lay.capability("kitchen")),
    ("q3", lambda lay: lay.requests / "q3.md"), ("batch-9", lambda lay: lay.batches / "9" / "plan.md"),
    ("batch-9/review-1", lambda lay: lay.batches / "9" / "review-1.md"),
    (A.OILED, lambda lay: next(lay.decisions.glob("0009-*.md")))], ids=lambda v: v if isinstance(v, str) else "")
def test_a_file_that_is_not_utf_8_spoils_its_own_page_alone(shop, name, file):
    another = layout.located(shop).decisions / "0010-drawers-are-shut.md"
    P._file(another, "design-decision", "drawers-are-shut", (), "# 0010. Drawers are shut\n")
    file(layout.located(shop)).write_bytes(b"\xff\xfe")
    assert A.read(shop, name)[0] == 404
    for other in {A.ITEM, "i1", "i22", "quote-5", "epic-6", "batch-4", "decision 0010"} - {name}:
        status, found = A.read(shop, other)
        assert status == 200, (other, found)
        assert name not in [each["name"] for each in found["connections"]]
