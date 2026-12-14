"""spec_derive_scenarios (i1600): the capability whose feature holds a derived requirement's scenario, beyond scenarios'
r56, never a retired one; and a capability left with no other requirement keeping its feature."""
import re
import shutil

import features_generate
import pytest
import shop_run
import spec_derive_scenarios
import spec_modules
from plumbing import layout, plugin_home

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
MODEL = "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n"
NAME = "tag/presence/notes.archive"


def _context(tmp_path, model=MODEL):
    shutil.copytree(FIXTURE.spec, layout.located(tmp_path).spec)
    path = next(p for p in spec_modules.files(tmp_path) if p.stem == "notes")
    path.write_text(path.read_text().replace("```model\n", "```model\n" + model, 1))
    return tmp_path, layout.located(tmp_path).capability("notebook")


def _emptied(path):
    """The text of the capability at `path` with each of its requirements retired."""
    text = re.sub(r"(?s)(## Behaviour\n).*", r"\1", path.read_text())
    return text.replace("retired: []", "retired: [g1, r1]")


@pytest.mark.parametrize("specifies, read", [
    ("service product", {"product": []}),
    ("service specification: check, look up; service language: explain", {
        "specification": ["check", "look up"], "language": ["explain"]}),
    ("object item, service context requests, the readiness policy", {"context requests": []}),
    ("guarantees of a review", {}), (None, {})])
def test_the_services_a_capability_specifies(specifies, read):
    assert spec_derive_scenarios.services(specifies) == read


def test_the_capability_that_names_the_operation_is_taken_first():
    specified = [("a", {"notes": ["add"]}), ("b", {"notes": []}), ("c", {"notes": ["file"]}), ("d", {"shelf": ["drop"]})]
    assert [spec_derive_scenarios.owner(specified, op) for op in (
        "notes.file", "notes.archive", "shelf.keep", "stock.reserve")] == ["c", "b", "d", None]


def test_one_that_does_not_parse_is_refused_naming_it(tmp_path):
    root, path = _context(tmp_path, MODEL + "object link\n  relations: cites → note (many)\n"
                                            "aggregate note\n  holds: link; tag\nuse case notes.label: adds tag\n")
    with pytest.raises(features_generate.GenerateError, match="note/cardinality/notes.label/note: "):
        features_generate.generate(root, path)


def test_a_capability_of_derived_requirements_alone_keeps_its_feature(tmp_path):
    root, path = _context(tmp_path)
    path.write_text(_emptied(path))
    done = shop_run.run("features", "generate", "--root", root, "notebook")
    assert done.gave("done"), (done.stdout, done.stderr)
    held = layout.located(root).feature("notebook").read_text()
    assert held.count("Scenario: ") == 1 and "  @%s\n" % NAME in held


def test_a_retired_capability_holds_none_and_the_live_one_of_its_service_holds_them(tmp_path):
    root, path = _context(tmp_path)
    lay = layout.located(root)
    lay.capability("alpha").write_text(_emptied(path).replace("domain-model/notebook", "domain-model/alpha").replace(
        "group: service\n", "group: service\nstatus: retired\nretired_by: design-decision/alpha-retired\n"))
    done = shop_run.run("features", "generate", "--root", root, "alpha", "notebook")
    assert done.gave("done"), (done.stdout, done.stderr)
    assert not lay.feature("alpha").exists()
    assert "  @%s\n" % NAME in lay.feature("notebook").read_text()
