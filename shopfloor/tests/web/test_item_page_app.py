"""The page of an item as the built app draws it (i1859), run on a served shop whose item `i20` is connected in every way:
its parts in their order, the chain of what it came from, a heading for each connection kind, and a link for every
artifact `shop work open i20 --json` links, so that no link was lost with the page Python drew; the same of an artifact
of each other kind it draws (i1846), and what waits on the person of a batch."""
import front_end_testing as F
import pages_artifact_testing as A
import pages_batch_testing as B
import spec_page_html

# the connection kinds of `i20` the page has words of its own for, in their order, and those it shows behind a button
WORDS = {"quotes": "Your words", "design-decisions": "Decisions it follows", "epics": "Part of", "batches": "Built in",
         "waits for": "Waits for", "waited for by": "Waiting for this"}
LATER = ("requirements", "named by")


def test_the_app_draws_the_item_from_its_data(tmp_path):
    A.write(tmp_path)
    with F.served(tmp_path) as address:
        shown = F.drawn("%s/%s" % (address, A.ITEM))
    title = A.THINGS[A.ITEM][1]
    others = [kind[0].upper() + kind[1:] for kind in A.CONNECTED[A.ITEM] if kind not in (*WORDS, *LATER)]
    kinds = [*WORDS.values(), *others, "More connections (%d)" % len(LATER)]
    assert shown["title"] == "%s: %s" % (A.ITEM, title)
    assert shown["headings"][:3 + len(kinds)] == [title, "Where it came from", "Connected to", *kinds]
    assert shown["headings"][3 + len(kinds):] == ["Notes (4)", "Requirements (1)", "kitchen"]
    chain = [shown["text"].index(name) for name in reversed(A.CHAIN)]
    assert chain == sorted(chain)
    assert "raised by self" in shown["pieces"]      # its chain leads to a review finding
    linked = {spec_page_html.address(link["opens"]) for link in spec_page_html.opened(tmp_path, A.ITEM).links}
    assert linked and linked <= set(shown["links"]) and A.URL in shown["links"]


def test_the_app_draws_an_artifact_of_every_other_kind_with_each_link_of_its_page(tmp_path):
    A.write(tmp_path)
    with F.served(tmp_path) as address:
        for name in (names[0] for kind, names in A.PAGES.items() if kind != "item"):
            page, shown = spec_page_html.opened(tmp_path, name), F.drawn(address + spec_page_html.address(name))
            assert shown["headings"][1] == "Connected to" and page.html == "", name
            linked = {spec_page_html.address(link["opens"]) for link in page.links}
            assert linked <= set(shown["links"]), (name, linked, shown["links"])


def test_the_app_draws_what_waits_on_the_person_of_a_batch(tmp_path):
    B.write(tmp_path)
    with F.served(tmp_path) as address:
        pages = {name: F.drawn("%s/%s" % (address, name)) for name in B.BATCHES}
    assert "Waits on the person: i41" in pages[B.WAITING]["paragraphs"]
    assert all(question in pages[B.WAITING]["pieces"] for question in B.ITEMS["i41"][1])
    (other,) = set(B.BATCHES) - {B.WAITING}
    assert "nothing waits on the person" in pages[other]["paragraphs"]


def test_the_app_links_what_a_question_on_an_item_of_a_batch_names(tmp_path):
    B.write(tmp_path)
    B.item(tmp_path, "i41", "needs-input", ["Which pot?", "Is quote-5 still so, or is i1 enough?"])
    with F.served(tmp_path) as address:
        shown = F.drawn("%s/%s" % (address, B.WAITING))
    linked = {spec_page_html.address(link["opens"]) for link in spec_page_html.opened(tmp_path, B.WAITING).links}
    assert {"/quote-5", "/i1"} <= linked <= set(shown["links"])
    assert "Is quote-5 still so, or is i1 enough?" in shown["text"]
