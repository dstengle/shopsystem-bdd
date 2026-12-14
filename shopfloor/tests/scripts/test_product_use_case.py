"""product_use_case (i1545, decision 0208): a change of the product is read, asked of the aggregate and kept in one
place, a refused one keeping nothing; and the aggregate's modules reach no module that keeps the product,
directly or through what they import (i1605), as no command that changes it does but through the use case."""
import ast
import subprocess

import product_layer
import product_store
import product_use_case
import pytest
from plumbing import plugin_home
from plumbing.shop_refused import Refused


def _git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repo(tmp_path):
    _git(tmp_path, "init", "-q", "-b", "main")
    _git(tmp_path, "config", "user.name", "t")
    _git(tmp_path, "config", "user.email", "t@example.org")
    product_store.kept(tmp_path, {**product_store.empty(), "id": "example.org/notes"}, "fixture")
    return tmp_path


def test_a_change_is_kept_with_its_message(repo):
    product_use_case.change(repo, "declared", product_layer.declare_actor, "the writer")
    assert product_store.read(repo)["actors"] == ["the writer"]
    assert _git(repo, "log", "-1", "--format=%s").strip() == "declared"


def test_a_refused_change_keeps_nothing(repo):
    head = _git(repo, "rev-parse", "HEAD")
    with pytest.raises(Refused):
        product_use_case.change(repo, "declared", product_layer.declare_actor, "writer")
    assert product_store.read(repo)["actors"] == []
    assert _git(repo, "rev-parse", "HEAD") == head


AGGREGATE = ["product_layer", "product_drop", "product_map", "product_assign"]


def _imported(name, loading=False):
    """The modules the plugin's script `name` imports, anywhere in it, or only as it is loaded (`loading`)."""
    tree = ast.parse(plugin_home.script(name.replace(".", "/") + ".py").read_text(encoding="utf-8"))
    nodes = tree.body if loading else list(ast.walk(tree))
    found = {a.name for n in nodes if isinstance(n, ast.Import) for a in n.names}
    for n in nodes:
        if isinstance(n, ast.ImportFrom):
            found |= {n.module} | {"%s.%s" % (n.module, a.name) for a in n.names}
    return found


def _reached(name):
    """Every module `name` imports, directly or through the plugin's scripts it imports: anywhere in a module of the
    aggregate, and in any other as it is loaded, as what its functions import is not run for the aggregate."""
    seen, todo = set(), [name]
    while todo:
        module = todo.pop()
        for found in _imported(module, loading=module not in AGGREGATE) - seen:
            seen.add(found)
            if plugin_home.script(found.replace(".", "/") + ".py").is_file():
                todo.append(found)
    return seen


@pytest.mark.parametrize("name", AGGREGATE)
def test_the_aggregate_reaches_no_store_and_no_use_case(name):
    assert not _reached(name) & {"product_store", "product_use_case", "product_cli", "product_drop_cli",
                                 "product_assign_cli"}


@pytest.mark.parametrize("name", ["product_cli", "product_drop_cli", "product_assign_cli"])
def test_a_command_changes_the_product_through_the_use_case_alone(name):
    found = _imported(name)
    assert "product_use_case" in found and "product_store" not in found
