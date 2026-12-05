"""The scenario conftest of an upgrade (b423, upgrades#r36, #r37), planned on every upgrade from a release before the
plugin's, tied to no release so that it holds whatever release a context was founded at: a scenario conftest that is
still an old scenario conftest form (the text `migrate init` wrote before 0.41.0, which does not load `work_items`,
or the one it wrote from 0.41.0 to 0.50.0, which finds the plugin cached under shopsystem-bdd only, not under its name
shopfloor, b1075) rewritten to the scenario conftest form (migrate_init's `CONFTEST_TEXT`); one of neither form, edited by hand, left as
it is and named for a session to load `work_items` in by hand; one of the current form, or none, left alone."""
from upgrades.migrate_upgrade_ids import Changes

# the scenario conftest `migrate init` wrote before 0.41.0, verbatim (4ba23b38b~:scripts/migrate_init.py)
OLD = '''"""The generated features' scenarios: one `test_<capability>.py` a capability binds its feature's steps."""
'''

# the scenario conftest `migrate init` wrote from 0.41.0 to 0.50.0, verbatim (4ba23b38b:scripts/migrate_init.py): its
# glob names the plugin cache's folder shopsystem-bdd only (b1075)
EARLIER = '''"""The generated features' scenarios: one `test_<capability>.py` a capability binds its feature's steps.

The plugin's pytest plugin `work_items` is loaded here, so that a plain `python -m pytest` registers each @g<n> and
@r<n> tag as a mark and runs a scenario of an `unbuilt:` requirement as a strict expected failure. Its scripts are
found on the path (PYTHONPATH), else in `$CLAUDE_PLUGIN_ROOT`, else in the plugin cache's folder of the release
`.shop/plugin-version` names."""
import importlib.util
import os
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _scripts():
    """The plugin's scripts directory, or None when `work_items` is importable already."""
    if importlib.util.find_spec("work_items") is not None:
        return None
    root = os.environ.get("CLAUDE_PLUGIN_ROOT")
    places = [pathlib.Path(root) / "scripts"] if root else []
    release = ROOT / ".shop" / "plugin-version"
    if release.is_file():
        home = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
        version = release.read_text().strip()
        places += sorted((home / "plugins" / "cache").glob("*/shopsystem-bdd/%s/scripts" % version))
    for place in places:
        if (place / "work_items.py").is_file():
            return place
    raise pytest.UsageError("the plugin's pytest plugin work_items is not found: put the plugin's scripts on "
                            "PYTHONPATH or name the plugin in $CLAUDE_PLUGIN_ROOT")


def pytest_configure(config):
    if config.pluginmanager.has_plugin("work_items"):     # loaded already, as by -p work_items
        return
    scripts = _scripts()
    if scripts is not None:
        sys.path.append(str(scripts))
    config.pluginmanager.import_plugin("work_items")
'''
OLDS = (OLD, EARLIER)


def plan(root):
    # imported here: migrate_init imports migrate_upgrade, which imports this module
    from upgrades.migrate_init import CONFTEST, CONFTEST_TEXT
    changes = Changes()
    changes.notes = []
    path = root / CONFTEST
    if not path.is_file():
        return changes
    text = path.read_text()
    if text.strip() in {old.strip() for old in OLDS}:
        changes.texts[CONFTEST] = CONFTEST_TEXT
        changes.notes.append("%s: rewritten to the scenario conftest form, which loads work_items from the plugin "
                             "cached under shopfloor or shopsystem-bdd" % CONFTEST)
    elif text.strip() != CONFTEST_TEXT.strip():
        changes.notes.append(
            "%s: of neither an old scenario conftest form nor the scenario conftest form, left as it is: load "
            "work_items in it by hand (config.pluginmanager.import_plugin(\"work_items\") in pytest_configure)"
            % CONFTEST)
    return changes
