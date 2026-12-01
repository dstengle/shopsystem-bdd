"""The upgrade steps load no contract registry (b961): spec/modules/upgrades.md does not import the registry module, and
the import-linter contract upgrades-apart sees only direct imports, so every module of upgrades/ is imported in a fresh
interpreter and what that loaded is read."""
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
LOADED = """
import importlib, pkgutil, sys
sys.path.insert(0, sys.argv[1])
import upgrades
for module in pkgutil.iter_modules(upgrades.__path__):
    importlib.import_module("upgrades." + module.name)
assert "upgrades.migrate_upgrade_kinds" in sys.modules
print(*sorted(name for name in sys.modules if name.startswith("contract_registry")))
"""


def test_importing_the_upgrade_steps_loads_no_contract_registry():
    done = subprocess.run([sys.executable, "-I", "-c", LOADED, str(SCRIPTS)], capture_output=True, text=True, timeout=120)
    assert done.returncode == 0, done.stderr
    assert done.stdout.split() == []
