"""spec_derive: the requirements an aggregate's structure gives (i1599), beyond aggregates' scenarios: each reads in the
grammar, and its words are the vocabulary's, whatever the relation's phrase and the operation's frame; and the model
lines it reads, a relation of `one or more`, one marked `derived` (i1604) and an object's form."""
import shutil

import backlog_model
import domain_model
import domain_model_check
import domain_model_parse
import pytest
import spec_derive
import spec_language
import spec_modules
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
MODEL = """aggregate note
  holds: link; tag
object link kind of text in the link form
  relations: cites → tag (one or more); for → tag (many); on → board (one, optional)
  relations: seen by → board | tag (one)
object link form kind of artifact
object board kind of text in the link form
use case notes.pin: adds link
use case notes.cut: removes link
use case notes.peel: removes tag
"""
OPERATIONS = """  operation pin(link, tag, board)  outcomes: done
  operation cut(link)  outcomes: done
  operation peel(tag) by the person  outcomes: done
  operation list()"""
WORDS = """- **link** (noun) → object link. What a note points at.
- **the link form** (proper noun) → object link form. How a link is written.
- **board** (noun) → object board. What a link is on.
- **cite** (verb, state) → relation link.cites. Forms: cites, cited. Frame: <from> cites <to>.
- **pin** (verb, action) → operation notes.pin. Forms: pins, pinned. Frame: <actor> pins <link>.
- **cut** (verb, action) → operation notes.cut. Forms: cuts, cut. Frame: <actor> cuts <link>.
- **peel** (verb, action) → operation notes.peel. Forms: peels, peeled. Frame: <actor> peels <tag>.
"""
REFUSES = "then the notes service shall refuse the request"


def _context(tmp_path, model=MODEL, this=""):
    lay = layout.located(tmp_path)
    shutil.copytree(FIXTURE.spec, lay.spec)
    path = next(p for p in spec_modules.files(tmp_path) if p.stem == "notes")
    path.write_text(path.read_text().replace("```model\n", "```model\n" + model, 1)
                    .replace("  operation list()", OPERATIONS, 1))
    words = lay.vocabulary / "notes.md"
    words.write_text(words.read_text().replace("Plural: notes.", "Plural: notes." + this) + WORDS)
    return tmp_path


def test_every_derived_requirement_reads_in_the_grammar(tmp_path):
    root = _context(tmp_path)
    found = {d.name: d.text for d in spec_derive.derive(root, "note")}
    assert found == {
        "note/reference/notes.pin/tag":
            "If the person pins a link with a tag that no note holds, %s and name the tag." % REFUSES,
        "note/cardinality/notes.pin/tag": "If the person pins a link without a tag, %s." % REFUSES,
        "note/form/notes.pin/board":
            "If the person pins a link with a board that does not conform to the link form, %s and name the board."
            % REFUSES,
        "note/form/notes.pin/link":
            "If the person pins a link that does not conform to the link form, %s and name the link." % REFUSES,
        "note/presence/notes.cut": "If the person cuts a link that no note holds, %s and name the link." % REFUSES,
        "note/dependent/notes.peel/link-cites":
            "While a link cites a tag, if the person peels the tag, %s and name the link." % REFUSES,
        "note/dependent/notes.peel/link-for":
            "While a link for a tag exists, if the person peels the tag, %s and name the link." % REFUSES,
        "note/dependent/notes.peel/link-seen-by":
            "While a link seen by a tag, if the person peels the tag, %s and name the link." % REFUSES,
        "note/presence/notes.peel": "If the person peels a tag that no note holds, %s and name the tag." % REFUSES}
    unread = [name for name, text in found.items() if spec_language.parse(root, text).tree is None]
    assert unread == ["note/dependent/notes.peel/link-seen-by"]     # no vocabulary entry means the relation


def test_an_aggregate_the_context_has_its_own_of_is_said_with_the(tmp_path):
    root = _context(tmp_path, this=" This: the note this context keeps.")
    found = next(d for d in spec_derive.derive(root, "note") if d.basis == "presence")
    assert "a link that is not in the note, " in found.text
    assert spec_language.parse(root, found.text).tree is not None


def test_an_operation_with_no_word_and_an_aggregate_with_no_use_case(tmp_path):
    model = "aggregate note\n  holds: tag\nuse case notes.label: adds tag\naggregate tag\nobject tag board\n"
    root = _context(tmp_path, model)
    assert spec_derive.derive(root, "tag") == []
    found, = spec_derive.derive(root, "note")     # the fixture's tag is `of` one note, the object of "labels"
    assert (found.name, found.text) == ("note/cardinality/notes.label/note", "If the person labels with a tag "
                                        "and without a note, %s." % REFUSES)


TWO_SLOTS = """aggregate note
  holds: link; tag
object link form kind of artifact
object board kind of text in the link form
object link
  relations: cites → tag (one); on → board (one)
use case notes.pin: adds link
"""


def _pins(tmp_path, *frames):
    """{basis/source: text} of what pinning a link gives, the verb's frames `frames`, and whether each reads."""
    root = _context(tmp_path, TWO_SLOTS)
    words = layout.located(root).vocabulary / "notes.md"
    frame = "Frame: <actor> pins <link>."
    assert frame in words.read_text()
    words.write_text(words.read_text().replace(frame, " ".join("Frame: %s." % f for f in frames)))
    found = {d.name.replace("/notes.pin", "").partition("/")[2]: d.text for d in spec_derive.derive(root, "note")}
    return found, {name for name, text in found.items() if spec_language.parse(root, text).tree is not None}


def test_a_linked_element_the_frame_has_a_place_for_is_said_there(tmp_path):
    found, read = _pins(tmp_path / "tag", "<actor> pins <link> under <tag>")
    assert found["reference/tag"] == "If the person pins a link under a tag that no note holds, %s and name the tag." \
        % REFUSES
    assert found["cardinality/tag"] == "If the person pins a link without a tag, %s." % REFUSES
    assert "reference/tag" in read
    found, read = _pins(tmp_path / "board", "<actor> pins <link> on <board>")
    assert found["form/board"] == ("If the person pins a link on a board that does not conform to the link form, "
                                   "%s and name the board." % REFUSES)
    assert found["cardinality/board"] == "If the person pins a link without a board, %s." % REFUSES
    assert "form/board" in read


def test_a_required_element_is_left_out_by_the_frame_that_has_no_place_for_it(tmp_path):
    found, read = _pins(tmp_path, "<actor> pins <link> under <tag>", "<actor> pins <link>")
    assert found["cardinality/tag"] == "If the person pins a link without a tag, %s." % REFUSES
    assert found["reference/tag"].startswith("If the person pins a link under a tag that no note holds, ")
    assert {"cardinality/tag", "reference/tag"} <= read


def test_of_several_frames_the_one_with_the_linked_elements_place_is_taken(tmp_path):
    found, read = _pins(tmp_path, "<actor> pins <link>", "<actor> pins <link> under <tag>")
    assert found["reference/tag"].startswith("If the person pins a link under a tag that no note holds, ")
    assert found["cardinality/tag"] == "If the person pins a link without a tag, %s." % REFUSES
    assert {"cardinality/tag", "reference/tag"} <= read


OWN = """aggregate note
  holds: link
object citation kind of link
object link
  relations: %s → link (%s)
use case notes.pin: adds link
use case notes.cut: removes link
"""
CITATION = "- **citation** (noun) → object citation. A link that a link cites.\n"


def _own(tmp_path, phrase, card="many", kin=True):
    """{basis: text} of the requirements of a link that is linked to a link, a pin taking a citation or not."""
    root = _context(tmp_path, OWN % (phrase, card))
    words = layout.located(root).vocabulary / "notes.md"
    words.write_text(words.read_text() + CITATION)
    if kin:
        path = next(p for p in spec_modules.files(root) if p.stem == "notes")
        path.write_text(path.read_text().replace("pin(link, tag, board)", "pin(link, tag, board, citation)"))
    found = spec_derive.derive(root, "note")
    return {d.basis: d.text for d in found}, {d.basis for d in found
                                              if spec_language.parse(root, d.text).tree is not None}


def test_a_part_linked_to_its_own_kind_is_said_by_the_kind_a_use_case_takes(tmp_path):
    found, read = _own(tmp_path, "cites", "one")
    assert found == {
        "reference": "If the person pins a link with a citation that no note holds, %s and name the citation." % REFUSES,
        "dependent": "If the person cuts a citation that a link cites, %s and name the link." % REFUSES,
        "presence": "If the person cuts a link that no note holds, %s and name the link." % REFUSES}
    assert read == set(found)


def test_a_part_linked_to_its_own_kind_no_use_case_has_a_word_for(tmp_path):
    found, read = _own(tmp_path, "cites", kin=False)
    assert found["reference"] == "If the person pins a link with a link that no note holds, %s and name the link." % REFUSES
    assert found["dependent"] == "If the person cuts a link that a link cites, %s." % REFUSES
    assert read == {"dependent", "presence"}        # a pin takes no second link: the check names the reference


def test_a_part_linked_to_its_own_kind_by_a_preposition(tmp_path):
    found, read = _own(tmp_path, "for")
    assert found["dependent"] == "While a link for a citation exists, if the person cuts the citation, %s." % REFUSES
    assert "dependent" in read


KEPT = """aggregate note
  holds: link; tag
object link
  relations: cites → tag (one); on → board (one)%s
object link form kind of artifact
object board kind of text in the link form
use case notes.pin: adds link
use case notes.cut: removes link
use case notes.peel: removes tag
"""


def _named(tmp_path, model):
    return {d.name: d.text for d in spec_derive.derive(_context(tmp_path, model), "note")}


def test_a_relation_marked_derived_gives_none_of_the_bases(tmp_path):
    derived = KEPT.replace("(one)", "(one, derived)") % "; follows → link (many, derived)"
    assert set(_named(tmp_path, derived)) == {"note/presence/notes.cut", "note/presence/notes.peel"}


def test_a_relation_beside_one_marked_derived_gives_its_own(tmp_path):
    kept = _named(tmp_path / "kept", KEPT % "")
    assert {name.split("/")[1] for name in kept} == set(spec_derive.BASES)
    beside = "; follows → link (many, derived); under → tag (one or more, derived)"
    assert _named(tmp_path / "beside", KEPT % beside) == kept


def _taking(tmp_path, *parameters):
    """{name: text} of what pinning a link gives, its operation taking `parameters` (i1609), each of which reads."""
    root = _context(tmp_path, KEPT % "" + "object badge kind of tag\nobject seal kind of badge\n")
    path = next(p for p in spec_modules.files(root) if p.stem == "notes")
    path.write_text(path.read_text().replace("pin(link, tag, board)", "pin(%s)" % ", ".join(parameters)))
    words = layout.located(root).vocabulary / "notes.md"
    words.write_text(words.read_text() + "- **seal** (noun) → object seal. A badge of wax. Plural: seals.\n"
                                         "- **badge** (noun) → object badge. A tag that shows. Plural: badges.\n")
    found = {d.name: d.text for d in spec_derive.derive(root, "note") if d.operation == "notes.pin"}
    assert [name for name, text in found.items() if spec_language.parse(root, text).tree is None] == []
    return found


@pytest.mark.parametrize("parameters, given", [
    (("link",), set()),
    (("link", "tag"), {"reference/notes.pin/tag", "cardinality/notes.pin/tag"}),
    (("link", "board"), {"cardinality/notes.pin/board", "form/notes.pin/board"})])
def test_another_element_gives_its_bases_only_where_the_operation_takes_it(tmp_path, parameters, given):
    assert set(_taking(tmp_path, *parameters)) == {"note/" + name for name in given}


def test_another_element_is_said_by_the_kind_of_it_the_operation_takes(tmp_path):
    assert _taking(tmp_path, "link", "seal") == {       # a seal is a kind of badge, a badge a kind of tag
        "note/reference/notes.pin/tag":
            "If the person pins a link with a seal that no note holds, %s and name the seal." % REFUSES,
        "note/cardinality/notes.pin/tag": "If the person pins a link without a seal, %s." % REFUSES}


def test_by_form_keys_the_derived_requirements_that_read(tmp_path):
    held = spec_derive.by_form(_context(tmp_path))
    names = [name for found in held.values() for name in found]
    assert len(names) == 8 and "note/dependent/notes.peel/link-seen-by" not in names


def test_an_aggregate_no_model_declares_is_refused(tmp_path):
    with pytest.raises(Refused, match="declares the aggregate shelf"):
        spec_derive.derive(_context(tmp_path), "shelf")


def test_an_object_says_its_form_and_a_relation_one_or_more():
    read = domain_model_parse.Reader("a.md", "notes").read(MODEL.splitlines(), 1)
    link = next(o for o in read.objects if o.name == "link")
    assert (link.kind_of, link.form, link.relations[0].card) == ("text", "link form", "one or more")
    assert next(o for o in read.objects if o.name == "link form").form == ""


@pytest.mark.parametrize("card", domain_model_parse.CARDS)
def test_a_relation_says_after_its_cardinality_that_it_is_derived(card):
    lines = ["object link", "  relations: cites → tag (%s); reaches → link (%s, derived)" % (card, card)]
    link, = domain_model_parse.Reader("a.md", "notes").read(lines, 1).objects
    assert [(r.card, r.derived) for r in link.relations] == [(card, False), (card, True)]


@pytest.mark.parametrize("card", ("derived", "derived, many", "many derived", "many, derive"))
def test_a_mark_that_follows_no_cardinality_is_refused(card):
    with pytest.raises(Refused, match="derived"):
        domain_model_parse.Reader("a.md", "notes").read(["object link", "  relations: cites → tag (%s)" % card], 1)


def test_a_form_the_model_does_not_declare_is_a_problem(tmp_path):
    model = domain_model.load(_context(tmp_path, "object link kind of text in the lnk form\n"))
    assert [(code, name) for code, name, _ in domain_model_check.problems(model)] == [("v_m8", "link")]


def test_a_form_laid_on_an_object_the_model_declares():
    body = ["object link kind of text", "  relations: cites → tag (many)"]
    formed = "object link kind of text in the link form"
    assert backlog_model.merged(body, [formed]) == [formed, body[1]]
    assert backlog_model.merged([formed], ["object link", body[1]]) == [formed, body[1]]
