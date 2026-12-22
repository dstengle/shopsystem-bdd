"""spec_reading and spec_reading_model (i1866): the parts of a capability, a module and an adapter contract, each as its
file writes it."""
import pytest
import spec_reading
import spec_reading_model

MODULE = """# Notes

## Purpose

Notes kept.

```model
object note kind of file
  attributes: status: open | closed; colour, size (text)
  lifecycle status: open → closed
  relations: has → title (many); holds → line
    | mark (many)

# what a note is called
object title, line kind of text

aggregate note
  holds: title

service notes
  operation add(title)
    outcomes: done → the note | refused: no title
  operation read(note)  outcomes: returned → the note

use case notes.add: adds note

event note added: raised by notes.add
```

## Later

More.
"""
CONTRACT = """adapter = "cli"

[programs]
notes = "notes"

# how a note is read
[operations."notes.read"]
command = "read"
rows = [
  ["a"]
]
[operations."notes.read".parameters]
note = { positional = 1 }

[operations."notes.read title"]
command = "read title"
"""
CAPABILITY = """# Notes

## Purpose
Notes kept.

## Behaviour
### [r1] Adding a note keeps it
When the writer adds a note, the notes service shall keep the note.

```given
## not a heading
```

### [r2] Reading a note gives it
When the writer reads a note, the notes service shall return the note.

## Implementation, may change
A file each.
"""


@pytest.mark.parametrize("name, said", [
    ("title", "# what a note is called\nobject title, line kind of text\n"),
    ("object line", "# what a note is called\nobject title, line kind of text\n"),
    ("event note added", "event note added: raised by notes.add\n"),
    ("aggregate note", "aggregate note\n  holds: title\n"),
    ("holds", "object note kind of file\n  relations: holds → line | mark (many)\n"),
    ("relation note.has", "object note kind of file\n  relations: has → title (many)\n"),
    ("closed", "object note kind of file\n  attributes: status: open | closed\n"),
    ("size", "object note kind of file\n  attributes: colour, size (text)\n"),
    ("note.status", "object note kind of file\n  attributes: status: open | closed\n  lifecycle status: open → closed\n"),
    ("operation notes.add",
     "service notes\n  operation add(title)\n    outcomes: done → the note | refused: no title\n"),
    ("read", "service notes\n  operation read(note)  outcomes: returned → the note\n"),
    ("use case notes.add", "use case notes.add: adds note\n"),
    ("nothing", None)])
def test_an_element_is_given_as_the_model_block_writes_it(name, said):
    assert spec_reading_model.element(MODULE, "notes", name) == said


def test_an_object_or_a_service_is_given_with_its_members():
    found = spec_reading_model.element(MODULE, "notes", "note")
    assert found.startswith("object note kind of file\n") and "    | mark (many)\n" in found
    assert found.endswith("\n\naggregate note\n  holds: title\n")
    assert spec_reading_model.element(MODULE, "notes", "notes").count("operation ") == 2


def test_a_section_leaves_out_the_model_block_and_the_next_section():
    assert spec_reading.section(MODULE, "purpose") == "## Purpose\n\nNotes kept.\n"
    assert spec_reading.section(MODULE, "Later") == "## Later\n\nMore.\n"
    assert spec_reading.section(MODULE, "Lat") is None


def test_a_section_is_found_by_its_heading_before_a_comma():
    said = "## Implementation, may change\nA file each.\n"
    assert spec_reading.section(CAPABILITY, "Implementation") == said
    assert spec_reading.section(CAPABILITY, "Implementation, may change") == said
    assert spec_reading.section(CAPABILITY, "not a heading") is None


@pytest.mark.parametrize("phrase, ids", [
    ("note", ["r1", "r2"]), ("adding WRITER", ["r1"]), ("returned", ["r2"]), ("r2", ["r2"]), ("heading", ["r1"]),
    ("add return", []), ("", []), ("file", [])])
def test_the_requirements_that_hold_every_word_are_given(phrase, ids):
    assert [one["id"] for one in spec_reading.requirements(CAPABILITY, phrase)] == ids


@pytest.mark.parametrize("name", ["operations.notes.read", 'operations."notes.read"'])
def test_a_table_is_given_with_those_under_it_and_no_other(name):
    found = spec_reading.table(CONTRACT, name)
    assert found.startswith("# how a note is read\n[operations.\"notes.read\"]\n") and '["a"]\n]\n' in found
    assert found.endswith("note = { positional = 1 }\n")


def test_a_table_is_found_by_its_whole_name():
    assert spec_reading.table(CONTRACT, "programs") == '[programs]\nnotes = "notes"\n'
    assert spec_reading.table(CONTRACT, "operations.notes.read title").endswith('command = "read title"\n')
    assert spec_reading.table(CONTRACT, "operations.notes") is None
    assert spec_reading.table(CONTRACT, "a") is None


@pytest.mark.parametrize("name, said", [
    ("notes", '[[notes]]\ntitle = "one"\n\n[[notes]]\ntitle = "two"\n'),
    ("programs", '[programs]\nnotes = "notes"\n'),
    ("nothing", None)])
def test_a_contract_that_holds_an_array_of_tables_is_read(name, said):
    contract = '[[notes]]\ntitle = "one"\n\n[[notes]]\ntitle = "two"\n\n[programs]\nnotes = "notes"\n'
    assert spec_reading.table(contract, name) == said


def test_a_name_in_brackets_is_read_as_the_table_it_names():
    assert spec_reading.table(CONTRACT, "[programs]") == '[programs]\nnotes = "notes"\n'
    assert spec_reading.table(CONTRACT, "[nothing]") is None
