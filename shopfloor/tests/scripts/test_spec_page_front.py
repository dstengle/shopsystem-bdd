"""The front page as a browser reads it (capability pages, i1555): `shop work open` with no name prints its address, `/`,
and every link of it opens a page; the product's purpose comes first, then its jobs, the capabilities with their purposes
and counts, what is in flight and what was merged last, by the day git says (i1573); every word of the files is escaped; and a shop with no product, with one that does not read or
with nothing in it has a front page that says so."""
import html
import re
import signal
import subprocess
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pages_front_testing as F
import pytest
import shop_run
import spec_page_front
import spec_page_server
from plumbing import layout


@pytest.fixture
def shop(tmp_path):
    F.write(tmp_path)
    F.merges(tmp_path)
    return tmp_path


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def merged(shop):
    """What the front page gives of the batches merged last: (the batch, its merge date)."""
    return [(batch["name"], batch["merge_date"]) for batch in spec_page_front.opened(shop).merged]


def asked(port, path):
    talk = HTTPConnection("127.0.0.1", port, timeout=60)
    talk.request("GET", path)
    answer = talk.getresponse()
    return answer.status, answer.read().decode()


def test_the_address_printed_is_the_front_page_s(shop):
    started = shop_run.start("work", "--root", shop, "open")
    try:
        port, path = re.fullmatch(r"http://127\.0\.0\.1:(\d+)(/)", started.stdout.readline().strip()).groups()
        status, page = asked(port, path)
    finally:
        started.send_signal(signal.SIGINT)
    err = started.communicate(timeout=60)[1]
    assert status == 200 and "<h1>prod</h1>" in page and started.returncode == 0 and "Traceback" not in err, err


def test_every_link_of_the_front_page_opens_and_it_is_of_the_files_as_they_stand(shop):
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        try:
            found = set(re.findall(r'<a href="([^"]*)">', asked(serving.server_port, "/")[1]))
            links = {link for link in found if not link.startswith("#")}       # the others stay on the page (i1581)
            assert links == {"/" + name for names in (
                F.CAPABILITIES, *F.IN_FLIGHT.values(), *([batch, *items] for batch, _, items in F.RECENT)) for name in names}
            assert {asked(serving.server_port, link)[0] for link in links} == {200}
            path = layout.default(shop).backlog / "i8.md"
            path.write_text(path.read_text().replace("status: ready", "status: in-batch"))
            assert 'href="/i8"' not in asked(serving.server_port, "/")[1]
        finally:
            serving.shutdown()


def test_the_newcomer_s_part_comes_first_and_every_word_is_escaped(shop):
    page = spec_page_front.opened(shop).html
    places = [page.index(words) for words in (
        "<h1>prod</h1>", '<p class="purpose">A meal on &lt;time&gt;.</p>', "For the cook, the guest", "stir &lt;it&gt;",
        "Served by", '<a href="/kitchen">Kitchen</a> <span class="count">2 of 3 built</span>',
        "What the kitchen does.", "In flight</h2>",
        "Started epics", '<a href="/epic-12">epic-12</a> The started &lt;epic&gt;', "Open batch", "Ready items",
        '<a href="/i8">i8</a> An item that is ready &amp; waits', "What changed recently</h2>",
        '<a href="/batch-11">batch-11</a> <span class="date">merged on 2026-02-06</span>',
        '<a href="/i12">i12</a> What i12 &lt;brought&gt;', '<a href="/batch-10">batch-10</a>')]
    assert places == sorted(places)
    assert '<span class="unbuilt">1 not built yet</span>' in page and "1 more with no requirement" in page
    assert not any('href="/%s"' % name in page for name in [*F.RESTING, F.RETIRED, *F.EARLIER, *F.NOT_DELIVERED])
    assert page.index('href="/epic-6"') < page.index('href="/epic-12"') and "<script" not in page


def test_a_product_with_no_job_or_that_does_not_read_still_has_a_front_page(shop):
    product = layout.default(shop).product
    product.write_text('id = "ex.com/prod"\npurpose = "A meal."\n')
    page = spec_page_front.opened(shop).html
    assert "A meal." in page and "What it is for" not in page and 'href="/pantry"' in page
    product.write_text("jobs = 1\n")
    found = spec_page_front.opened(shop)
    assert found.product is None and "The product is not shown: " in found.html and 'href="/pantry"' in found.html
    assert "no product" not in found.html and not found.as_dict()["no_product"]
    product.unlink()
    assert "In this shop no product is described yet." in spec_page_front.opened(shop).html


def test_a_purpose_is_shown_whole_with_no_link_in_it(shop):
    path = layout.default(shop).capability("kitchen")
    path.write_text(path.read_text().replace("What the kitchen does.", "What `i1` & **batch-4** do.\n\n- A drawer.\n"))
    found = spec_page_front.opened(shop)
    assert found.capabilities[0]["purpose"] == "What `i1` & **batch-4** do.\n\n- A drawer."
    assert "<p>What <code>i1</code> &amp; <strong>batch-4</strong> do.</p>\n<ul>" in found.html
    path.write_text(path.read_text().replace("## Purpose", "## Aim"))
    found = spec_page_front.opened(shop)
    assert found.capabilities[0]["purpose"] == "" and 'href="/kitchen"' in found.html


def test_a_merge_not_committed_yet_is_the_newest_and_has_no_date(shop):
    plan = layout.default(shop).batches / "7" / "plan.md"
    plan.write_text(plan.read_text().replace("status: building", "status: merged"))
    assert merged(shop) == [("batch-7", None), *((batch, day) for batch, day, _ in F.RECENT[:4])]
    assert '<a href="/batch-7">batch-7</a></li>' in spec_page_front.opened(shop).html


def test_the_merge_dates_stay_when_the_shop_s_folder_is_moved(tmp_path):
    git(tmp_path, "init", "-q")
    root = tmp_path / "kitchens"
    root.mkdir()
    F.write(root)
    F.merges(root)
    assert merged(root) == [(batch, day) for batch, day, _ in F.RECENT]
    git(tmp_path, "mv", "kitchens", "rooms")
    F._commit(tmp_path, "2026-03-01T09:00:00Z")
    assert dict(merged(tmp_path / "rooms"))["batch-13"] == "2026-02-05"


def test_the_merge_dates_are_given_where_the_shop_folder_is_outside_the_context_folder(tmp_path):
    git(tmp_path, "init", "-q")
    root = tmp_path / "ctx"
    root.mkdir()
    F.write(root)
    (root / layout.FILE).write_text('shop = "../x"\n')
    layout.default(root).shop.rename(layout.located(root).shop)
    F.merges(root)
    assert merged(root) == [(batch, day) for batch, day, _ in F.RECENT]


def test_a_shop_that_holds_nothing_says_so(tmp_path):
    words = html.unescape(spec_page_front.opened(tmp_path).html)
    for said in ("This shop", "It has no capability yet.", "No epic is started.", "No batch is open.",
                 "No item is ready.", "No batch is merged yet.", "In this shop no product is described yet."):
        assert said in words
