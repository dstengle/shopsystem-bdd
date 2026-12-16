"""spec_term_drift: the vocabulary's drift from the rest of the spec (checking r227-r230, i1682, i1699): an object
a noun, a proper noun or an imported pack's noun names, and one nothing names; a location definition, the id forms
a definition names, and a term's entry written again after the design-decision that revises it, which no longer
predates it."""
import shutil
import subprocess

import pytest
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


def with_objects(root, *names):
    """The notes module with an object of each name added."""
    import spec_modules
    model = next(p for p in spec_modules.files(root) if p.stem == "notes")
    added = "".join("object %s\n  attributes: name (text)\n\n" % n for n in names)
    model.write_text(model.read_text().replace("```model\n", "```model\n" + added, 1))


def test_an_object_no_noun_proper_noun_or_pack_noun_names_is_unnamed(ctx):
    with_objects(ctx, "shelf")
    assert codes(ctx, spec_term_drift.UNNAMED) == ["shelf"]


def test_an_object_a_proper_noun_or_an_imported_packs_noun_names_is_not_unnamed(ctx):
    with_objects(ctx, "shelf", "artifact")         # artifact: a noun of the request pack the fixture imports
    assert {"shelf", "artifact"} <= set(spec_term_drift.domain_model.load(ctx).objects)
    vocabulary = layout.located(ctx).vocabulary / "notes.md"
    vocabulary.write_text(vocabulary.read_text().rstrip("\n") + "\n- **the shelf** (proper noun) → object shelf.\n")
    assert codes(ctx, spec_term_drift.UNNAMED) == []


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
