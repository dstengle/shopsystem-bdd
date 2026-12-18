"""How the work page draws its prioritized work and its work completed (i1728, decision 0224): three columns side by side,
left to right the prioritized work, the work being built and the work completed, each item a card with its name a link
and its title; and past 30 cards the older ones folded."""
import re

import pages_board_testing as T
import pages_work_testing as WT
import pytest
import spec_page_board
import spec_page_style
import spec_page_work


@pytest.fixture
def page(tmp_path):
    WT.write(tmp_path, more=lambda root: (WT.nothing_up_next(root), T.write(root)))
    return spec_page_work.opened(tmp_path)


def test_the_work_page_is_three_columns_left_to_right(page):
    board = re.search(r'<div class="board">(.*)</div>', page.html, re.DOTALL).group(1)
    columns = re.findall(r'<section class="column">\n<h2>([^<]+)</h2>', board)
    assert columns == ["Prioritized work", "Being built", "Work completed"]
    assert ".board{display:grid;grid-template-columns:repeat(3," in spec_page_style.CSS


def test_each_item_of_the_left_and_right_columns_is_a_card_with_its_link_and_title(page):
    cards = re.findall(r'<li class="card"><a href="/([^"]+)">\1</a> <span class="title">([^<]*)</span>', page.html)
    names = [name for name, _ in cards]
    assert [n for n in names if n in dict(T.PRIORITIZED)] == [n for n, _ in T.PRIORITIZED]
    assert [n for n in names if n not in dict(T.PRIORITIZED)] == [n for n, _, _ in T.COMPLETED]
    assert ("i51", "A rated item i51 &lt;to do&gt;") in cards


def test_a_delivered_card_links_its_batch_and_gives_its_merge_date(page):
    assert re.search(r'<a href="/i12">i12</a>.*?<small>by <a href="/batch-11">batch-11</a> '
                     r'<span class="date">merged on 2026-02-06</span></small>', page.html)


def test_the_cards_past_30_are_folded():
    entries = ["<li>%d</li>" % n for n in range(33)]
    drawn = spec_page_board.cards(entries, "none")
    shown, folded = drawn.split("<details")
    assert shown.count("<li>") == 30 and folded.count("<li>") == 3 and "<summary>3 more</summary>" in folded
    assert "<details" not in spec_page_board.cards(entries[:30], "none")
    assert spec_page_board.cards([], "Nothing.") == '<p class="none">Nothing.</p>'
