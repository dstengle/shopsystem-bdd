"""migrate_upgrade_adapters (b963, upgrades r58-r60): the 0.48.0 steps bring each tracked adapter spec to the file
forms of 0.46.0 and 0.47.0, its paths under adapters/<name>/, and leave everything else alone."""
import subprocess

import pytest
from plumbing import layout
from upgrades import migrate_upgrade
from upgrades import migrate_upgrade_adapters as step

INDEX = "---\nid: bounded-context/ex.org/acme/shop/adapter/%s\nkind: adapter\ntitle: X\n---\n"
STOCK = "---\nid: capability/ex.org/acme/shop/adapter/%s/stock\ntitle: Stock\nnarrator: x\ngroup: service\narea: stock\n---\n# Stock\n"
MODEL = "---\nid: model/ex.org/acme/shop/adapter/%s/stock\narea: stock\nkind: core\n---\n# The stock\n"


@pytest.fixture
def repo(tmp_path):
    def write(files, track=True):
        for rel, text in files.items():
            (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / rel).write_text(text)
        if track:
            subprocess.run(["git", "add", "-f", "."], cwd=tmp_path, check=True)
        return tmp_path
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    return write


def adapter(name, index=INDEX):
    at = "adapters/%s/" % name
    return {at + "spec/index.md": index % name, at + "spec/capabilities/stock.md": STOCK % name,
            at + "spec/model/stock.md": MODEL % name}


def run(root):
    """Each step planned from the tree the one before left, as migrate upgrade does; the notes."""
    notes = []
    for row in step.STEPS:
        changes = row[3].plan(root)
        assert not changes.failures + migrate_upgrade.move_failures(root, changes)
        migrate_upgrade.apply(root, changes)
        notes += changes.notes
    return notes


def test_the_steps_are_the_three_in_their_order_at_0_48_0():
    assert [row[0] for row in step.STEPS] == ["0.48.0"] * 3
    assert [row[1] for row in step.STEPS] == [
        "adapter specs: modules", "adapter specs: kinds", "adapter specs: the modules folder"]


def test_each_adapter_spec_is_brought_to_its_forms(repo):
    root = repo({**adapter("depot"), **adapter("till")})
    run(root)
    for name in ("depot", "till"):
        spec = root / "adapters" / name / "spec"
        capability = (spec / "capabilities/stock.md").read_text()
        assert "\nkind: capability\n" in capability and "\nmodule: stock\n" in capability and "area:" not in capability
        assert (spec / "modules/stock.md").read_text().startswith(
            "---\nid: module/ex.org/acme/shop/adapter/%s/stock\nkind: module\nimports: []\n" % name)
        assert not (spec / "model").exists()
        assert "\nkind: adapter\n" in (spec / "index.md").read_text()


def test_a_second_run_changes_nothing(repo):
    root = repo(adapter("depot"))
    run(root)
    for row in step.STEPS:
        changes = row[3].plan(root)
        assert (changes.moves, changes.texts, changes.notes) == ([], {}, [])


def test_the_notes_name_each_file_under_its_folder_and_nothing_never_edited(repo):
    at = "adapters/depot/"
    kept = {at + rel: "in spec/model/\n" for rel in ("provider/ex.org/a/b/1/contract.toml", "adr/0001-one.md")}
    root = repo({**adapter("depot"), **kept, at + "README.md": "x\nin spec/model/\n"})
    notes = run(root)
    assert notes == ["the modules folder: adapters/depot/README.md mentions spec/model/, for a session to reword: line 2"]
    assert {rel: (root / rel).read_text() for rel in kept} == kept


@pytest.mark.parametrize("index, track", [(INDEX.replace("kind: adapter", "kind: bounded-context"), True),
                                          (INDEX.replace("kind: adapter\n", ""), True), (INDEX, False)])
def test_what_is_no_tracked_adapter_spec_is_left_alone(repo, index, track):
    root = repo(adapter("depot", index), track)
    for row in step.STEPS:
        changes = row[3].plan(root)
        assert (changes.moves, changes.texts, changes.notes) == ([], {}, [])


def test_the_top_spec_is_left_alone(repo):
    files = {"spec/index.md": "---\nid: bounded-context/ex.org/acme/shop\ntitle: shop\n---\n",
             "spec/capabilities/stock.md": STOCK % "x", "spec/model/stock.md": MODEL % "x"}
    root = repo({**files, **adapter("depot")})
    run(root)
    assert {rel: (root / rel).read_text() for rel in files} == files


def test_an_adapter_spec_whose_layout_file_moves_its_spec_folder_is_brought_to_its_forms(repo):
    """An adapter spec is found by its own layout's index file, not at a fixed path (b1044)."""
    lay = layout.default()
    spec, folder = "/%s/" % lay.relative(lay.spec), lay.relative(lay.adapters / "depot") + "/"
    files = {rel.replace(spec, "/specs/"): text for rel, text in adapter("depot").items() if "/model/" not in rel}
    root = repo({**files, folder + layout.FILE: 'spec = "specs"\n'})
    assert step.folders(root) == [folder]
    run(root)
    assert "\nkind: capability\n" in (layout.located(root / folder).capabilities / "stock.md").read_text()
