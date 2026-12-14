"""contract_form: the contract `spec prepare` prints, in the contract form (b547, checking r64-r66)."""
import shutil
import tomllib
from pathlib import Path

import contract_form
import pytest
import shop_run
import spec_modules
from plumbing import plugin_home

FIXTURE = Path(__file__).parent / "fixtures" / "domain-model"
SPEC = plugin_home.script("spec")


def _context(tmp_path):
    shutil.copytree(FIXTURE / "spec", tmp_path / "spec")
    path = tmp_path / "spec" / "modules" / "notes.md"
    path.write_text(path.read_text().replace("  operation file(note)\n", "  operation file(note)  idempotent by note\n")
                    .replace("raised by notes.add\n", "raised by notes.add; delivery: at least once\n"))
    return tmp_path


def test_the_contract_conforms_and_holds_requirements_and_properties(tmp_path):
    text = contract_form.render(_context(tmp_path), "1.0.0")
    assert contract_form.problems(text) == []
    data = tomllib.loads(text)
    assert (data["context"], data["version"]) == ("bounded-context/example.org/fixture/domain-model", "1.0.0")
    filed = data["operations"]["notes.file"]
    assert filed["properties"] == ["idempotent by note"] and filed["reasons"] == ["not a draft note"]
    assert any(r.startswith("notebook#r7: ") for r in filed["requirements"])
    assert data["events"]["a note is added"] == {"raised_by": "notes.add", "properties": ["delivery: at least once"]}
    assert data["objects"]["note"]["relations"] == ["carries → tag (many)"]


def test_a_relation_marked_derived_keeps_its_mark(tmp_path):
    root = _context(tmp_path)
    path = spec_modules.path(root, "notes")
    path.write_text(path.read_text().replace("carries → tag (many)", "carries → tag (many, derived)"))
    text = contract_form.render(root, "1.0.0")
    assert contract_form.problems(text) == []
    assert tomllib.loads(text)["objects"]["note"]["relations"] == ["carries → tag (many, derived)"]


def test_a_text_out_of_the_form_is_named():
    assert contract_form.problems('version = "1"\nextra = 1\n[operations."a.b"]\noutcomes = "done"\n') == [
        "the contract has no context", "the contract: extra is no key of the contract form",
        "operations.a.b: outcomes is not a list of strings"]
    assert contract_form.problems("not toml =")[0].startswith("the contract does not read as TOML")


ORDER = 'context = "c"\nversion = "1.0.0"\n[objects.order]\nrelations = ["holds → line (many)", "%s"]\n'


@pytest.mark.parametrize("relation", ["carries", "carries tag (many)", "carries →tag (many)", "→ tag (many)",
                                      "carries → (many)", "carries → tag", "carries → tag (many) more",
                                      "carries → tag | (many)", "carries → tag → box (many)"])
def test_a_relation_out_of_its_form_is_named_and_the_relations_left_out(relation):
    text = ORDER % relation
    assert contract_form.problems(text) == [
        "objects.order: relations: '%s' is not <phrase> → <object> (<cardinality>)" % relation]
    assert contract_form.readable(text)["objects"] == {"order": {}}


@pytest.mark.parametrize("relation", ["carries → tag (many)", "is carried by → kept note | tag (one, optional)",
                                      "carries → tag ()"])
def test_a_relation_in_its_form_is_read(relation):
    text = ORDER % relation
    assert contract_form.problems(text) == []
    assert contract_form.readable(text)["objects"]["order"]["relations"] == ["holds → line (many)", relation]


def test_spec_prepare_prints_it_and_writes_nothing(tmp_path):
    root = _context(tmp_path)
    before = sorted((p, p.read_bytes()) for p in root.rglob("*") if p.is_file())
    done = shop_run.run(SPEC, "--root", root, "prepare", "--contract", "2.1.0")
    assert done.returncode == 0, done.stderr
    assert tomllib.loads(done.stdout)["version"] == "2.1.0"
    assert sorted((p, p.read_bytes()) for p in root.rglob("*") if p.is_file()) == before
