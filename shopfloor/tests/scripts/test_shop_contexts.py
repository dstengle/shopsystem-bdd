"""shop_contexts: an id the shop's product id covers kept whatever its last part (b576, shop r1; review f1), an
id out of the context id form refused before one the product does not cover (shop r7, b650); with no product file kept, an id under another product kept (shop r1,
r6 applying only while the product of the shop has an id: b666, review f1)."""
import subprocess
import tomllib

import product_store
import pytest
import shop_contexts
from plumbing import layout, shop_layout
from plumbing.shop_refused import Refused

INDEX = "---\nid: bounded-context/example.org/home/home\nkind: bounded-context\nlanguage: codified-2\n---\n\n# home\n"


def _git(repo, *args):
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


def _repo(tmp_path):
    repo = tmp_path / "repo"
    (repo / "spec").mkdir(parents=True)
    (repo / "spec" / "index.md").write_text(INDEX)
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "t")
    _git(repo, "config", "user.email", "t@example.org")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture")
    return repo


def test_with_no_product_file_an_id_under_another_product_is_kept(tmp_path, capsys):
    repo = _repo(tmp_path)
    ident = "bounded-context/elsewhere.org/away/notes"
    assert shop_contexts.keep(repo, ident) == 0
    assert capsys.readouterr().out == "kept %s\n" % ident
    assert tomllib.loads((repo / shop_contexts.rel(repo)).read_text())["contexts"] == [ident]


def test_an_id_the_product_id_covers_is_kept_whatever_its_last_part(tmp_path, capsys):
    repo = tmp_path / "repo"
    (repo / "spec").mkdir(parents=True)
    (repo / "spec" / "index.md").write_text(INDEX)
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "t")
    _git(repo, "config", "user.email", "t@example.org")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture")
    ident = "bounded-context/example.org/home/A.b_C"
    assert shop_contexts.keep(repo, ident) == 0
    assert capsys.readouterr().out == "kept %s\n" % ident
    kept = tomllib.loads((repo / shop_contexts.rel(repo)).read_text())["contexts"]
    assert kept == [ident]
    assert _git(repo, "status", "--porcelain") == ""


def test_an_id_the_product_does_not_cover_is_refused_with_the_declared_reason(tmp_path):
    repo = _repo(tmp_path)
    (repo / ".shop" / "product").mkdir(parents=True)
    product = {"id": "example.org/notes", "purpose": "notes", "actors": [], "jobs": {}}
    (repo / product_store.REL).write_text(product_store.render(product))
    ident = "bounded-context/example.org/home/away"
    with pytest.raises(Refused) as refused:
        shop_contexts.keep(repo, ident)
    assert refused.value.reason == "id outside the product"
    assert "example.org/notes" in str(refused.value) and "product id" not in str(refused.value)


@pytest.mark.parametrize("declared", [False, True])
def test_an_id_out_of_the_context_id_form_is_refused_naming_it_and_nothing_is_kept(tmp_path, declared):
    repo = _repo(tmp_path)
    if declared:
        (repo / ".shop" / "product").mkdir(parents=True)
        product = {"id": "example.org/notes", "purpose": "notes", "actors": [], "jobs": {}}
        (repo / product_store.REL).write_text(product_store.render(product))
    with pytest.raises(Refused) as refused:
        shop_contexts.keep(repo, "nonsense id")
    assert refused.value.reason == "id not in the context id form"
    assert "nonsense id" in str(refused.value)
    assert not (repo / shop_contexts.rel(repo)).exists()


def test_a_refused_id_out_of_the_context_id_form_is_named_by_its_value_once(tmp_path):
    with pytest.raises(Refused) as refused:
        shop_contexts.keep(_repo(tmp_path), "nonsense id")
    assert refused.value.names == ["id:nonsense id"]
    assert str(refused.value).startswith("nonsense id is not of the context id form")


def test_an_id_kept_already_in_one_project_folder_is_kept_in_another_one_given(tmp_path, capsys):
    """shop r29 (review f2): with a project folder the service keeps the context there; no line refuses an id kept
    already whose shop file holds another project folder."""
    repo = _repo(tmp_path)
    ident = "bounded-context/example.org/home/notes"
    assert shop_contexts.keep(repo, ident, project="first") == 0
    assert shop_contexts.keep(repo, ident, project="second") == 0
    assert capsys.readouterr().out.splitlines()[-1] == "kept %s in second" % ident
    assert shop_layout.read(repo)["contexts"]["notes"] == "second"


def test_a_relative_context_folder_is_read_from_the_current_directory(tmp_path, monkeypatch, capsys):
    spec = tmp_path / "c" / layout.DEFAULT["spec"]
    spec.mkdir(parents=True)
    (spec / "index.md").write_text(INDEX)
    other = tmp_path / "c" / "sub" / "other"
    other.mkdir(parents=True)
    (other / "context.toml").write_text('spec = "s2"\n')
    monkeypatch.chdir(tmp_path / "c" / "sub")
    shop_contexts.paths(tmp_path / "c", "other")
    assert "spec: %s\n" % (other.resolve() / "s2") in capsys.readouterr().out
