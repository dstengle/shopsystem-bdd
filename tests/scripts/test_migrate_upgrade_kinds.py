"""migrate_upgrade_kinds (b928, upgrades r53): the 0.47.0 step writes the kind of each file that says none its file
form names, nothing else of it, and keeps what says one, a file with no frontmatter and every model file."""
import pytest
from upgrades import migrate_upgrade_kinds as step

KINDS = {"spec/index.md": "bounded-context", "spec/universal.md": "capability",
         "spec/capabilities/cart.md": "capability", "spec/vocabulary/cart.md": "vocabulary",
         "spec/vocabulary/shared.md": "vocabulary", "spec/decisions/0001-one.md": "design-decision"}


def _spec(root, head="id: x/ex.org/shop/y\ntitle: Y\n"):
    for rel in KINDS:
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text("---\n%s---\n\n# Y\n\nkind: in the body\n" % head)


def test_each_file_is_given_its_kind_after_its_id(tmp_path):
    _spec(tmp_path)
    texts = step.plan(tmp_path).texts
    assert texts == {rel: "---\nid: x/ex.org/shop/y\nkind: %s\ntitle: Y\n---\n\n# Y\n\nkind: in the body\n" % kind
                     for rel, kind in KINDS.items()}


def test_a_spec_in_its_form_is_kept(tmp_path):
    _spec(tmp_path)
    for rel, text in step.plan(tmp_path).texts.items():
        (tmp_path / rel).write_text(text)
    assert step.plan(tmp_path).texts == {}


def test_a_kind_the_form_does_not_name_is_replaced_in_its_place(tmp_path):
    _spec(tmp_path, "id: x\ntitle: Y\nkind: note\n")
    assert step.plan(tmp_path).texts["spec/capabilities/cart.md"].startswith("---\nid: x\ntitle: Y\nkind: capability\n---\n")


def test_an_adapter_spec_s_index_file_keeps_its_kind(tmp_path):
    _spec(tmp_path, "id: x\nkind: adapter\n")
    assert "spec/index.md" not in step.plan(tmp_path).texts


@pytest.mark.parametrize("rel, text", [
    ("adapters/stock-depot/spec/index.md", "---\nid: x\ntitle: X\n---\n"),
    ("spec/model/cart.md", "---\nid: module/ex.org/shop/cart\n---\n"),
    ("spec/decisions/index.md", "---\nid: x\n---\n"),
    ("spec/decisions/README.md", "---\nid: x\n---\n"),
    ("spec/capabilities/loose.md", "# No frontmatter\n"),
    ("spec/capabilities/open.md", "---\nid: x\n")])
def test_a_file_out_of_the_forms_is_left_alone(tmp_path, rel, text):
    (tmp_path / rel).parent.mkdir(parents=True)
    (tmp_path / rel).write_text(text)
    assert step.plan(tmp_path).texts == {}
