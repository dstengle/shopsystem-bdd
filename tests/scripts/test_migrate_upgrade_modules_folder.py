"""migrate_upgrade_modules_folder (b931, b964, upgrades r56 and r57): the 0.47.0 step moves every file of the
old modules folder, writes the new path in spec/index.md's prose and the contracts' comments, and names the other files that mention the old one."""
import subprocess

import pytest
from upgrades import migrate_upgrade, migrate_upgrade_adapters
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


@pytest.mark.parametrize("old, new", [
    ("The model is in `spec/model`.", "The model is in `spec/modules`."),
    ("It is in spec/model.", "It is in spec/modules."),
    ("See ../spec/model", "See ../spec/modules")])
def test_the_bare_path_in_the_index_file_is_written_anew(repo, old, new):
    head = "---\nid: x\n---\n"
    root = repo({"spec/model/cart.md": CART, "spec/index.md": head + old + "\n"})
    assert step.plan(root).texts == {"spec/index.md": head + new + "\n"}


@pytest.mark.parametrize("said", ["docs/x/spec/model", "https://ex.org/spec/model", "spec/models", "spec/model-x",
                                  "spec/model.md"])
def test_what_is_not_the_old_folder_stays_in_the_index_file(repo, said):
    root = repo({"spec/model/cart.md": CART, "spec/index.md": "---\ntitle: %s\n---\nIn %s\n" % (said, said)})
    assert step.plan(root).texts == {}


@pytest.mark.parametrize("said", ["spec/model/", "spec/model"])
def test_a_mention_held_only_in_the_index_files_frontmatter_is_written_anew(repo, said):
    text = "---\nid: bounded-context/ex.org/spec/model\ntitle: %s kept\n---\n\nIts prose.\n"
    root = repo({"spec/model/cart.md": CART, "spec/index.md": text % said})
    assert step.plan(root).texts == {"spec/index.md": text % said.replace("model", "modules")}


@pytest.mark.parametrize("rel, line", [
    ("spec/vocabulary/cart.md", "See [the cart](../model/cart.md#top)."), ("spec/universal.md", "See [it](./model)."),
    ("spec/a/b/c.md", "[it]: ../../model/ 'the model'"), ("docs/a.md", "[it](<../spec/x/../model/>)"),
    ("docs/b.md", '<a href="../spec/x/../model/cart.md">'), ("docs/c.md", "[it](../spec/x/../model/../index.md)")])
def test_a_file_with_a_relative_link_to_the_old_folder_is_named_unchanged(repo, rel, line):
    root = repo({"spec/model/cart.md": CART, rel: "x\n%s\n" % line})
    changes = step.plan(root)
    assert changes.texts == {}
    assert changes.notes == ["the modules folder: %s mentions spec/model/, for a session to reword: line 2" % rel]


@pytest.mark.parametrize("rel, line", [
    ("docs/a.md", "[it](model/cart.md)"), ("spec/vocabulary/cart.md", "[it](model/) and the plain ../model/"),
    ("spec/a.md", "[it](https://ex.org/model/) [it](/model/) [it](#model) [it](../../spec/models/)"),
    ("spec/universal.md", "[it](../model/cart.md)"), ("spec/model/stock.md", "[the cart](cart.md) [up](../index.md)")])
def test_a_link_to_another_folder_is_no_mention(repo, rel, line):
    root = repo({"spec/model/cart.md": CART, rel: line + "\n"})
    changes = step.plan(root)
    assert (changes.texts, changes.notes) == ({}, [])


def test_a_moved_file_that_links_through_the_old_folder_is_named_where_it_is_after_the_move(repo):
    root = repo({"spec/model/cart.md": CART + "[it](../model/stock.md)\n"})
    assert step.plan(root).notes == [
        "the modules folder: spec/modules/cart.md mentions spec/model/, for a session to reword: line 6"]


def test_the_relative_links_of_the_index_file_are_written_anew(repo):
    text = ("---\nid: x\n---\n[a](model/) [b](./model/cart.md#model 'model/') [c](../spec/x/../model)\n\n[d]: model/cart.md\n"
            "[e](vocabulary/model/) [f](https://ex.org/model/)\n")
    root = repo({"spec/model/cart.md": CART, "spec/index.md": text})
    changes = step.plan(root)
    assert changes.texts == {"spec/index.md": text.replace("](model/)", "](modules/)").replace("./model/", "./modules/")
                             .replace("../model)", "../modules)").replace(": model/", ": modules/")}
    assert changes.notes == ["the modules folder: spec/index.md: spec/model/ is written spec/modules/"]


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


ADAPTER = "---\nid: x\nkind: adapter\n---\n"
NAMED = "the modules folder: %s mentions spec/model/, for a session to reword: line 1"


@pytest.fixture
def depot(repo):
    """A repository with the old modules folder and a file of `adapters/depot/` for each of its paths given."""
    def write(files, index=ADAPTER):
        return repo({"spec/model/cart.md": CART, "adapters/depot/spec/index.md": index, "README.md": "in spec/model/\n",
                     **{"adapters/depot/" + rel: text for rel, text in files.items()}})
    return write


def test_an_adapter_spec_with_an_old_modules_folder_is_left_to_its_own_step(depot):
    said = {rel: "in spec/model/\n" for rel in ("README.md", "adr/0001-a.md", "provider/b/1/contract.toml",
                                                "spec/vocabulary/stock.md", "spec/adapters/cli.toml")}
    root = depot({**said, "spec/model/stock.md": "in spec/model/\n"}, ADAPTER + "Its spec/model/.\n")
    changes = step.plan(root)
    assert changes.notes == [NAMED % "README.md"]
    assert (changes.moves, changes.texts) == ([("spec/model/cart.md", "spec/modules/cart.md")], {})


def test_an_adapter_spec_is_named_once_over_the_whole_upgrade(depot):
    root = depot({"spec/model/stock.md": CART, "README.md": "in spec/model/\n", "adr/0001-a.md": "in spec/model/\n",
                  "provider/b/1/contract.toml": "# spec/model/\n"}, ADAPTER + "Its spec/model/.\n")
    notes = []
    for planned in [step, *(row[3] for row in migrate_upgrade_adapters.STEPS)]:
        changes = planned.plan(root)
        migrate_upgrade.apply(root, changes)
        notes += changes.notes
    assert notes == [NAMED % "README.md",
                     "the modules folder: adapters/depot/spec/index.md: spec/model/ is written spec/modules/",
                     NAMED % "adapters/depot/README.md"]


def test_an_adapter_spec_already_in_the_modules_folder_is_named_but_its_adr_and_provider(depot):
    root = depot({"spec/modules/stock.md": CART, "README.md": "in spec/model/\n", "adr/0001-a.md": "in spec/model/\n",
                  "provider/b/1/contract.toml": "# spec/model/\n"})
    assert step.plan(root).notes == [NAMED % "README.md", NAMED % "adapters/depot/README.md"]


def test_a_context_that_is_no_adapter_spec_is_named_but_its_adr_and_provider(depot):
    root = depot({"spec/model/stock.md": CART, "README.md": "in spec/model/\n", "adr/0001-a.md": "in spec/model/\n",
                  "provider/b/1/contract.toml": "# spec/model/\n"}, "---\nid: x\nkind: bounded-context\n---\n")
    assert step.plan(root).notes == [NAMED % "README.md", NAMED % "adapters/depot/README.md"]


def test_the_files_beside_an_adapter_spec_left_are_still_named(depot, repo):
    depot({"spec/model/stock.md": CART})
    root = repo({"adapters/till/README.md": "in spec/model/\n", "adapters/README.md": "in spec/model/\n",
                 "docs/adr/0001-a.md": "in spec/model/\n", "provider/a.md": "in spec/model/\n"})
    assert step.plan(root).notes == [NAMED % rel for rel in (
        "README.md", "adapters/README.md", "adapters/till/README.md", "docs/adr/0001-a.md", "provider/a.md")]


def test_a_module_file_already_in_both_folders_refuses_the_move(repo):
    root = repo({"spec/model/cart.md": CART, "spec/modules/cart.md": CART})
    assert migrate_upgrade.move_failures(root, step.plan(root)) == ["could not move spec/model/cart.md onto spec/modules/cart.md"]


def test_the_step_is_pending_after_the_kinds_step(repo, monkeypatch):
    root = repo({".shop/plugin-version": "0.46.1\n"})
    monkeypatch.setattr(migrate_upgrade, "plugin_version", lambda: "0.47.0")
    assert [s[1] for s in migrate_upgrade.pending(root)] == ["kinds", "the modules folder"]


def test_an_adapter_spec_whose_layout_file_moves_its_old_modules_folder_is_left_to_its_own_step(depot):
    """An adapter spec's old modules folder is read where its own layout file puts its spec folder (b1044)."""
    root = depot({"context.toml": 'spec = "specs"\n', "specs/index.md": ADAPTER, "specs/model/stock.md": "in spec/model/\n",
                  "README.md": "in spec/model/\n", "adr/0001-a.md": "in spec/model/\n"}, "---\nid: x\n---\n")
    assert step.plan(root).notes == [NAMED % "README.md"]
