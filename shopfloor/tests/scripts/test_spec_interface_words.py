"""spec_interface_words: which of the words a line's logical form names are interface words (checking r255-r257, i1803)."""
import spec_interface_words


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
