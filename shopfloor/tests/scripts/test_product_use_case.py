"""product_use_case (i1545, decision 0208): a change of the product is read, asked of the aggregate and kept in one
place, a refused one keeping nothing; and the aggregate's modules import no module that keeps the product."""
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


@pytest.mark.parametrize("name", ["product_layer", "product_drop", "product_map"])
def test_the_aggregate_imports_no_store_and_no_use_case(name):
    nodes = list(ast.walk(ast.parse(plugin_home.script(name + ".py").read_text(encoding="utf-8"))))
    found = {a.name for n in nodes if isinstance(n, ast.Import) for a in n.names}
    found |= {n.module for n in nodes if isinstance(n, ast.ImportFrom)}
    assert not found & {"product_store", "product_use_case", "product_cli", "product_drop_cli"}
