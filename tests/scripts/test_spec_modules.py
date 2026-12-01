"""spec_modules (b931): the modules folder is spec/modules/, a spec/model/ that holds a model file is refused (b927), and no
other Python file of scripts/ names either folder, but the upgrade steps for a release before 0.47.0."""
import re
import subprocess
from pathlib import Path

import pytest
import spec_held
import spec_modules
from plumbing.frontmatter import module_of
from plumbing.shop_refused import Refused

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
# the upgrade steps that write or read the folder as it was before 0.47.0
SAID = ("%(top)sspec/model/ is the modules folder of a release before 0.47.0: run shop migrate "
        "upgrade; where no upgrade step is pending, or a model file is still there after it, move the file to "
        "%(top)sspec/modules/ by hand, merging it into a file of its name there (paths from the top folder)")
BEFORE = {"upgrades/migrate_upgrade_domain.py", "upgrades/migrate_upgrade_domain_scaffold.py",
          "upgrades/migrate_upgrade_modules.py"}
SPELLED = re.compile(r"""spec/mod(?:el|ules)\b|join\([^)]*\bspec["']?,\s*["']mod(?:el|ules)["']"""
                     r"""|/\s*["']mod(?:el|ules)["']""")


@pytest.mark.parametrize("folders", [(), ("modules",), ("model",), ("model", "modules")])
def test_the_modules_folder_is_the_one_folder(tmp_path, folders):
    """An old folder that holds no model file is none, there or not."""
    for name in folders:
        (tmp_path / "spec" / name).mkdir(parents=True)
        (tmp_path / "spec" / name / ".gitkeep").write_text("")
    assert spec_modules.rel_folder(tmp_path) == "spec/modules"
    assert spec_modules.exists(tmp_path) == ("modules" in folders)
    assert spec_modules.rel(tmp_path, "cart") == "spec/modules/cart.md"
    assert spec_modules.path(tmp_path, "cart") == tmp_path / "spec/modules/cart.md"


@pytest.mark.parametrize("read", [spec_modules.found, spec_modules.exists, spec_modules.rel_folder, spec_modules.folder,
                                  spec_modules.files, spec_held.state])
@pytest.mark.parametrize("beside", [False, True])
def test_an_old_folder_that_holds_a_model_file_is_refused(tmp_path, read, beside):
    (tmp_path / "spec/model").mkdir(parents=True)
    (tmp_path / "spec/model/cart.md").write_text("x\n")
    if beside:
        (tmp_path / "spec/modules").mkdir()
    with pytest.raises(Refused) as why:
        read(tmp_path)
    assert str(why.value) == SAID % {"top": ""}
    assert why.value.names == ["old modules folder:spec/model/"]


@pytest.mark.parametrize("root", ["", "adapters/shelf", "contexts/a/adapters/shelf"])
def test_the_folder_to_move_by_hand_is_named_from_the_top_folder(tmp_path, monkeypatch, root):
    """b994: whose folder it is, whatever folder the reader runs in and however it names the root."""
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    (tmp_path / root / "spec/model").mkdir(parents=True)
    (tmp_path / root / "spec/model/cart.md").write_text("x\n")
    (tmp_path / "link").symlink_to(tmp_path / root)
    monkeypatch.chdir(tmp_path / root)
    top = root + "/" if root else ""
    for given in (tmp_path / root, ".", "", tmp_path / "link"):
        with pytest.raises(Refused) as why:
            spec_modules.found(given)
        assert str(why.value) == SAID % {"top": top}
        assert why.value.names == ["old modules folder:%sspec/model/" % top]


def test_the_files_are_the_folders_model_files(tmp_path):
    (tmp_path / "spec/modules").mkdir(parents=True)
    (tmp_path / "spec/modules/modules.md").write_text("x\n")
    (tmp_path / "spec/modules/.gitkeep").write_text("")
    assert spec_modules.files(tmp_path) == [tmp_path / "spec/modules/modules.md"]


def test_the_held_state_changes_with_the_move(tmp_path):
    (tmp_path / "spec/kept").mkdir(parents=True)
    (tmp_path / "spec/kept/cart.md").write_text("x\n")
    before = spec_held.state(tmp_path)
    (tmp_path / "spec/kept").rename(tmp_path / "spec/modules")
    assert spec_held.state(tmp_path) != before


def test_no_other_script_names_the_folder():
    """Docstrings may name spec/modules/, as what a reader reads; no code does, and nothing names spec/model/."""
    found = []
    for path in sorted(SCRIPTS.rglob("*.py")):
        rel = path.relative_to(SCRIPTS).as_posix()
        if rel == "spec_modules.py" or rel in BEFORE:
            continue
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if any("spec/modules" not in m.group() for m in SPELLED.finditer(line)):
                found.append("%s:%d: %s" % (rel, n, line.strip()))
    assert not found, "\n".join(found)


def test_no_reader_outside_the_upgrade_steps_reads_the_old_field():
    """b927: only the upgrade steps read a file's module by its old field; an item's old word is the item readers' own."""
    found = [p.relative_to(SCRIPTS).as_posix() for p in sorted(SCRIPTS.rglob("*.py"))
             if p.parent.name != "upgrades" and "module_field" in p.read_text()]
    assert not found, found
    assert module_of({"area": "cart"}) == "" and module_of({"module": "cart"}) == "cart"
