"""spec_derive_scenarios (i1600): the capability whose feature holds a derived requirement's scenario, beyond scenarios'
r56; and a capability left with no other requirement keeping its feature."""
import re
import shutil
import subprocess
import sys

import features_generate
import pytest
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
    text = path.read_text()
    path.write_text(re.sub(r"(?s)(## Behaviour\n).*", r"\1", text).replace("retired: []", "retired: [g1, r1]"))
    done = subprocess.run([sys.executable, str(plugin_home.script("features")), "generate", "--root", str(root), "notebook"],
                          capture_output=True, text=True, check=False)
    assert done.returncode == 0, (done.stdout, done.stderr)
    held = layout.located(root).feature("notebook").read_text()
    assert held.count("Scenario: ") == 1 and "  @%s\n" % NAME in held
