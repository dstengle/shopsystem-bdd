"""The plugin may be a folder beside the context's tests (decision 0170, b1062): in a copy whose plugin is its plugin/
folder beside tests/, spec/ and .shop/, plugin_home finds every part of the plugin there, the docs test reads its
pages there, `features`' registry loads the copy's own step vocabulary and `migrate upgrade` reads the plugin's
version there; and no test reaches a part of the plugin from its own path."""
import ast
import os
import shutil
import subprocess
import sys

import plugin_found
from plumbing import layout

# the parts of the plugin, each a folder or file of its home
PARTS = ("scripts", "grammar", "docs", "skills", "agents", "hooks", "graphs", ".claude-plugin", "CHANGELOG.md",
         "README.md", "LICENSE", "THIRD_PARTY_NOTICES.md")
OWN = ("tests", "spec", "features")      # the context's own, beside the plugin
CONFTEST = "conftest.py"     # the root conftest, where the suite finds the plugin
IGNORED = shutil.ignore_patterns("__pycache__", ".pytest_cache")

UNDER_COPY = r'''
import importlib.machinery, importlib.util, json, sys
from pathlib import Path

copy = Path(sys.argv[1])
plugin, tests = copy.joinpath(sys.argv[2]), copy.joinpath(sys.argv[3])
sys.path.insert(0, str(tests))
found = importlib.util.spec_from_file_location("copy_conftest", copy.joinpath(sys.argv[5]))
found.loader.exec_module(importlib.util.module_from_spec(found))
import plugin_found
assert plugin_found.PLUGIN == plugin, plugin_found.PLUGIN
from plumbing import plugin_home
assert plugin_home.HOME == plugin, plugin_home.HOME
for part in (plugin_home.SCRIPTS, plugin_home.GRAMMAR, plugin_home.DOCS, plugin_home.SKILLS, plugin_home.AGENTS,
             plugin_home.HOOKS, plugin_home.GRAPHS, plugin_home.MANIFEST, plugin_home.CHANGELOG, plugin_home.README):
    assert part.exists() and plugin in part.parents, part
sys.path.insert(0, str(tests.joinpath(sys.argv[4])))
import docs_testing
pages = docs_testing.pages()
assert docs_testing.DOCS == plugin_home.DOCS, docs_testing.DOCS
assert pages["README.md"] == plugin_home.README.read_text(encoding="utf-8")
assert any(name.startswith("docs/") for name in pages), sorted(pages)
loader = importlib.machinery.SourceFileLoader("features", str(plugin_home.script("features")))
features = importlib.util.module_from_spec(importlib.util.spec_from_loader("features", loader))
loader.exec_module(features)
vocab = features.registry(str(copy))
assert Path(vocab.__file__).resolve().parent.parent == tests, vocab.__file__
from upgrades import migrate_upgrade
assert migrate_upgrade.plugin_version() == json.loads(plugin_home.MANIFEST.read_text())["version"]
print("found beside")
'''


def beside(tmp_path):
    """A copy of this context whose plugin is its plugin/ folder: the scripts, the tests and the root conftest copied
    (each finds itself by its own path), every other part of the plugin and the spec and features linked, and an
    empty .shop/."""
    copy = tmp_path.resolve() / "shopfloor"
    plugin = copy / "plugin"
    plugin.mkdir(parents=True)
    for name in PARTS:
        if name == PARTS[0]:
            shutil.copytree(plugin_found.PLUGIN / name, plugin / name, ignore=IGNORED)
        else:
            (plugin / name).symlink_to(plugin_found.PLUGIN / name)
    for name in OWN:
        if name == OWN[0]:
            shutil.copytree(plugin_found.CONTEXT / name, copy / name, ignore=IGNORED)
        else:
            (copy / name).symlink_to(plugin_found.CONTEXT / name)
    layout.default(copy).shop.mkdir()
    shutil.copy(plugin_found.CONTEXT / CONFTEST, copy / CONFTEST)
    return copy


def test_the_plugin_is_found_in_its_folder_beside_the_tests(tmp_path):
    copy = beside(tmp_path)
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "CLAUDE_PLUGIN_ROOT")}
    done = subprocess.run([sys.executable, "-c", UNDER_COPY, str(copy), "plugin", OWN[0], PARTS[0], CONFTEST], cwd=copy,
                          capture_output=True, text=True, env=env)
    assert done.returncode == 0 and "found beside" in done.stdout, done.stdout + done.stderr


def _call(node):
    return node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")


class Paths:
    """The path each expression of a test file stands for when it is built from the file's own path (`__file__`,
    `.resolve()`, `.parent`, `.parents[k]`, a joined text, and a name bound to one of them), else None."""

    def __init__(self, path, tree):
        self.here, self.names = path, {}
        for node in sorted((n for n in ast.walk(tree) if isinstance(n, ast.Assign)), key=lambda n: n.lineno):
            if len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                found = self.of(node.value)
                if found is not None:
                    self.names.setdefault(node.targets[0].id, found)

    def of(self, node):
        if isinstance(node, ast.Name):
            return self.names.get(node.id)
        if isinstance(node, ast.Call) and _call(node) == "Path" and len(node.args) == 1:
            return self.here if getattr(node.args[0], "id", "") == "__file__" else None
        if isinstance(node, ast.Call) and _call(node) in ("resolve", "absolute") and not node.args:
            return self.of(node.func.value)
        if isinstance(node, ast.Attribute) and node.attr == "parent":
            inner = self.of(node.value)
            return inner.parent if inner is not None else None
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Attribute) and node.value.attr == "parents":
            inner, at = self.of(node.value.value), node.slice
            if inner is not None and isinstance(at, ast.Constant) and isinstance(at.value, int):
                return inner.parents[at.value]
            return None
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant):
            inner = self.of(node.left)
            return inner / node.right.value if inner is not None and isinstance(node.right.value, str) else None
        return None


def _scripts_parent(node):
    return isinstance(node, ast.Attribute) and node.attr == "parent" and getattr(node.value, "id", "") == "SCRIPTS"


def plugin_parts_from_own_path(path, context):
    """[(line, the part)] of each part of the plugin the test file `path` joins to the context folder it finds
    from its own path, or to `SCRIPTS.parent`."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    paths = Paths(path, tree)
    return [(node.lineno, node.right.value) for node in ast.walk(tree)
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant)
            and isinstance(node.right.value, str) and node.right.value.split("/")[0] in PARTS
            and (paths.of(node.left) == context or _scripts_parent(node.left))]


def test_no_test_reaches_a_part_of_the_plugin_from_its_own_path():
    tests = plugin_found.CONTEXT / OWN[0]
    found = []
    for path in sorted(tests.rglob("*.py")):
        if "fixtures" in path.relative_to(tests).parts:
            continue
        found += ["%s:%d: %s" % (path.relative_to(tests), n, part)
                  for n, part in plugin_parts_from_own_path(path, plugin_found.CONTEXT)]
    assert not found, "\n".join(found)
