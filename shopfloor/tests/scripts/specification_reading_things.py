"""The things specification-reading's reads are run over by test_query_requirements (i1884): for each element a use case
reads, one there is, as the store holds it, each part of it, and a name that is none. What a file holds is written between
neighbours, so that a read that gives too much or too little is not the text here.

`Thing.asked` is what the operation is asked for, by its parameter's name: the element, or what has it (the terms of a
module). A thing the context has one of has no name, and is there or not by its file (`path`)."""
from dataclasses import dataclass, field

import spec_modules
from plumbing import layout


@dataclass(frozen=True)
class Thing:
    asked: str
    name: str = ""
    text: str = ""
    parts: dict = field(default_factory=dict)       # {part: (its name, its text)}
    absent: dict = field(default_factory=dict)      # {the thing or a part: a name that is none}
    path: object = None     # (layout) -> the file of a thing without a name


SECTION = "## Relations\nWhat it has to do with others.\n\n- a line of it\n"
ELEMENT = "object leaf kind of text\n  attributes: colour: red | blue\n  relations: has → title (many)\n"
TABLE = "[operations.\"notes.add\"]\ncommand = \"notes\"\n\n[operations.\"notes.add\".parameters]\ntext = { option = \"--text\" }\n"
TERMS = "- **leaf** (noun) → object leaf. What a book has.\n  Plural: leaves.\n- **title** (noun) → object title. Its name.\n"
CAPABILITY = ("---\nid: capability/ex.com/prod/ctx/shelf\nkind: capability\nlanguage: codified-2\n---\n\n# Shelf\n\n"
              "## Purpose\nWhat it is for.\n\n" + SECTION + "\n## Behaviour\n### [r8] Notes are kept\nWhen the writer keeps "
              "the notes, the notes service shall keep the notes.\n")
MODULE = ("---\nid: module/ex.com/prod/ctx/binder\nkind: module\n---\n\n# Binder\n\n## Purpose\nWhat it is for.\n\n" + SECTION
          + "\n## Model\n\n```model\nobject title kind of text\n\n" + ELEMENT
          + "\nservice notes\n  operation add(title)  outcomes: done → the title\n```\n")
CONTRACT = "# The contract.\nadapter = \"desk\"\n\n[programs]\nnotes = \"notes\"\n\n" + TABLE + "\n[last]\nx = 1\n"
PRODUCT = "id = \"example.org/notes\"\npurpose = \"Notes kept\"\nactors = [\"the writer\"]\n"
SETTINGS = "# The settings.\nbase = \"main\"\n\n[batch]\npush = \"git\"\n"
INDEX = "---\nid: bounded-context/ex.com/prod/ctx\nkind: bounded-context\n---\n\n# Ctx\n\n## Purpose\nNotes.\n"

THINGS = {
    "capability": Thing("capability", "shelf", CAPABILITY, {"section": ("Relations", SECTION)},
                        {"capability": "attic", "section": "Weather"}),
    "module": Thing("module", "binder", MODULE, {"section": ("Relations", SECTION), "element": ("leaf", ELEMENT)},
                    {"module": "attic", "section": "Weather", "element": "cloud"}),
    "term": Thing("module", "binder", TERMS, absent={"module": "attic"}),
    "adapter contract": Thing("adapter contract", "desk", CONTRACT, {"contract table": ("operations.notes.add", TABLE)},
                              {"adapter contract": "attic", "contract table": "operations.notes.drop"}),
    "product": Thing("product", text=PRODUCT, path=lambda lay: lay.product),
    "settings file": Thing("settings file", text=SETTINGS, path=lambda lay: lay.delivery),
    "index file": Thing("index file", text=INDEX, path=lambda lay: lay.index)}


def store(root):
    """The files of the things, and one beside each that has a name, written under `root`."""
    lay, words = layout.located(root), "---\nkind: vocabulary\nmodule: %s\n---\n\n## Terms\n\n%s"
    held = {lay.capability("shelf"): CAPABILITY, lay.capability("other"): CAPABILITY.replace("helf", "tand"),
            spec_modules.path(root, "binder"): MODULE,
            spec_modules.path(root, "other"): MODULE.replace("binder", "other").replace("leaf", "page"),
            lay.vocabulary / "binder.md": words % ("binder", TERMS),
            lay.vocabulary / "other.md": words % ("other", TERMS.replace("leaf", "page")),
            lay.adapter_contracts / "desk.toml": CONTRACT, lay.adapter_contracts / "other.toml": "adapter = \"other\"\n",
            lay.product: PRODUCT, lay.delivery: SETTINGS, lay.index: INDEX}
    for path, text in held.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
