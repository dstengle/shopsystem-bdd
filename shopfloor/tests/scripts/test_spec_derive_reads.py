"""spec_derive_reads (i1884), beyond aggregates' scenarios: the element said by the kind of it the operation takes, a thing
read by what has it, a reason or a parameter that gives nothing, and each text read by the grammar."""
import shutil

import pytest
import spec_derive
import spec_language
import spec_modules
from plumbing import layout, plugin_home

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
SHALL = "the notes service shall"


def _reads(tmp_path, operation, element, frame="<actor> reads <note>", model=""):
    """{name: text} of what the query `notes.read` gives, each of which reads."""
    lay = layout.located(tmp_path)
    shutil.copytree(FIXTURE.spec, lay.spec)
    path = next(p for p in spec_modules.files(tmp_path) if p.stem == "notes")
    path.write_text(path.read_text().replace("```model\n", "```model\n%suse case notes.read: reads %s\n" % (model, element), 1)
                    .replace("  operation list()", "  operation %s\n  operation list()" % operation, 1))
    words = lay.vocabulary / "notes.md"
    words.write_text(words.read_text() + "- **read** (verb, action) → operation notes.read. Forms: reads, read. Frame: %s.\n"
                     "- **memo** (noun) → object memo. A short note. Plural: memos.\n" % frame)
    found = {d.name: d.text for d in spec_derive.of_use_case(tmp_path, "notes.read")}
    assert [text for text in found.values() if spec_language.parse(tmp_path, text).tree is None] == []
    return found


def test_an_element_is_said_by_the_kind_of_it_the_operation_takes(tmp_path):
    found = _reads(tmp_path, "read(memo, tag)  outcomes: returned → the memo | refused: memo that does not exist", "note",
                   "<actor> reads <memo>", "object memo kind of note\n")
    assert found == {
        "note/whole/notes.read": "When the person reads a memo without a tag, %s return the memo." % SHALL,
        "note/part/notes.read/tag": "When the person reads a memo with a tag that the memo carries, %s return the tag." % SHALL,
        "note/absence/notes.read/memo":
            "If the person reads a memo that does not exist, then %s refuse the request and name the memo." % SHALL}


def test_an_element_the_operation_does_not_take_is_read_by_what_has_it(tmp_path):
    found = _reads(tmp_path, "read(note)  outcomes: returned → every tag | refused: note that does not exist", "tag",
                   "<actor> reads the tags of <note>")
    assert found == {
        "tag/whole/notes.read":
            "When the person reads the tags of a note, %s return every tag that the note carries." % SHALL,
        "tag/absence/notes.read/note": "If the person reads the tags of a note that does not exist, then %s refuse the "
                                       "request and name the note." % SHALL}


def test_an_operation_that_takes_only_what_the_element_links_to_gives_a_part(tmp_path):
    found = _reads(tmp_path, "read(tag)  outcomes: returned → every note", "note", "<actor> reads the notes")
    assert found == {
        "note/whole/notes.read": "When the person reads the notes without a tag, %s return every note." % SHALL,
        "note/part/notes.read/tag":
            "When the person reads the notes with a tag, %s return every note that carries the tag." % SHALL}


def test_a_part_of_an_element_read_by_what_has_it_says_both(tmp_path):
    found = _reads(tmp_path, "read(memo, tag)  outcomes: returned → every note", "note", "<actor> reads the notes of <memo>",
                   "object memo\n  relations: holds → note (many)\n")
    assert found == {
        "note/whole/notes.read":
            "When the person reads the notes of a memo without a tag, %s return every note in the memo." % SHALL,
        "note/part/notes.read/tag": "When the person reads the notes of a memo with a tag, %s return every note in the memo "
                                    "that carries the tag." % SHALL}


@pytest.mark.parametrize("operation", [
    "read(note)  outcomes: returned → the note | refused: not a draft note",      # no thing or part that is not there
    "read(note, reminder (flag))  outcomes: returned → the note"])      # a flag is no part of the note
def test_another_reason_and_a_flag_give_nothing(tmp_path, operation):
    assert _reads(tmp_path, operation, "note") == {
        "note/whole/notes.read": "When the person reads a note, %s return the note." % SHALL}
