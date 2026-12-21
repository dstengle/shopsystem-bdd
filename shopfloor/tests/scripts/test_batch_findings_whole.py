"""The review findings of a batch read whole (review-guarantees r25-r31, i1792): `work batch read-findings <batch>`
returns every open finding of the batch's reviews, or with `--finding f<n>` that one, open or not, each in the read
object form with its text and the excerpt of its place as the batch's branch holds the file; a finding the batch does
not hold is refused, naming it, and nothing is changed."""
import json

import batch_findings_whole
import batch_plan
import pytest
from backlog_testing import state, work
from batch_templates import templated
from batch_testing import commit_on
from review_testing import CLEAN, URL, findings, ok, published
from test_batch_fix_loop import fix, reviewing

TITLE = "abandon leaves the initiative started"
TEXT = "The line says `abandoned`; the code writes `started`."
EXCERPT = "src/b1.txt on batch-1:\n1: abandoned"


@pytest.fixture
def reviewed(batch_repo):
    """batch-1 `building` after review 1, its f1 (fix now, b1, src/b1.txt:1) and f2 (observation, no place) open."""
    templated(batch_repo, "fixing", reviewing)
    return batch_repo


def read(repo, *args):
    """The findings the command returns, nothing changed by it."""
    before = state(repo)
    done = ok(work(repo, "batch", "read-findings", "batch-1", *args, "--json"))
    found = json.loads(done.stdout)
    assert found["outcome"] == "returned" and state(repo) == before, found
    return found["content"]["review findings"]


@pytest.mark.requirement("review-guarantees#r25")
def test_a_batch_s_findings_give_each_open_finding_whole_with_its_text(reviewed):
    f1, f2 = read(reviewed)
    want = {"id": "f1", "kind": "review finding", "grade": "Important", "triage": "fix now", "status": "open",
            "title": TITLE, "in": ["review-1"], "on": [URL], "cites": ["b1"], "place": "src/b1.txt:1",
            "finding text": TEXT}
    assert {k: f1.get(k) for k in want} == want, f1
    assert (f2["id"], f2["status"], f2["cites"], f2["place"], f2["finding text"]) == ("f2", "open", [], None, "A note.")


@pytest.mark.requirement("review-guarantees#r26")
def test_a_batch_s_findings_give_the_excerpt_of_each_place(reviewed):
    f1, f2 = read(reviewed)
    assert f1["excerpt"] == EXCERPT and f2["excerpt"] is None, (f1, f2)


@pytest.mark.requirement("review-guarantees#r27")
def test_a_batch_s_findings_leave_out_one_that_is_not_open(reviewed):
    fix(reviewed)       # a commit citing f1 corrects it
    assert [f["id"] for f in read(reviewed)] == ["f2"]


@pytest.mark.requirement("review-guarantees#r28")
def test_a_batch_with_no_open_finding_gives_none_and_says_so(batch_repo):
    published(batch_repo)
    assert read(batch_repo) == []       # no review yet
    ok(work(batch_repo, "batch", "brief", "batch-1"))
    findings(batch_repo).write_text(CLEAN)
    ok(work(batch_repo, "batch", "reviewed", "batch-1"))
    assert read(batch_repo) == []
    assert "batch-1 has no open review finding" in ok(work(batch_repo, "batch", "read-findings", "batch-1")).stdout


@pytest.mark.requirement("review-guarantees#r29")
def test_one_finding_is_given_whole_with_its_text_open_or_not(reviewed):
    [f1] = read(reviewed, "--finding", "f1")
    assert (f1["id"], f1["status"], f1["finding text"]) == ("f1", "open", TEXT), f1
    fix(reviewed)
    [f1] = read(reviewed, "--finding", "f1")
    assert (f1["id"], f1["kind"], f1["status"], f1["title"], f1["in"], f1["cites"], f1["finding text"]) == (
        "f1", "review finding", "corrected", TITLE, ["review-1"], ["b1"], TEXT), f1


@pytest.mark.requirement("review-guarantees#r30")
def test_one_finding_is_given_with_the_excerpt_of_its_place(reviewed):
    [f1] = read(reviewed, "--finding", "f1")
    assert f1["excerpt"] == EXCERPT, f1


@pytest.mark.requirement("review-guarantees#r31")
def test_a_finding_the_batch_does_not_hold_is_refused_naming_it(reviewed):
    before = state(reviewed)
    done = work(reviewed, "batch", "read-findings", "batch-1", "--finding", "f9", "--json")
    found = json.loads(done.stdout)
    assert found["outcome"] == "refused" and found["errors"] == [
        {"reason": "review finding outside the batch", "names": ["review finding:f9"]}], found
    assert state(reviewed) == before


def test_a_finding_read_as_text_says_all_a_fixer_needs(reviewed):
    said = ok(work(reviewed, "batch", "read-findings", "batch-1", "--finding", "f1")).stdout
    assert ("### f1 Important fix now: %s\n- status: open\n- item: b1 \"Abandon\"\n- where: src/b1.txt:1\n"
            "- review: review-1\n%s\n\n%s\n" % (TITLE, TEXT, EXCERPT)) in said, said


def test_an_excerpt_is_the_line_and_three_on_each_side_as_the_batch_s_branch_holds_them(reviewed):
    commit_on(reviewed, "batch-1", "src/long.txt", "".join("l%d\n" % n for n in range(1, 21)), "long\n\nItem: b1")
    batch = batch_plan.find(reviewed, "batch-1")

    def excerpt(where):
        return batch_findings_whole.Excerpts(reviewed, batch).of(where)
    assert excerpt("src/long.txt:10") == "src/long.txt on batch-1:\n" + "\n".join(
        "%2d: l%d" % (n, n) for n in range(7, 14))
    assert excerpt("src/long.txt:19-20").splitlines()[1:] == ["%d: l%d" % (n, n) for n in range(16, 21)]
    assert excerpt("src/long.txt:2, src/b1.txt:1").count(" on batch-1:") == 2
    for none in (None, "src/long.txt", "src/long.txt:99", "src/gone.txt:1", "src:1"):
        assert excerpt(none) is None, none
