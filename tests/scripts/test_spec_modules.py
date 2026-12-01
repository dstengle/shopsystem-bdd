"""spec_modules (b931): the modules folder is spec/modules/, or spec/model/ where only the old folder is there, and no
other Python file of scripts/ names either folder, but the upgrade steps for a release before 0.47.0."""
import re
from pathlib import Path

import pytest
import spec_held
import spec_modules

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
# the upgrade steps that write or read the folder as it was before 0.47.0
BEFORE = {"upgrades/migrate_upgrade_domain.py", "upgrades/migrate_upgrade_domain_scaffold.py",
          "upgrades/migrate_upgrade_modules.py"}
SPELLED = re.compile(r"""spec/mod(?:el|ules)\b|join\([^)]*\bspec["']?,\s*["']mod(?:el|ules)["']"""
                     r"""|/\s*["']mod(?:el|ules)["']""")


@pytest.mark.parametrize("folders, held", [((), "spec/modules"), (("modules",), "spec/modules"),
                                           (("model",), "spec/model"), (("model", "modules"), "spec/modules")])
def test_the_old_folder_is_read_only_where_it_is_the_only_one(tmp_path, folders, held):
    for name in folders:
        (tmp_path / "spec" / name).mkdir(parents=True)
    assert spec_modules.rel_folder(tmp_path) == held
    assert spec_modules.exists(tmp_path) == bool(folders)
    assert spec_modules.rel(tmp_path, "cart") == held + "/cart.md"
    assert spec_modules.path(tmp_path, "cart") == tmp_path / held / "cart.md"


def test_the_files_are_the_folders_model_files(tmp_path):
    for name in ("modules", "model"):
        (tmp_path / "spec" / name).mkdir(parents=True)
        (tmp_path / "spec" / name / (name + ".md")).write_text("x\n")
    (tmp_path / "spec/modules/.gitkeep").write_text("")
    assert spec_modules.files(tmp_path) == [tmp_path / "spec/modules/modules.md"]


def test_the_held_state_changes_with_the_move(tmp_path):
    (tmp_path / "spec/model").mkdir(parents=True)
    (tmp_path / "spec/model/cart.md").write_text("x\n")
    before = spec_held.state(tmp_path)
    (tmp_path / "spec/model").rename(tmp_path / "spec/modules")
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
