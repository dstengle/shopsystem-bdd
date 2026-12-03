"""The plugin installed alone, a copy of its folder with no context above it (b1020, decision 0170), run on this
context: its place is its own home, it finds the catalogues where this context's layout keeps its plugin (plugin/),
`spec rules --check` and `spec constructs --check` hold as the plugin in the context holds them, and a context that
keeps no catalogue's context has none to check."""
import os
import shutil
import subprocess
import sys

import plugin_found
import pytest
import shop_run
import toolchain
from plumbing import plugin_home

PARTS = ("scripts", "grammar", ".claude-plugin")       # what the copy runs here
IGNORED = shutil.ignore_patterns("__pycache__")
SCRIPTS = plugin_home.relative(plugin_home.SCRIPTS)     # the copy's scripts, from its home

UNDER_COPY = r'''
import sys
from pathlib import Path
from plumbing import plugin_home
copy, context = Path(sys.argv[1]), Path(sys.argv[2])
assert plugin_home.HOME == copy and plugin_home.PLACE == copy, (plugin_home.HOME, plugin_home.PLACE)
assert plugin_home.plugin_folder(context) == context / "plugin", plugin_home.plugin_folder(context)
assert plugin_home.in_tree(context, plugin_home.RULES) == context / "plugin" / "grammar" / "rules.md"
assert plugin_home.in_tree(context, plugin_home.SPEC_CORPUS) == context / "grammar" / "corpus" / "spec"
print("installed")
'''


@pytest.fixture(scope="module")
def installed(tmp_path_factory):
    copy = tmp_path_factory.mktemp("cache").resolve() / "shopsystem-bdd"
    for name in PARTS:
        shutil.copytree(plugin_home.HOME / name, copy / name, ignore=IGNORED)
    return copy


def environment(copy):
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    return dict(env, CLAUDE_PLUGIN_ROOT=str(copy))


def shop(copy, cwd, *args):
    """The copy's `shop` run in `cwd` with the copy as the plugin's root."""
    return shop_run.run(copy / SCRIPTS / "shop", *args, cwd=cwd, env=environment(copy), timeout=600)


def under_copy(copy):
    """UNDER_COPY run with the copy's scripts first on the path, in this context."""
    code = "import sys; sys.path.insert(0, sys.argv[3]); exec(sys.argv[4])"
    return subprocess.run([sys.executable, "-c", code, str(copy), str(plugin_found.CONTEXT), str(copy / SCRIPTS),
                           UNDER_COPY], cwd=plugin_found.CONTEXT, capture_output=True, text=True,
                          env=environment(copy), timeout=600)


def test_an_installed_copy_finds_the_catalogues_by_the_contexts_layout(installed):
    done = under_copy(installed)
    assert done.returncode == 0 and "installed" in done.stdout, done.stdout + done.stderr


@pytest.mark.parametrize("catalogue", ["rules", "constructs"])
def test_an_installed_copy_holds_the_catalogues_current(installed, catalogue):
    toolchain.require()
    done = shop(installed, plugin_found.CONTEXT, "spec", catalogue, "--check")
    assert done.returncode == 0 and "is current" in done.stdout, done.stdout + done.stderr


def test_a_context_that_keeps_no_catalogue_context_has_none_to_check(installed, tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    done = shop(installed, tmp_path, "spec", "constructs", "--check")
    assert done.returncode == 0 and "nothing to write or check" in done.stdout, done.stdout + done.stderr
