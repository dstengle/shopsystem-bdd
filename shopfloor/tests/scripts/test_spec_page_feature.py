"""The page of a product feature (capability pages r63, i1624): the link the work page's Up next gives for each product
feature opens, on the server, the page of that product feature, with each item placed under it and how many of them are
delivered, in the form `spec show feature` gives them (product_show_feature); `work open --feature --json` gives the same; and a
product feature the product does not hold has no page."""
import html
import json
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pages_front_testing as F
import pages_upcoming_testing as U
import pages_work_testing as T
import pytest
import shop_run
import spec_page_feature
import spec_page_server
import spec_page_work
from plumbing.shop_refused import Refused


@pytest.fixture
def shop(tmp_path):
    T.write(tmp_path, open=False, more=U.write)
    return tmp_path


def expected(feature):
    """What `spec show feature` is to give of `feature`: (each item placed under it, how many of them are delivered)."""
    under = [name for name, (_, f) in U.every().items() if f == feature]
    return under, sum(1 for name in under if U.every()[name][0] == "delivered")


def asked(port, path):
    talk = HTTPConnection("127.0.0.1", port, timeout=10)
    talk.request("GET", path)
    answer = talk.getresponse()
    return answer.status, answer.read().decode()


def test_the_link_of_each_product_feature_opens_the_page_of_that_product_feature(shop):
    work = spec_page_work.opened(shop)
    links = [link for link in work.links if link["kind"] == "product feature"]
    assert sorted(link["for"] for link in links) == sorted(U.features())
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        try:
            for link in links:
                assert 'href="%s"' % html.escape(link["opens"]) in work.html
                status, page = asked(serving.server_port, link["opens"])
                under, delivered = expected(link["for"])
                assert status == 200 and '<p class="kind">product feature</p><h1>%s</h1>' % link["for"] in page, page
                assert "%d of %d items delivered" % (delivered, len(under)) in page
                assert under and all('href="/%s"' % name in page for name in under)
            assert asked(serving.server_port, spec_page_feature.address("no-such-feature"))[0] == 404
        finally:
            serving.shutdown()


def test_the_page_of_a_product_feature_gives_what_spec_show_feature_gives(shop):
    for feature in U.features():
        page = spec_page_feature.opened(shop, feature).as_dict()
        under, delivered = expected(feature)
        assert page["kind"] == "product feature" and page["product feature"] == feature, page
        assert sorted(item["id"] for item in page["items"]) == sorted(under), page
        assert {item["id"]: item["status"] for item in page["items"]} == {n: U.every()[n][0] for n in under}
        assert (page["count"], page["delivered"]) == (len(under), delivered), page
        assert sorted(link["for"] for link in page["links"]) == sorted(under)
    ran = shop_run.run("work", "--root", shop, "open", "--feature", "stir-soup", "--json")
    assert json.loads(ran.stdout)["content"]["product feature"] == "stir-soup", ran.stderr
    with pytest.raises(Refused):
        spec_page_feature.opened(shop, "no-such-feature")


def test_the_page_draws_its_jobs_its_use_cases_its_queries_and_its_items_under_their_groups(shop):
    """Each job with its job statement, each use case and query name escaped, and each item under the heading of its
    status: delivered, in a batch, not started, and refused or withdrawn last (i1626)."""
    for feature, (jobs, use_cases, queries) in U.FEATURES.items():
        page = spec_page_feature.opened(shop, feature).html
        assert all(html.escape(F.STATEMENTS[job]) in page for job in jobs), page
        assert all("<li>%s</li>" % html.escape(name) in page for name in use_cases + queries), page
        assert ("It serves no job." in page) == (not jobs) and ("no query" in page) == (not queries), page
        statuses = [U.every()[name][0] for name in expected(feature)[0]]
        for heading, held in (("Delivered", {"delivered"}), ("In a batch", {"in-batch"}),
                              ("Refused or withdrawn", {"refused", "withdrawn"})):
            assert ("<h3>%s</h3>" % heading in page) == bool(held & set(statuses)), (heading, page)
        heads = [page.index("<h3>%s</h3>" % h) for h in ("Delivered", "In a batch", "Not started") if
                 "<h3>%s</h3>" % h in page]
        assert heads == sorted(heads) and (len(heads) == 3 or feature != "stir-soup"), page
