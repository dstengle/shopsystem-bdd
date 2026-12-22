"""The page of an item as the built app draws it (i1859), run on a served shop whose item `i20` is connected in every way:
its parts in their order, the chain of what it came from, a heading for each connection kind, and a link for every
artifact `shop work open i20 --json` links, so that no link was lost with the page Python drew."""
import front_end_testing as F
import pages_artifact_testing as A
import spec_page_html


def test_the_app_draws_the_item_from_its_data(tmp_path):
    A.write(tmp_path)
    with F.served(tmp_path) as address:
        shown = F.drawn("%s/%s" % (address, A.ITEM))
    title = A.THINGS[A.ITEM][1]
    kinds = [kind[0].upper() + kind[1:] for kind in sorted(A.CONNECTED[A.ITEM], key="named by".__eq__)]
    assert shown["title"] == "%s: %s" % (A.ITEM, title)
    assert shown["headings"][:3 + len(kinds)] == [title, "Where it came from", "Connected to", *kinds]
    assert shown["headings"][3 + len(kinds):] == ["Notes", "Requirements", "kitchen"]
    chain = [shown["text"].index(name) for name in reversed(A.CHAIN)]
    assert chain == sorted(chain)
    linked = {spec_page_html.address(link["opens"]) for link in spec_page_html.opened(tmp_path, A.ITEM).links}
    assert linked and linked <= set(shown["links"]) and A.URL in shown["links"]
