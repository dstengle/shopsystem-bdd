"""`shop work show` of every kind of artifact and `shop work listing` (i1865) beyond their scenarios (r124-r129) and what
test_query_requirements runs: each kind given whole by each of its names, a name of nothing refused for each, a record
opened by the browser's command too, what `--json` gives, what a listing says of a file that cannot be read, and where a
text is cut into parts."""
import json

import pages_parts_testing as P
import pytest
import shop_run
import spec_pages
import spec_record_files
import spec_text_parts
from plumbing import layout


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    root = tmp_path_factory.mktemp("shop")
    P.write(root)
    return root


def work(root, *words):
    return shop_run.run("work", *words, cwd=root)


@pytest.mark.parametrize("name", P.SHORT)
def test_each_kind_is_shown_whole_by_its_name(shop, name):
    done = work(shop, "show", name)
    assert (done.outcome, done.stdout) == ("returned", P.SHORT[name](layout.default(shop)).read_text()), done.stderr


@pytest.mark.parametrize("name", ["epic-99", "batch-99", "batch-4/review-9", "handoff-99", "2026-12-14-no-record",
                                  "2026-12-14-batch-99", "record/else.com/prod/ctx/2026-12-14-a-record",
                                  "measurement/ex.com/prod/ctx/2026-12-14-a-record", "i99", "quote-99", "q99", "attic"])
def test_a_name_of_nothing_is_refused_naming_it(shop, name):
    done = work(shop, "show", name)
    assert (done.outcome, done.stdout) == ("refused", "") and name in done.stderr


@pytest.mark.parametrize("name, kind, title", [("2026-12-14-a-record", "record", "What the kitchen holds"),
                                               ("2026-12-14-batch-4", "measurement", "Measurement of batch-4")])
def test_the_browser_opens_a_record_by_the_same_name(shop, name, kind, title):
    page = json.loads(work(shop, "open", name, "--json").stdout)["content"]
    assert (page["opens"], page["kind"], page["title"]) == (name, kind, title)


def test_a_record_without_an_id_is_named_by_where_it_is(tmp_path):
    P.P.write(tmp_path)
    records = layout.default(tmp_path).records
    for path in ("2026-12-15-plain.md", "2026-12-15-drawn/design.md", "2026-12-15-drawn/plan-1.md", "README.md",
                 "2026-12-15-drawn/notes.md", "measurements/2026-12-15-batch-4.md"):
        (records / path).parent.mkdir(parents=True, exist_ok=True)
        (records / path).write_text("# Of the kitchen\n")
    found = spec_record_files.files(spec_pages.Shop(tmp_path))
    assert {name: kind for name, (kind, _) in found.items()} == {
        "2026-12-15-plain": "record", "2026-12-15-drawn": "record", "2026-12-15-drawn/plan-1": "record",
        "2026-12-15-batch-4": "measurement"}


def test_json_gives_the_part_and_the_command_of_the_next(shop):
    said = json.loads(work(shop, "show", "epic-16", "--json").stdout)["content"]
    assert (said["part"], said["next"]) == (1, "shop work show epic-16 --part 2") and said["parts"] > 1
    last = json.loads(work(shop, "show", "epic-16", "--part", str(said["parts"]), "--json").stdout)["content"]
    assert last["next"] is None and P.LONG["epic-16"](layout.default(shop)).read_text().endswith(last["text"])


def test_an_item_is_given_as_its_fields_in_json_and_as_its_view_in_parts(shop):
    assert json.loads(work(shop, "show", "i11", "--json").stdout)["content"]["item"]["id"] == "i11"
    part = json.loads(work(shop, "show", "i11", "--part", "1", "--json").stdout)["content"]
    assert part["text"].startswith('i11 "A long item"')


def test_the_notice_of_a_searched_listing_keeps_the_search(shop):
    done = work(shop, "listing", "records", "--search", "the cupboard's; again")
    assert P.names(done.stdout) == [] and done.outcome == "returned"
    done = work(shop, "listing", "records", "--search", "cupboard painted")
    assert P.NOTICE.search(done.stdout)[3] == "shop work listing records --search 'cupboard painted' --part 2"


def test_a_listing_gives_the_newest_first_with_their_first_words(shop):
    lines = work(shop, "listing", "records").stdout.splitlines()
    assert lines[0] == "2026-12-14-batch-4  2026-12-14  Measurement of batch-4"
    assert lines[1] == "2026-12-14-a-record  2026-12-14  What the kitchen holds"
    assert work(shop, "listing", "handoffs").stdout.startswith("handoff-8  2026-12-12  The drawer is next.\nhandoff-1699  ")


def test_a_listing_says_which_file_cannot_be_read(tmp_path):
    P.P.write(tmp_path)
    (layout.default(tmp_path).quotes / "7.md").write_bytes(b"\xff\xfe")
    assert "quote-7  -  (its file cannot be read)" in work(tmp_path, "listing", "quotes").stdout.splitlines()


@pytest.mark.parametrize("text", ["a", "a" * 30000, "a" * 30001, "a" * 100000, "word " * 20000, "line of it\n" * 9000])
def test_the_parts_make_the_text_and_each_fits(text):
    first = spec_text_parts.answer(text, "shop work show epic-1")
    parts = [spec_text_parts.answer(text, "shop work show epic-1", n + 1) for n in range(first.count)]
    assert "".join(part.text for part in parts) == text and (first.count == 1) == (len(text) <= 30000)
    assert all(len(part.shown()) <= 30000 for part in parts)
    assert all(part.text[-1] == text[-1] for part in parts)     # cut after a line, else after a word
