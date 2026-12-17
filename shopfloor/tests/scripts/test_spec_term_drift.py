"""spec_term_drift: the vocabulary's drift from the rest of the spec (checking r226-r229, i1682): a location
definition, the id forms a definition names, and a term's entry written again after the design-decision that revises
it, which no longer predates it."""
import shutil
import subprocess

import domain_model
import pytest
import spec_modules
import spec_term_drift
from plumbing import layout, plugin_home

FIXTURE = layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model"
DECISION = "---\nid: design-decision/example.org/fixture/domain-model/notes\nkind: design-decision\nrevises: [note]\n---\n"


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


@pytest.fixture
def ctx(tmp_path):
    shutil.copytree(FIXTURE, tmp_path, dirs_exist_ok=True)
    git(tmp_path, "init", "-q", "-b", "main")
    for key, value in (("user.name", "someone"), ("user.email", "someone@example.com"), ("commit.gpgsign", "false")):
        git(tmp_path, "config", key, value)
    return tmp_path


def commit(root):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "c")


def codes(root, code):
    return [subject for c, subject, _ in spec_term_drift.problems(root) if c == code]


def test_a_definition_of_a_path_alone_is_a_location_one():
    assert spec_term_drift.located_only("A file under `spec/decisions/`.")
    assert spec_term_drift.located_only("Kept as one file, `.shop/backlog/i<n>.md`.")
    assert not spec_term_drift.located_only("A decision of the design, kept as one file under `spec/decisions/`.")
    assert not spec_term_drift.located_only("A short text a person keeps.")


def test_the_id_forms_of_a_definition():
    assert spec_term_drift.forms("kept as `.shop/backlog/i<n>.md`, named `i<n>` (an earlier one `b<n>`)") == ["i", "b"]
    assert spec_term_drift.forms("named `batch-<n>-review-<k>`") == ["batch-"]


def test_an_id_form_is_followed_by_a_file_name_or_a_text(ctx):
    lay = layout.located(ctx)
    lay.backlog.mkdir(parents=True)
    (lay.backlog / "i12.md").write_text("of the batch batch-3\n")
    assert spec_term_drift.followed(ctx, {"i", "batch-", "z"}) == {"i", "batch-"}


def test_the_fixture_has_no_drift(ctx):
    assert spec_term_drift.problems(ctx) == []


def test_an_object_a_proper_noun_or_a_pack_noun_names_is_not_unnamed(ctx):
    lay = layout.located(ctx)
    model = next(p for p in spec_modules.files(ctx) if p.stem == "notes")
    shelf = "object shelf\n  attributes: name (text)\n\n"
    model.write_text(model.read_text().replace("```model\n", "```model\n" + shelf, 1))
    assert codes(ctx, spec_term_drift.UNNAMED) == ["shelf"]
    vocabulary = lay.vocabulary / "notes.md"
    before = vocabulary.read_text()
    vocabulary.write_text(before.rstrip("\n") + "\n- **the shelf** (proper noun) → object shelf. Where notes rest.\n")
    assert codes(ctx, spec_term_drift.UNNAMED) == []
    vocabulary.write_text(before)
    assert list(spec_term_drift._unnamed(domain_model.load(ctx), [], {"shelf", "note", "tag"})) == []


def test_an_entry_written_again_after_the_decision_no_longer_predates_it(ctx):
    lay = layout.located(ctx)
    commit(ctx)
    lay.decisions.mkdir(parents=True)
    (lay.decisions / "0001-notes.md").write_text(DECISION)
    assert codes(ctx, spec_term_drift.UNREVISED) == ["note"]     # the decision not yet committed
    commit(ctx)
    assert codes(ctx, spec_term_drift.UNREVISED) == ["note"]
    vocabulary = lay.vocabulary / "notes.md"
    vocabulary.write_text(vocabulary.read_text().replace("A short text a person keeps.", "A short text kept."))
    assert codes(ctx, spec_term_drift.UNREVISED) == []           # being written again
    commit(ctx)
    assert codes(ctx, spec_term_drift.UNREVISED) == []
