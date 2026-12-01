"""migrate_upgrade_scratch (b927): the scratch copy an upgrade step reads a context of an earlier release through holds
its `spec/` in the forms the plugin reads, the rest of the top folder linked, and the context itself is not changed."""
import pytest
import spec_composition
import spec_modules
import spec_read
from upgrades import migrate_upgrade_scratch as scratch
from upgrades import module_field

OLD = module_field.OLD
INDEX = "---\nid: x\n---\n# C\n\n## Composition\n\n| %s | kind | capabilities |\n|---|---|---|\n| cart | core | shop |\n"
FILES = {"spec/index.md": INDEX % OLD,
         "spec/model/cart.md": "---\nid: model/x/cart\n%s: cart\nkind: core\n---\n\n```model\nservice carts\n```\n" % OLD,
         "spec/model/.gitkeep": "",
         "spec/vocabulary/cart.md": "---\nid: vocabulary/x/cart\n%s: cart\n---\n" % OLD,
         "spec/vocabulary/shared.md": "---\nid: vocabulary/x/shared\n---\n",
         "spec/capabilities/shop.md": "---\nid: c/shop\ngroup: service\n%s: cart\n---\n\n## Behaviour\n" % OLD,
         "spec/capabilities/cart.md": "---\nid: c/cart\ngroup: service\n---\n\n## Behaviour\n",
         "spec/capabilities/loose.md": "---\nid: c/loose\ngroup: service\n---\n\n## Behaviour\n",
         ".shop/modules.toml": "[cart]\nfiles = []\n", "README.md": "read\n"}


@pytest.fixture
def context(tmp_path):
    for rel, text in FILES.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    return tmp_path


def held(root):
    return {p.relative_to(root).as_posix(): p.read_text() for p in root.rglob("*") if p.is_file()}


def test_each_file_is_in_the_form_the_plugin_reads_and_the_context_is_as_it_was(context):
    before = held(context)
    with scratch.laid(context) as copy:
        assert not (copy / spec_modules.OLD).exists()
        assert [p.name for p in spec_modules.files(copy)] == ["cart.md"]
        assert spec_modules.path(copy, "cart").read_text().startswith(
            "---\nid: module/x/cart\nkind: module\nimports: []\n---\n")
        assert "\nmodule: cart\n" in (copy / "spec/vocabulary/cart.md").read_text()
        assert (copy / "spec/vocabulary/shared.md").read_text() == FILES["spec/vocabulary/shared.md"]
        capabilities = copy / "spec/capabilities"
        assert "\nmodule: cart\nspecifies: service carts\n" in (capabilities / "shop.md").read_text()
        assert spec_read.module_of(copy, capabilities / "cart.md") == "cart"      # its own name's model file
        assert (capabilities / "loose.md").read_text() == FILES["spec/capabilities/loose.md"]
        assert "| module | kind | capabilities |" in (copy / "spec/index.md").read_text()
        assert (copy / ".shop").is_symlink() and (copy / "README.md").read_text() == "read\n"
    assert held(context) == before


def test_a_steps_texts_are_laid_before_the_forms(context):
    text = FILES["spec/capabilities/loose.md"].replace("group: service\n", "group: service\n%s: cart\n" % OLD)
    with scratch.laid(context, {"spec/capabilities/loose.md": text, "README.md": "not laid\n"}) as copy:
        assert spec_read.module_of(copy, copy / "spec/capabilities/loose.md") == "cart"
        assert (copy / "README.md").read_text() == "read\n"
    assert (context / "README.md").read_text() == "read\n"


def test_a_file_of_the_modules_folder_is_kept_beside_the_old_one(context):
    (context / "spec/modules").mkdir()
    (context / "spec/modules/cart.md").write_text("---\nid: module/x/cart\nkind: port\nimports: []\n---\n")
    (context / "spec/model/stock.md").write_text("---\nid: model/x/stock\n---\n")
    with scratch.laid(context) as copy:
        assert [p.name for p in spec_modules.files(copy)] == ["cart.md", "stock.md"]
        assert "kind: port" in spec_modules.path(copy, "cart").read_text()


def test_a_composition_row_of_the_old_header_names_no_module(context):
    with scratch.laid(context) as copy:
        assert "kind" not in spec_composition._given((copy / "spec/index.md").read_text())[1].values()


def test_a_context_with_no_spec_folder(tmp_path):
    with scratch.laid(tmp_path) as copy:
        assert spec_modules.files(copy) == []
