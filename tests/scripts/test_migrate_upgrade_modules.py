"""migrate_upgrade_modules (b920, upgrades r49): the 0.46.0 step writes each model file, vocabulary file and
capability of a module in its form, the Composition `| module | kind | capabilities |` and `.shop/modules.toml`'s
`files`, and keeps what is in its form already."""
from upgrades import migrate_upgrade_modules as step

INDEX = ("---\nid: bounded-context/ex.org/shop\n---\n\n# Shop\n\n## Composition\n\n| area | kind | capabilities |\n"
         "|---|---|---|\n| cart | core | checkout |\n| stock | port | shelf |\n")
LIVE = "\n# %s\n\n## Purpose\nIt.\n\n## Terms\n\n## Behaviour\n\n### [g1] G\n- [r1] A line.\n"


def _write(root, rel, text):
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text)


def _spec(root):
    _write(root, "spec/index.md", INDEX)
    _write(root, "spec/model/cart.md", "---\nid: model/ex.org/shop/cart\narea: cart\nkind: supporting\n---\n\n# Cart\n")
    _write(root, "spec/model/stock.md", "---\nid: model/ex.org/shop/stock\narea: stock\nkind: port\nimports: []\n---\n")
    _write(root, "spec/vocabulary/cart.md", "---\nid: vocabulary/ex.org/shop/cart\narea: cart\n---\n\n# Words\n")
    _write(root, "spec/vocabulary/stock.md", "---\nid: vocabulary/ex.org/shop/stock\n---\n\n# Words\n")
    _write(root, "spec/vocabulary/shared.md", "---\nid: vocabulary/ex.org/shop/shared\n---\n\n# Shared\n")
    _write(root, "spec/capabilities/checkout.md", "---\nid: c/checkout\ngroup: service\narea: cart\n---\n" + LIVE % "C")
    _write(root, "spec/capabilities/shelf.md", "---\nid: c/shelf\ngroup: guarantees\narea: stock\n---\n" + LIVE % "S")
    _write(root, "spec/capabilities/loose.md", "---\nid: c/loose\ngroup: service\n---\n" + LIVE % "L")
    _write(root, ".shop/modules.toml", '# each module\n[cart]\nmodules = ["src/cart_*.py"]\n')


def test_each_file_of_a_module_written_in_its_form(tmp_path):
    _spec(tmp_path)
    texts = step.plan(tmp_path).texts
    assert texts["spec/model/cart.md"] == ("---\nid: module/ex.org/shop/cart\nkind: module\nimports: []\n---\n\n"
                                           "# Cart\n")
    assert texts["spec/model/stock.md"] == "---\nid: module/ex.org/shop/stock\nkind: port\nimports: []\n---\n"
    assert texts["spec/vocabulary/cart.md"].startswith("---\nid: vocabulary/ex.org/shop/cart\nmodule: cart\n---\n")
    assert texts["spec/vocabulary/stock.md"].startswith("---\nid: vocabulary/ex.org/shop/stock\nmodule: stock\n---")
    assert "spec/vocabulary/shared.md" not in texts
    checkout = texts["spec/capabilities/checkout.md"]
    assert checkout.startswith("---\nid: c/checkout\ngroup: service\nmodule: cart\nspecifies: service checkout\n---\n")
    assert "## Terms" not in checkout and "## Purpose\nIt.\n\n## Behaviour\n" in checkout
    assert "specifies: the shelf guarantees\n" in texts["spec/capabilities/shelf.md"]
    assert "spec/capabilities/loose.md" not in texts
    assert ("| module | kind | capabilities |\n|---|---|---|\n| cart | module | checkout |\n| stock | port | shelf |"
            in texts["spec/index.md"]), texts["spec/index.md"]
    assert texts[".shop/modules.toml"] == '# each module\n[cart]\nfiles = ["src/cart_*.py"]\n'


def test_a_spec_in_its_form_is_kept(tmp_path):
    _spec(tmp_path)
    for rel, text in step.plan(tmp_path).texts.items():
        (tmp_path / rel).write_text(text)
    assert step.plan(tmp_path).texts == {}


def test_a_capability_with_no_requirement_keeps_its_behaviour(tmp_path):
    _spec(tmp_path)
    gone = "\n# C\n\n## Purpose\nIt.\n\n## Terms\n\n## Behaviour\n"
    _write(tmp_path, "spec/capabilities/checkout.md", "---\nid: c/checkout\ngroup: service\narea: cart\n---\n" + gone)
    checkout = step.plan(tmp_path).texts["spec/capabilities/checkout.md"]
    assert checkout.endswith("\n## Purpose\nIt.\n\n## Behaviour\n") and "## Terms" not in checkout, checkout
