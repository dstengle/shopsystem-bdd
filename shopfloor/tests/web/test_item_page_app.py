"""The page of an item as the built app draws it (i1859), run on a served shop whose item `i20` is connected in every way:
its parts in their order, the chain of what it came from, a heading for each connection kind, and a link for every
artifact `shop work open i20 --json` links, so that no link was lost with the page Python drew."""
import front_end_testing as F
import pages_artifact_testing as A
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
