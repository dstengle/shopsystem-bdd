"""migrate_upgrade_session beyond the scenarios of upgrades r104-r106 (i1885): a repository of no shop file, a shop of no
record context, what the session is told of the shop's other contexts, and a cache that cannot be written."""
import json
import os
import subprocess

import pytest
import shop_run
from plumbing import layout, shop_layout
from upgrades import migrate_upgrade, migrate_upgrade_session

NOW = migrate_upgrade.plugin_version()
OLD = "0.23.1"
INDEX = "---\nid: bounded-context/example.org/acme/%s\nkind: bounded-context\n---\n"


def repository(root, releases, record=None):
    """A git repository of a context folder for each of `releases` ({name: release}), listed in a shop file."""
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    for name, release in releases.items():
        lay = layout.default(root / name)
        for path, text in ((lay.index, INDEX % (name or "one")), (lay.plugin_version, release + "\n")):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    if "" not in releases:
        shop_layout.file(root).write_text(shop_layout.render({name: name for name in releases}, record))
    return root


@pytest.fixture
def starts(tmp_path):
    def run(folder, cache=tmp_path / "cache"):
        done = shop_run.run("migrate", "status", "--hook", cwd=folder, env=dict(os.environ, XDG_CACHE_HOME=str(cache)))
        assert (done.returncode, done.stderr) == (0, ""), done.stdout + done.stderr
        if not done.stdout.startswith("{"):
            return "", done.stdout
        said = json.loads(done.stdout)
        return said["systemMessage"], said.get("hookSpecificOutput", {}).get("additionalContext", "")
    return run


def test_a_repository_of_no_shop_file_is_this_repository(tmp_path, starts):
    person, session = starts(repository(tmp_path / "r", {"": OLD}))
    assert "an upgrade is needed for this repository, on release %s" % OLD in person
    assert "Offer the person the upgrade" in session


def test_nothing_is_said_of_a_shop_on_the_plugin_s_release(tmp_path, starts):
    root = repository(tmp_path / "r", {"a": NOW, "b": NOW}, "a")
    assert [starts(folder) for folder in (root, root / "a")] == [("", ""), ("", "")]


@pytest.mark.parametrize("record", [None, "a"])
def test_the_top_level_of_a_shop_tells_of_the_context_behind_and_how_to_upgrade_it(tmp_path, starts, record):
    root = repository(tmp_path / "r", {"a": NOW, "b": OLD}, record)
    person, session = starts(root)
    assert "an upgrade is needed for b," in person and "\n" not in person
    assert "Only on the person's yes" in session
    assert "in %s:" % (root / "b").resolve() in session


def test_a_session_is_offered_its_own_context_s_upgrade_once(tmp_path, starts):
    root = repository(tmp_path / "r", {"a": OLD, "b": NOW}, "b")
    assert starts(root / "a")[1].count("migrate upgrade`") == 1


def test_a_cache_that_cannot_be_written_tells_again_and_never_fails(tmp_path, monkeypatch, capsys):
    root = repository(tmp_path / "r", {"a": OLD})
    (tmp_path / "file").write_text("")
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "file"))
    monkeypatch.setattr(migrate_upgrade, "STEPS", [])
    monkeypatch.chdir(root)
    for _ in range(2):
        assert migrate_upgrade_session.run() == 0
        assert "nothing is to be done" in json.loads(capsys.readouterr().out)["systemMessage"]
