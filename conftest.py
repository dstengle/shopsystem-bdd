"""The plugin's own pytest plugin, scripts/work_items.py, is loaded here as a batch's tests load it: a scenario of an
`unbuilt:` requirement is a strict xfail.

The ceiling (design-r3 §7): each test whose setup, call and teardown together take longer than
`$SHOPSYSTEM_TEST_CEILING` seconds (10 by default) is listed at the end of the run, slowest first. Under xdist the
reports reach the controller, which sums them. It reports and does not fail.

The `live_logic` tests are one xdist group (`--dist loadgroup` in pytest.ini), so one worker solves the live spec."""
import os
import pathlib
import sys
import types

import pytest


def plugin(context):
    """The plugin's folder of the context folder `context`: `context` itself when it holds the plugin's manifest and
    its grammar (the layout before decision 0170), else its plugin/ folder."""
    if (context / ".claude-plugin" / "plugin.json").is_file() and (context / "grammar").is_dir():
        return context
    return context / "plugin"


# Where the suite finds the plugin it tests (decision 0170, b1062), found here alone and importable as `plugin_found`:
# the context folder this file is in (`CONTEXT`), its plugin (`PLUGIN`), the plugin's scripts (`SCRIPTS`) and the
# context's own code map (`CODE_MAP`; not a part of the plugin, where it lands in 0170's layout is b1020's). Every
# other part of the plugin a test reads is plumbing/plugin_home's, and every folder of the context its layout's.
plugin_found = types.ModuleType("plugin_found", "Where the suite finds the plugin it tests (the root conftest.py).")
plugin_found.plugin = plugin
plugin_found.CONTEXT = pathlib.Path(__file__).resolve().parent
plugin_found.PLUGIN = plugin(plugin_found.CONTEXT)
plugin_found.SCRIPTS = plugin_found.PLUGIN / "scripts"
plugin_found.CODE_MAP = plugin_found.CONTEXT / "docs" / "reference" / "code-map.md"
sys.modules["plugin_found"] = plugin_found
SCRIPTS = str(plugin_found.SCRIPTS)
# This checkout's scripts come first: `work batch done` runs the suite with the plugin's own scripts directory on
# PYTHONPATH (for `-p work_items`), and a module the tests import in-process must be the worktree's, not the plugin's.
# The plugin is loaded by `-p work_items` before this file runs, so `work_items` imports the spec modules only at
# collection, after this file has put the tree's scripts first (b198).
if SCRIPTS in sys.path:
    sys.path.remove(SCRIPTS)
sys.path.insert(0, SCRIPTS)
# A plugin's `work_items` of an earlier version imports plumbing at load, before this file runs: its cached package
# is dropped, so the tests import the tree's plumbing.
for _name in [n for n in sys.modules if n == "plumbing" or n.startswith("plumbing.")]:
    if not (getattr(sys.modules[_name], "__file__", None) or "").startswith(SCRIPTS):
        del sys.modules[_name]

pytest_plugins = ["work_items"]
_durations = {}


def _quiet_git():
    """No background maintenance in the suite's repositories (plan 5 review, S6): every git a test runs, `work`'s
    included, inherits `maintenance.auto=false` and `gc.auto=0`, added after any `GIT_CONFIG_*` already set."""
    count = int(os.environ.get("GIT_CONFIG_COUNT", "0") or 0)
    for key, value in (("maintenance.auto", "false"), ("gc.auto", "0")):
        os.environ["GIT_CONFIG_KEY_%d" % count], os.environ["GIT_CONFIG_VALUE_%d" % count] = key, value
        count += 1
    os.environ["GIT_CONFIG_COUNT"] = str(count)


if "maintenance.auto" not in {v for k, v in os.environ.items() if k.startswith("GIT_CONFIG_KEY_")}:
    _quiet_git()


def _ceiling():
    return float(os.environ.get("SHOPSYSTEM_TEST_CEILING", "10"))


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items):
    """Every `live_logic` test is one xdist group: the live spec is solved once a run, on one worker (plan-r3 S12).
    First, so that xdist's own hook reads the group."""
    for item in items:
        if item.get_closest_marker("live_logic"):
            item.add_marker(pytest.mark.xdist_group("live_logic"))


def pytest_runtest_logreport(report):
    _durations[report.nodeid] = _durations.get(report.nodeid, 0.0) + report.duration


def pytest_terminal_summary(terminalreporter):
    ceiling = _ceiling()
    over = sorted(((s, n) for n, s in _durations.items() if s > ceiling), key=lambda sn: (-sn[0], sn[1]))
    if over:
        terminalreporter.write_line("tests over the %g s ceiling:" % ceiling)
        for seconds, nodeid in over:
            terminalreporter.write_line("%.2f %s" % (seconds, nodeid))
