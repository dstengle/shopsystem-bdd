"""The scenario conftest finds the plugin cached under its name shopfloor (decision 0171) as under shopsystem-bdd
(b1075): plain pytest in a context `migrate init` founded loads `work_items` from the plugin cache's folder
plugins/cache/<market>/shopfloor/<version>/scripts, and `migrate upgrade` rewrites a conftest of the earlier form,
whose glob names only shopsystem-bdd, to the form that names both."""
import json
import subprocess

import plugin_found
import shop_run
import test_migrate_init_pytest as founded
from plumbing import layout, plugin_home
from upgrades import migrate_init, migrate_upgrade_conftest

PLUGIN = plugin_found.PLUGIN
CONFTEST = migrate_init.CONFTEST     # the scenario conftest, its path from plumbing/layout
EARLIER = migrate_init.CONFTEST_TEXT.replace(
    '        places += sorted((home / "plugins" / "cache").glob("*/shopfloor/%s/scripts" % version))\n', "")


def cached(tmp_path, name):
    """The plugin's folder of its release in a fake plugin cache, under the plugin's name `name`; the config dir."""
    version = json.loads(plugin_home.MANIFEST.read_text())["version"]
    cache = tmp_path / "claude" / "plugins" / "cache" / name / name
    cache.mkdir(parents=True)
    (cache / version).symlink_to(PLUGIN)
    return str(tmp_path / "claude")


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True).stdout


def test_the_founded_conftest_globs_both_names():
    assert "*/shopfloor/%s/scripts" in migrate_init.CONFTEST_TEXT
    assert "*/shopsystem-bdd/%s/scripts" in migrate_init.CONFTEST_TEXT
    assert EARLIER != migrate_init.CONFTEST_TEXT and "*/shopfloor/" not in EARLIER
    assert EARLIER == migrate_upgrade_conftest.EARLIER     # the upgrade's verbatim copy of the earlier form


def test_plain_pytest_finds_the_plugin_cached_under_shopfloor(tmp_path):
    root = founded.context(tmp_path)
    founded.assert_marked(founded.plain_pytest(root, CLAUDE_CONFIG_DIR=cached(tmp_path, "shopfloor")))


def test_plain_pytest_still_finds_the_plugin_cached_under_shopsystem_bdd(tmp_path):
    root = founded.context(tmp_path)
    founded.assert_marked(founded.plain_pytest(root, CLAUDE_CONFIG_DIR=cached(tmp_path, "shopsystem-bdd")))


def test_an_upgrade_rewrites_a_conftest_of_the_earlier_form(tmp_path):
    root = founded.context(tmp_path)
    (root / CONFTEST).write_text(EARLIER)
    layout.located(root).plugin_version.write_text("0.48.0\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "a context of 0.48.0, its conftest of the earlier form")
    config = cached(tmp_path, "shopfloor")
    assert founded.plain_pytest(root, CLAUDE_CONFIG_DIR=config).returncode != 0    # the earlier form misses it
    done = shop_run.run("migrate", "upgrade", cwd=root)
    assert done.returncode == 0, done.stdout + done.stderr
    assert (root / CONFTEST).read_text() == migrate_init.CONFTEST_TEXT
    assert CONFTEST in git(root, "show", "--name-only", "--format=", "HEAD").split()
    assert git(root, "status", "--porcelain") == ""
    founded.assert_marked(founded.plain_pytest(root, CLAUDE_CONFIG_DIR=config))
