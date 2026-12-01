"""migrate_upgrade_modules_folder (b931, upgrades r55): the 0.47.0 step moves every file of the old modules folder, writes
the new path in spec/index.md's prose and the contracts' comments, and names the other files that mention the old one."""
import subprocess

import pytest
from upgrades import migrate_upgrade
from upgrades import migrate_upgrade_modules_folder as step

CART = "---\nid: module/ex.org/shop/cart\nkind: module\nimports: []\n---\n"
INDEX = "---\nid: x\ntitle: spec/model/ kept\n---\n\nIts `spec/model/<module>.md`, not docs/x/spec/model/.\n"
TOML = ('# read with spec/model/, checked\nold = "a # spec/model/ b"   # in spec/model/\n'
        'long = """\n# spec/model/ in a text\n"""\n')


@pytest.fixture
def repo(tmp_path):
    def git(*args):
        return subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True, text=True).stdout

    def write(files):
        for rel, text in files.items():
            (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / rel).write_bytes(text if isinstance(text, bytes) else text.encode())
        git("add", "-f", ".")
        return tmp_path
    git("init", "-q")
    return write


def test_every_file_of_the_old_folder_moves(repo):
    root = repo({"spec/model/cart.md": CART, "spec/model/.gitkeep": ""})
    changes = step.plan(root)
    assert changes.moves == [("spec/model/.gitkeep", "spec/modules/.gitkeep"), ("spec/model/cart.md", "spec/modules/cart.md")]
    assert (changes.texts, changes.notes) == ({}, [])
    migrate_upgrade.apply(root, changes)
    assert not (root / "spec/model").exists()
    assert (root / "spec/modules/cart.md").read_text() == CART


def test_a_repository_with_no_old_folder_is_left_alone(repo):
    root = repo({"spec/index.md": INDEX, "README.md": "spec/model/\n", "spec/modules/cart.md": CART})
    changes = step.plan(root)
    assert (changes.moves, changes.texts, changes.notes) == ([], {}, [])


def test_the_index_files_prose_and_the_contracts_comments_say_the_new_folder(repo):
    root = repo({"spec/model/cart.md": CART, "spec/index.md": INDEX, "spec/adapters/cli.toml": TOML})
    changes = step.plan(root)
    assert changes.texts == {
        "spec/index.md": INDEX.replace("`spec/model/", "`spec/modules/"),
        "spec/adapters/cli.toml": TOML.replace("with spec/model/", "with spec/modules/").replace("in spec/model/\n",
                                                                                                "in spec/modules/\n")}
    assert "the modules folder: spec/index.md: spec/model/ is written spec/modules/" in changes.notes
    assert "the modules folder: spec/adapters/cli.toml: spec/model/ is written spec/modules/" in changes.notes
    # what is left of them is for a session
    assert "the modules folder: spec/index.md mentions spec/model/, for a session to reword: lines 3, 6" in changes.notes


def test_line_endings_are_kept(repo):
    text = INDEX.replace("\n", "\r\n")
    root = repo({"spec/model/cart.md": CART, "spec/index.md": text})
    assert step.plan(root).texts["spec/index.md"] == text.replace("`spec/model/", "`spec/modules/")


def test_the_other_files_that_mention_it_are_named_unchanged(repo):
    root = repo({"spec/model/cart.md": CART + "See spec/model/stock.md.\n", "README.md": "x\nin spec/model/cart.md.\n",
                 "tests/a.py": 'ROOT = "spec/model"\n', "spec/vocabulary/cart.md": "- a file `spec/model/<x>.md`\n",
                 "docs/b.md": "my-spec/model/ and spec/models/ and spec/model-x\n", "pic.bin": b"\0spec/model/"})
    changes = step.plan(root)
    assert changes.texts == {}
    assert changes.notes == [
        "the modules folder: %s mentions spec/model/, for a session to reword: line %d" % (rel, line)
        for rel, line in (("README.md", 2), ("spec/modules/cart.md", 6), ("spec/vocabulary/cart.md", 1), ("tests/a.py", 1))]


@pytest.mark.parametrize("rel", [".shop/backlog/b1.md", ".shop/records/r.md", "CHANGELOG.md", "spec/decisions/0001-a.md",
                                 "spec/capabilities/cart.md", "features/cart.feature"])
def test_what_is_never_edited_is_not_named(repo, rel):
    root = repo({"spec/model/cart.md": CART, rel: "in spec/model/\n"})
    changes = step.plan(root)
    assert (changes.texts, changes.notes) == ({}, [])


def test_a_module_file_already_in_both_folders_refuses_the_move(repo):
    root = repo({"spec/model/cart.md": CART, "spec/modules/cart.md": CART})
    assert migrate_upgrade.move_failures(root, step.plan(root)) == ["could not move spec/model/cart.md onto spec/modules/cart.md"]


def test_the_step_is_pending_after_the_kinds_step(repo, monkeypatch):
    root = repo({".shop/plugin-version": "0.46.1\n"})
    monkeypatch.setattr(migrate_upgrade, "plugin_version", lambda: "0.47.0")
    assert [s[1] for s in migrate_upgrade.pending(root)] == ["kinds", "the modules folder"]
