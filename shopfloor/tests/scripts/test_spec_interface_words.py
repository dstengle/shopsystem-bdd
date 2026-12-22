"""spec_interface_words: which of the words a line's logical form names are interface words (checking r258-r260, i1803)."""
import spec_interface_words
from domain_model import Model
from domain_model_parse import Attribute, Object, Operation, Service


def test_the_list_holds_the_words_the_item_names():
    parts, acts = spec_interface_words.words()
    assert {"page", "screen", "button", "link", "menu", "tab", "form field", "dialog", "panel", "column"} <= set(parts)
    assert {"scroll", "click"} <= set(acts)


def test_a_part_is_found_alone_and_in_a_longer_noun():
    assert spec_interface_words.used({("kind", "page"), ("kind", "link back"), ("attribute", "tab")}) == [
        "link", "page", "tab"]
    assert spec_interface_words.used({("kind", "form field")}) == ["form field"]


def test_a_word_that_only_holds_the_letters_of_one_is_none():
    assert spec_interface_words.used({("kind", "table"), ("kind", "field"), ("kind", "homepage")}) == []


def test_an_act_is_a_verb_and_a_part_is_none():
    assert spec_interface_words.used({("event", "click")}) == ["click"]
    assert spec_interface_words.used({("event", "link"), ("event", "screen"), ("actor", "the pages service")}) == []


def model_of(*objects, operations=()):
    return Model(objects={o.name: o for o in objects},
                 services={"s": Service("s", operations=[Operation("s", name) for name in operations])})


def test_a_word_the_model_declares_as_an_object_an_attribute_or_an_operation_spells_an_element():
    model = model_of(Object("page"), Object("note", attributes=[Attribute("tab")]), operations=("click", "open"))
    own = spec_interface_words.spelled(model)
    assert own == {"page", "tab", "click"}
    named = {("kind", "front page"), ("attribute", "tab"), ("event", "click"), ("kind", "button"), ("event", "tap")}
    assert spec_interface_words.used(named, own) == ["button", "tap"]


def test_an_operation_spells_no_part_and_an_object_no_act():
    """The verb "the person screens a file" is another word than the noun `screen`."""
    assert spec_interface_words.spelled(model_of(Object("click"), operations=("screen",))) == frozenset()


def test_an_element_whose_name_only_holds_the_word_does_not_spell_it():
    assert spec_interface_words.spelled(model_of(Object("front page"))) == frozenset()
