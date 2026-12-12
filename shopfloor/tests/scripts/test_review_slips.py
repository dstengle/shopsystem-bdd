"""The slips of a review's reply (review-guarantees r19-r21, i1494): `work batch reviewed` refuses a reply once, naming
every slip in it, a place the batch's proposed change does not hold among them (batch_place), so that the reviewer
mends them in one turn; nothing is recorded."""
import batch_findings
import batch_place
import batch_plan
import batch_reviewed
import pytest
from backlog_testing import state, work
from batch_testing import commit_on
from plumbing.shop_files import Refused
from review_testing import CLEAN, FIX_NOW_B1, findings, ok, published, scratch


@pytest.fixture
def briefed(batch_repo):
    published(batch_repo)
    ok(work(batch_repo, "batch", "brief", "batch-1"))
    return batch_repo


def refusal(repo, text, k=1):
    """The refusal of the batch's conclude over the reply `text`, its reason and the reply it names checked."""
    findings(repo, k).write_text(text)
    before = state(repo)
    with pytest.raises(Refused) as refused:
        batch_reviewed.reviewed(repo, "batch-1")
    assert state(repo) == before and batch_plan.find(repo, "batch-1").status == "in-review"
    assert refused.value.reason == batch_findings.OUTSIDE
    assert refused.value.names[0] == "file:%s" % (scratch(repo, k) / "findings.md")
    return refused.value


def named(refused, kind):
    return [n[len(kind) + 1:] for n in refused.names if n.startswith(kind + ":")]


MANY = """Here is my review.

## Findings

### Important fix now: the code is wrong
- item: b1 Abandon
- where: src/b1.txt:1
The line is not met.

### a heading with no grade
- item: -

## Notes

## Earlier findings
- f9: done
"""
SLIPS = ["a line before the first `## ` section: Here is my review.", "## Notes is not a section", "## Verdict is missing",
         "the heading '### a heading with no grade'", "the line '- item: b1 Abandon' is not", "is not `- where: <value>`",
         "the line '- f9: done' is not", "the code is wrong: a fix now finding names - item: -",
         "names f9, which is not an open finding"]


@pytest.mark.requirement("review-guarantees#r19")
def test_every_slip_of_a_reply_is_named_at_once(briefed):
    refused = refusal(briefed, MANY)
    slips = named(refused, "slip")
    assert len(slips) == len(SLIPS) and all(want in slip for want, slip in zip(SLIPS, slips)), slips
    assert all("\n- %s" % slip in str(refused) for slip in slips), str(refused)


def test_a_none_with_a_reason_is_a_slip(briefed):
    [slip] = named(refusal(briefed, CLEAN.replace("None.", "None: all is well.")), "slip")
    assert "None: all is well." in slip and "`None.` alone" in slip


@pytest.mark.requirement("review-guarantees#r20")
@pytest.mark.parametrize("where, place", [("notes.py:64", "notes.py:64"), ("src/b1.txt:9", "src/b1.txt:9"),
                                          ("src/b1.txt:1, notes.py:4-8", "notes.py:4-8"), ("notes.py", "notes.py")])
def test_a_place_the_proposed_change_does_not_hold_is_named_with_its_finding(briefed, where, place):
    refused = refusal(briefed, FIX_NOW_B1.replace("src/b1.txt:1", where))
    assert named(refused, "review finding") == ["abandon leaves the initiative started"]
    assert named(refused, "place") == [place] and len(named(refused, "slip")) == 1


@pytest.mark.parametrize("where", ["src/b1.txt:1", "./src/b1.txt:1-3", "`src/b1.txt:1`", "src/b1.txt", "{tree}/src/b1.txt:1",
                                   "-"])
def test_a_place_the_proposed_change_holds_is_concluded(briefed, where):
    findings(briefed).write_text(FIX_NOW_B1.replace("src/b1.txt:1", where.replace(
        "{tree}", str(scratch(briefed).parent / "batch-1"))))
    assert len(batch_reviewed.reviewed(briefed, "batch-1").findings) == 2


def test_a_re_review_s_place_is_held_by_the_whole_proposed_change(briefed):
    """The batch's base to its head, not only the fix its brief gives to read."""
    findings(briefed).write_text(FIX_NOW_B1)
    batch_reviewed.reviewed(briefed, "batch-1")
    commit_on(briefed, "batch-1-b1", "src/fix.txt", "fixed\n", "fix b1\n\nItem: b1\nFinding: f1")
    ok(work(briefed, "batch", "review", "batch-1"))
    ok(work(briefed, "batch", "brief", "batch-1"))
    assert "src/b1.txt" not in (scratch(briefed, 2) / "change.diff").read_text()
    findings(briefed, 2).write_text(FIX_NOW_B1.replace("fix now", "observation") + "\n## Earlier findings\n- f1: fixed\n")
    assert batch_reviewed.reviewed(briefed, "batch-1").result == "clean"


@pytest.mark.requirement("review-guarantees#r21")
@pytest.mark.parametrize("item", ["-", "b9"])
def test_a_finding_to_fix_now_that_cites_no_item_in_the_batch_is_named(briefed, item):
    refused = refusal(briefed, FIX_NOW_B1.replace("- item: b1", "- item: %s" % item))
    assert named(refused, "review finding") == ["abandon leaves the initiative started"]
    [slip] = named(refused, "slip")
    assert "- item: %s" % item in slip


DIFF = """diff --git a/p/old.py b/p/new.py
similarity index 90%
rename from p/old.py
rename to p/new.py
--- a/p/old.py
+++ b/p/new.py
@@ -10,7 +10,2 @@ def f():
 kept
--- a/p/not-a-file.py
 kept
@@ -40 +35,2 @@
-one
+two
+three
diff --git a/p/made.py b/p/made.py
new file mode 100644
--- /dev/null
+++ b/p/made.py
@@ -0,0 +1,2 @@
+a
+b
"""


def test_the_hunks_of_a_change_are_read_on_either_side_under_both_names():
    """A removed line has only its number before the change; a hunk's own line is never read as a file's name."""
    moved = [(10, 16), (10, 11), (40, 40), (35, 36)]
    assert batch_place.hunks(DIFF) == {"p/old.py": moved, "p/new.py": moved, "p/made.py": [(1, 2)]}


def test_a_path_is_told_from_the_repository_s_top_or_from_the_context_folder():
    change = batch_place.Change(None, None, None)
    change.folders, change.hunks = ("/t/batch-1", "/t", "p"), batch_place.hunks(DIFF)
    assert change.unheld("p/made.py:2, made.py:1, /t/batch-1/p/made.py:2, /t/p/made.py:2") == []
    assert change.unheld("made.py:3, b.py:1") == ["made.py:3", "b.py:1"]
