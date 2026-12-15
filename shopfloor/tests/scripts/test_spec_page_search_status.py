"""What a search says of a design-decision no longer in force and which words it holds to be forms of one (capability
pages, i1572): a superseded or a rejected design-decision is marked with its status and stands after those accepted,
and a word's forms join no unrelated words (news and new, evening and even, being and bee)."""
import re

import pages_front_testing as F
import pages_testing as P
import pytest
import spec_page_search
from plumbing import layout
from spec_page_search_words import holding

LINE = re.compile(r'<li><span class="kind">design-decision</span> <a href="[^"]*">([^<]*)</a>.*?</li>')


@pytest.fixture
def shop(tmp_path):
    F.write(tmp_path)
    return tmp_path


def decision(root, number, name, status):
    P._file(layout.default(root).decisions / ("%04d-%s.md" % (number, name)), "design-decision", name,
            (("summary", '"Hinges are greased."'), ("status", status), ("tier", "judgement")),
            "# %04d. Hinges %s\n\n## Decision\n\nGrease the hinges.\n" % (number, name))


def test_a_superseded_or_rejected_design_decision_is_marked_and_stands_after_those_accepted(shop):
    decision(shop, 10, "hinges-are-greased", "superseded")
    decision(shop, 11, "hinges-are-waxed", "rejected")
    decision(shop, 12, "hinges-are-oiled", "accepted")
    page = spec_page_search.opened(shop, "hinges").html
    lines = {LINE.match(line).group(1): line for line in page.splitlines() if LINE.match(line)}
    assert list(lines) == ["design-decision/hinges-are-oiled", "design-decision/hinges-are-greased",
                           "design-decision/hinges-are-waxed"]
    assert '<span class="status">' not in lines["design-decision/hinges-are-oiled"]
    assert lines["design-decision/hinges-are-greased"].endswith(' <span class="status">superseded</span></li>')
    assert lines["design-decision/hinges-are-waxed"].endswith(' <span class="status">rejected</span></li>')


@pytest.mark.parametrize("word, other", [("news", "new"), ("new", "news"), ("evening", "even"), ("even", "evening"),
                                         ("evenings", "even"), ("being", "bee"), ("bees", "being")])
def test_a_word_finds_no_unrelated_word_its_spelling_makes_a_form(word, other):
    assert not holding([word])("It is %s, then." % other)


@pytest.mark.parametrize("same", [("remove", "removes", "removed", "removing"), ("note", "notes"),
                                  ("evening", "evenings"), ("even", "evens", "evened")])
def test_a_word_still_finds_its_own_forms(same):
    for word in same:
        for other in same:
            assert holding([word])("It is %s, then." % other), (word, other)
