"""`migrate upgrade` while a batch is open in a repository before 0.47.0 (upgrades r64, b997): the batch's words of its
way out, nothing changed, and what is no bar to an upgrade."""
import subprocess

import pytest
from test_migrate_upgrade import INDEX, migrate, repository, status_of

PLAN = """---
id: batch/example.org/acme/shop/batch-%(n)d
kind: batch
status: %(status)s
base: main
forked_from: 0000000000000000000000000000000000000000
branch: batch-%(n)d
pull_request:
---

# batch-%(n)d

## Tasks

| task | item | status | branch |
|---|---|---|---|
| t1 | b1 | running | batch-%(n)d-b1 |

## Plan

One task.
"""
LEAVE = ("finish it with plugin release 0.46.1, the one this repository is on, or run shop work batch abandon batch-7 "
         "and start it again after the upgrade")
WAYS = {"building": LEAVE, "in-review": LEAVE,
        "awaiting-merge": "merge it and run shop work batch merged batch-7 first"}


def shop(version, *batches):
    return repository({"spec/index.md": INDEX, ".shop/plugin-version": version + "\n",
                       **{".shop/batches/%d/plan.md" % n: PLAN % {"n": n, "status": status} for n, status in batches}})


def head(root):
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout


@pytest.mark.parametrize("status", WAYS)
def test_an_open_batch_is_named_with_its_status_and_its_way_out_and_nothing_changes(status):
    root = shop("0.46.1", (6, "merged"), (7, status))
    before = head(root)
    done = migrate(root, "upgrade")
    assert done.gave("refused"), done.stdout
    assert done.stderr.strip() == "migrate changed nothing; batch-7 is %s: %s" % (status, WAYS[status])
    assert (status_of(root), head(root)) == ("", before)
    assert (root / ".shop/plugin-version").read_text() == "0.46.1\n"


def test_a_repository_with_no_git_identity_is_told_of_its_open_batch_first():
    root = shop("0.46.1", (7, "building"))
    for key in ("user.name", "user.email"):
        subprocess.run(["git", "config", "--unset", key], cwd=root, check=True)
    subprocess.run(["git", "config", "user.useConfigOnly", "true"], cwd=root, check=True)
    assert "batch-7 is building" in migrate(root, "upgrade").stderr


@pytest.mark.parametrize("status", ["merged", "abandoned"])
def test_a_batch_that_is_not_open_is_no_bar(status):
    root = shop("0.46.1", (7, status))
    done = migrate(root, "upgrade")
    assert done.gave("done"), done.stderr
    assert head(root) and (root / ".shop/plugin-version").read_text() != "0.46.1\n"


def test_a_batch_file_that_does_not_read_is_named_and_nothing_changes():
    root = shop("0.46.1", (7, "asleep"))
    before = head(root)
    done = migrate(root, "upgrade")
    assert done.gave("refused"), done.stdout
    assert "migrate changed nothing; .shop/batches/7/plan.md: status 'asleep' is not one of" in done.stderr
    assert (status_of(root), head(root)) == ("", before)


def upgraded_to(version, root, monkeypatch, capsys):
    """`migrate upgrade` run from a plugin of release `version`."""
    from upgrades import migrate_upgrade
    monkeypatch.setattr(migrate_upgrade, "plugin_version", lambda: version)
    monkeypatch.setattr(migrate_upgrade.shop_files, "pushed", lambda _root: None)
    code = migrate_upgrade.upgrade(root)
    return code, capsys.readouterr()


@pytest.mark.parametrize("status", WAYS)
def test_a_repository_at_0_47_0_is_upgraded_with_a_batch_open(status, monkeypatch, capsys):
    root = shop("0.47.0", (7, status))
    code, said = upgraded_to("0.48.0", root, monkeypatch, capsys)
    assert code == 0, said.err
    assert (root / ".shop/plugin-version").read_text() == "0.48.0\n"
