"""The frontmatter check of `spec check` (b930, checking r177-r179): each file of a file form with frontmatter held to
the form's kinds, id type and required fields, and the files out of it."""
import model_forms
import model_frontmatter
import pytest
from backlog_testing import REPO
from plumbing.shop_refused import Refused

PATH = "ex.com/prod/ctx"
# of each form, a file of it and its frontmatter besides id: and kind:
FILES = {
    "item": (".shop/backlog/b1.md", {"status": "idea", "provenance": "own"}),
    "batch plan": (".shop/batches/1/plan.md", {"status": "open", "base": "main", "forked_from": "x", "branch": "b"}),
    "review record": (".shop/batches/1/review-1.md", {"batch": "b", "pull_request": "1", "head": "x", "range": "x",
                                                      "result": "passed"}),
    "defect": (".shop/batches/1/defect-1.md", {"batch": "b", "item": "b1", "date": "2026-12-01"}),
    "request": (".shop/requests/q1.md", {"asker": "other", "status": "open", "turn": "upstream"}),
    "quote": (".shop/quotes/1.md", {"session": "s", "message": "m", "date": "2026-12-01"}),
    "directive": (".shop/directives/1.md", {"status": "live", "date": "2026-12-01", "quote": "1"}),
    "design-decision": ("spec/decisions/0001-x.md", {"summary": "X.", "status": "accepted"}),
    "capability": ("spec/capabilities/thing.md", {"title": "Thing", "language": "codified-2"}),
    "universal conditions file": ("spec/universal.md", {"title": "Universal", "language": "codified-2"}),
    "domain model module": ("spec/modules/notes.md", {"imports": "[]"}),
    "vocabulary term": ("spec/vocabulary/notes.md", {}),
    "index file": ("spec/index.md", {"title": "ctx", "language": "codified-2"}),
}


def write(root, form, **changed):
    """The file of the form as the form has it, each frontmatter field of `changed` with that value, None leaving it
    out; its path."""
    rel, fields = FILES[form]
    kind = model_forms.kind_of(form)
    data = {"id": "%s/%s/x" % (model_forms.FRONTMATTER[form].kinds[kind], PATH), "kind": kind, **fields, **changed}
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\n%s---\n\n# X\n" % "".join("%s: %s\n" % (k, v) for k, v in data.items() if v is not None))
    return rel


def test_each_form_the_check_reads_has_a_file_here():
    assert set(FILES) == set(model_forms.FRONTMATTER) - set(model_frontmatter.RECORDS)


@pytest.mark.parametrize("form", sorted(FILES))
def test_a_file_of_its_form_is_no_problem(tmp_path, form):
    write(tmp_path, form)
    assert model_frontmatter.problems(tmp_path) == []


@pytest.mark.parametrize("form", sorted(FILES))
@pytest.mark.parametrize("kind", [None, "gadget"])
def test_no_kind_and_a_kind_the_form_does_not_name_are_each_named(tmp_path, form, kind):
    rel = write(tmp_path, form, kind=kind)
    found, = model_frontmatter.problems(tmp_path)
    assert found.startswith("%s: %s;" % (rel, "no kind:" if kind is None else "kind 'gadget'")), found
    assert "shop migrate upgrade" in found


@pytest.mark.parametrize("form", sorted(FILES))
@pytest.mark.parametrize("ident", [None, "gadget/%s/x" % PATH])
def test_no_id_and_an_id_of_another_type_are_each_named(tmp_path, form, ident):
    rel = write(tmp_path, form, id=ident)
    found, = model_frontmatter.problems(tmp_path)
    assert found.startswith("%s: %s;" % (rel, "no id:" if ident is None else "id %r" % ident)), found
    assert "shop migrate upgrade" in found


@pytest.mark.parametrize("form", sorted(FILES))
def test_an_id_of_its_type_with_no_slash_is_named(tmp_path, form):
    """An id that is its type alone names nothing: a type is the part before an id's first slash (b972)."""
    ident = model_forms.FRONTMATTER[form].kinds[model_forms.kind_of(form)]
    rel = write(tmp_path, form, id=ident)
    found, = model_frontmatter.problems(tmp_path)
    assert found.startswith("%s: id %r;" % (rel, ident)), found
    assert "shop migrate upgrade" in found


@pytest.mark.parametrize("form, field", [(form, field) for form in sorted(FILES) for field in FILES[form][1]])
def test_a_field_that_is_not_there_is_named_and_an_empty_one_is_not(tmp_path, form, field):
    rel = write(tmp_path, form, **{field: None})
    found, = model_frontmatter.problems(tmp_path)
    assert found.startswith("%s: no %s:;" % (rel, field)), found
    assert "shop migrate upgrade" not in found      # no upgrade writes a field (b972)
    write(tmp_path, form, **{field: ""})
    assert model_frontmatter.problems(tmp_path) == []


def test_a_port_is_of_the_model_files_form(tmp_path):
    write(tmp_path, "domain model module", kind="port")
    assert model_frontmatter.problems(tmp_path) == []


def test_a_model_file_of_the_old_modules_folder_is_refused(tmp_path):
    (tmp_path / "spec/model").mkdir(parents=True)
    (tmp_path / "spec/model/notes.md").write_text("---\nid: model/%s/notes\nkind: module\nimports: []\n---\n" % PATH)
    with pytest.raises(Refused, match="spec/model/ is the modules folder of a release before 0.47.0"):
        model_frontmatter.problems(tmp_path)


def test_a_decision_with_no_tier_is_the_warnings(tmp_path):
    assert "tier" not in FILES["design-decision"][1]
    write(tmp_path, "design-decision", status="superseded")
    assert model_frontmatter.problems(tmp_path) == []


def test_a_file_with_no_frontmatter_a_record_and_an_adapter_specs_index_are_out(tmp_path):
    for rel in ("spec/capabilities/thing.md", "spec/decisions/README.md", ".shop/backlog/b1.md"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text("# No frontmatter\n")
    record = tmp_path / ".shop/records/2026-12-01-x/plan-1.md"
    record.parent.mkdir(parents=True)
    record.write_text("---\nid: gadget/x\nkind: analysis\n---\n")
    write(tmp_path, "index file", kind="adapter", title=None)
    assert model_frontmatter.problems(tmp_path) == []


def test_no_file_of_this_repository_is_a_problem():
    assert model_frontmatter.problems(REPO) == []
