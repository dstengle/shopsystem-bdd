"""The worlds of a relation's cardinality (consistency r48, r49, b187), rows design_model_check_worlds' TABLE takes
first: the domain-model fixture (design_model_check_worlds_element's) with a tag's colour (`red` or `blue`) and the
note's relation `with → tag` of the cardinality the scenario gives (`many` or `one`), r1 obliging to file a note added
with a `red` tag and r2 forbidding to file one added with a `blue` tag. Of `many`, a note may have both: r1 and r2
clash (an L1); of `one`, a note has one tag, which is not both: no finding."""
import importlib.util
import shutil
import sys
from pathlib import Path

from plumbing import layout
import spec_modules


def _sibling(name, module):
    if module not in sys.modules:
        spec = importlib.util.spec_from_file_location(module, Path(__file__).with_name(name))
        sys.modules[module] = loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    return sys.modules[module]


ELEMENT = _sibling("design_model_check_worlds_element.py", "shop_design_model_check_worlds_element")

RELATIONS = "  relations: carries → tag (many)\n"
WITH = "  relations: carries → tag (many); with → tag (%s)\n"
ATTRIBUTES = "  attributes: name (text)\n"
COLOUR = "  attributes: name (text); colour: red | blue\n"
TERM = "- **colour** (attribute) → attribute tag.colour. The colour a tag is shown in.\n"
OBLIGING = "When the person adds a note with a tag whose colour is `red`, the notes service shall file the note."
FORBIDDING = "When the person adds a note with a tag whose colour is `blue`, the notes service shall not file the note."


def _replaced(path, old, new):
    text = path.read_text()
    assert old in text, (path, old)
    path.write_text(text.replace(old, new, 1))


def related(cardinality):
    """A builder: the fixture's index, model and vocabulary, the relation `with → tag (<cardinality>)` and the colour
    in them, and r1, r2 in thing.md."""
    def build(step):
        source, target = layout.located(ELEMENT.FIXTURE), layout.located(step.repo)
        target.spec.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source.index, target.index)
        for folder in (source.spec / spec_modules.NAME, source.vocabulary):
            shutil.copytree(folder, target.spec / folder.name, dirs_exist_ok=True)
        model = target.spec / spec_modules.NAME / "notes.md"
        _replaced(model, RELATIONS, WITH % cardinality)
        _replaced(model, ATTRIBUTES, COLOUR)
        vocabulary = target.vocabulary / "notes.md"
        vocabulary.write_text(vocabulary.read_text() + TERM)
        body = "\n\n".join("### [g%d] line %d\n- [r%d] %s" % (k, k, k, line)
                           for k, line in enumerate((OBLIGING, FORBIDDING), 1))
        target.capabilities.mkdir(parents=True, exist_ok=True)
        (target.capabilities / "thing.md").write_text(
            "---\nid: capability/example.org/fixture/domain-model/thing\nkind: capability\ntitle: thing\n"
            "narrator: the person\ngroup: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\n"
            "retired: []\n---\n\n# thing\n\n## Purpose\nSomething.\n\n## Behaviour\n\n%s\n" % body)
    return build


USES = ("requirement use relation", "requirement use code", "requirement oblige act", "requirement forbid act")
ROWS = [
    (("relation is `many`",) + USES, related("many"), {}),
    (("relation is `one`",) + USES, related("one"), {}),
]
