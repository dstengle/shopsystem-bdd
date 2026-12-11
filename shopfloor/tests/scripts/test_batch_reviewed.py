"""`work batch reviewed` (workflow simplification plan 5, Task 3, D10, D12, D13, D15): the findings file recorded
under `.shop/batches/<n>/`, posted on the pull request, and the batch set `building` by a fix-now finding or
`awaiting-merge` by a clean review, whose pull request is marked ready for the person's merge; the reply read from the
pr-reviewer dispatch's transcript, so the review keeps it as given though the relayed findings file is escaped (b697)."""
import datetime
import json

import backlog_items
import batch_findings
import batch_plan
import measure_batch_read
import pytest
import shop_run
from backlog_testing import git, state, work
from batch_testing import commit_on, gh_calls
from review_testing import (
    CLEAN,
    FIX_NOW_B1,
    URL,
    findings,
    head,
    ok,
    published,
    scratch,
)


@pytest.fixture
def briefed(batch_repo):
    published(batch_repo)
    ok(work(batch_repo, "batch", "brief", "batch-1"))
    return batch_repo


def reviewed(repo, text):
    findings(repo).write_text(text)
    return work(repo, "batch", "reviewed", "batch-1")


def record(repo, k=1):
    rel = batch_findings.rel_of(repo, "batch-1", k)
    return batch_findings.parse((repo / rel).read_text(), rel)


@pytest.mark.requirement("review-guarantees#r6")
def test_r13_a_fix_now_finding_sends_the_batch_back_to_building(briefed, batch_outside):
    done = ok(reviewed(briefed, FIX_NOW_B1))
    assert batch_plan.find(briefed, "batch-1").status == "building"
    assert git(briefed, "show", "--name-only", "--format=", "HEAD").split() == [
        ".shop/batches/1/plan.md", ".shop/batches/1/review-1.md"]
    assert git(briefed, "log", "-1", "--format=%s").strip() == (
        'work batch reviewed: batch-1 review 1 -> building; open f1 b1 "Abandon"')
    r = record(briefed)
    assert r.result == "fix-now" and [f.fid for f in r.findings] == ["f1", "f2"] and r.head == head(briefed)
    calls = gh_calls(batch_outside)
    assert calls[-1][:3] == ["pr", "comment", URL] and calls[-1][3] == "--body-file"
    assert not [c for c in calls if c[:2] == ["pr", "ready"]]
    assert done.stdout.splitlines() == [
        "batch-1 review 1: 2 findings, 1 fix now -> building",
        '  open f1 Important b1 "Abandon" src/b1.txt:1: abandon leaves the initiative started']


@pytest.mark.requirement("review-guarantees#r8")
def test_r15_a_clean_review_awaits_the_merge(briefed, batch_outside):
    done = ok(reviewed(briefed, CLEAN))
    assert batch_plan.find(briefed, "batch-1").status == "awaiting-merge"
    assert record(briefed).result == "clean" and gh_calls(batch_outside)[-1] == ["pr", "ready", URL]
    assert done.stdout.strip() == ("batch-1 review 1: 0 findings -> awaiting-merge; the pull request %s is ready for "
                                   "the person's merge" % URL)
    git(briefed, "merge", "-q", "--no-ff", "batch-1", "-m", "merge the pull request")
    (batch_outside / "gh-state.json").write_text(json.dumps(
        {URL: {"state": "MERGED", "mergeCommit": {"oid": head(briefed, "HEAD")}}}))
    ok(work(briefed, "batch", "merged", "batch-1"))
    assert [backlog_items.find(briefed, n).status for n in ("b1", "b2")] == ["delivered", "delivered"]


def test_reviewed_refuses_a_batch_that_is_building(briefed):
    ok(reviewed(briefed, FIX_NOW_B1))
    again = work(briefed, "batch", "reviewed", "batch-1")
    assert again.returncode == 1 and "work batch reviewed: batch-1 is building" in again.stderr, again.stderr


def test_reviewed_refuses_without_a_findings_file(briefed):
    before = state(briefed)
    done = work(briefed, "batch", "reviewed", "batch-1")
    assert done.returncode == 1 and str(scratch(briefed) / "brief.md") in done.stderr and "pr-reviewer" in done.stderr
    assert state(briefed) == before


MALFORMED = {"grade": FIX_NOW_B1.replace("### Important fix now", "### Major fix now"),
             "triage": FIX_NOW_B1.replace("### Important fix now", "### Important later"),
             "item": FIX_NOW_B1.replace("- item: b1", "- item: b9")}


@pytest.mark.parametrize("case", sorted(MALFORMED))
def test_reviewed_refuses_a_malformed_findings_file(briefed, batch_outside, case):
    """Review Focus 1."""
    before, calls = state(briefed), gh_calls(batch_outside)
    done = reviewed(briefed, MALFORMED[case])
    assert done.returncode == 1 and "findings.md" in done.stderr, done.stderr
    assert done.stderr.startswith("work batch reviewed: batch-1: "), done.stderr
    assert state(briefed) == before and gh_calls(batch_outside) == calls
    assert batch_plan.find(briefed, "batch-1").status == "in-review"


def test_reviewed_refuses_without_a_brief(briefed):
    """Review M6: a findings file with no brief is refused as that, not as a moved branch."""
    (scratch(briefed) / "brief.md").unlink()
    before = state(briefed)
    done = reviewed(briefed, CLEAN)
    assert done.returncode == 1 and "has no brief %s" % (scratch(briefed) / "brief.md") in done.stderr, done.stderr
    assert "moved" not in done.stderr and "run shop work batch brief batch-1" in done.stderr
    assert state(briefed) == before


def test_one_finding_is_said_in_the_singular(briefed):
    """Review M4."""
    one = CLEAN.replace("None.", "### Minor observation: a note\n- item: -\n- where: -\nA note.")
    assert ok(reviewed(briefed, one)).stdout.startswith("batch-1 review 1: 1 finding -> awaiting-merge")


def test_reviewed_refuses_a_stale_brief(briefed, batch_outside):
    """Review Focus 2."""
    commit_on(briefed, "batch-1", "src/late.txt", "late\n", "late\n\nItem: b1")
    before, calls = state(briefed), gh_calls(batch_outside)
    done = reviewed(briefed, CLEAN)
    assert done.returncode == 1 and "work batch brief" in done.stderr, done.stderr
    assert state(briefed) == before and gh_calls(batch_outside) == calls
    assert not (briefed / batch_findings.rel_of(briefed, "batch-1", 1)).exists()


@pytest.mark.parametrize("fail, text", [("pr comment", FIX_NOW_B1), ("pr ready", CLEAN)], ids=["comment", "ready"])
def test_a_failing_gh_records_nothing(briefed, monkeypatch, fail, text):
    """Review Focus 5."""
    monkeypatch.setenv("STUB_GH_FAIL", fail)
    before = state(briefed)
    done = reviewed(briefed, text)
    assert done.returncode == 1 and "gh %s failed" % fail in done.stderr, done.stderr
    assert batch_plan.find(briefed, "batch-1").status == "in-review" and state(briefed) == before
    assert not (briefed / batch_findings.rel_of(briefed, "batch-1", 1)).exists()
    monkeypatch.delenv("STUB_GH_FAIL")
    ok(work(briefed, "batch", "reviewed", "batch-1"))
    assert (briefed / batch_findings.rel_of(briefed, "batch-1", 1)).is_file()


def test_model_check_takes_the_review_record(briefed):
    ok(reviewed(briefed, FIX_NOW_B1))
    done = shop_run.run("spec", "--root", briefed, "check", timeout=120)
    assert "file problems" in done.stdout, done.stdout + done.stderr
    assert "review-1.md" not in done.stdout + done.stderr


def test_status_shows_the_reviews(briefed):
    assert "reviews: none" in ok(work(briefed, "batch", "status", "batch-1")).stdout
    ok(reviewed(briefed, FIX_NOW_B1))
    said = ok(work(briefed, "batch", "status", "batch-1")).stdout
    assert 'reviews: 1, last fix-now; open f1 b1 "Abandon"' in said
    data = json.loads(ok(work(briefed, "batch", "status", "batch-1", "--json")).stdout)["content"]["batch"]
    review = data["reviews"][0]                                # in the read object form (r301-r309) besides
    assert len(data["reviews"]) == 1, data["reviews"]
    assert {k: review[k] for k in ("review", "result", "findings")} == {
        "review": 1, "result": "fix-now", "findings": ["f1", "f2"]}
    assert review["id"] == "review-1" and review["kind"] == "review" and review["holds"] == ["f1", "f2"], review
    assert data["open"] == ["f1"]


REPLY = FIX_NOW_B1.replace("abandon leaves the initiative started", "abandon leaves <b>started</b> & open")
ESCAPED = REPLY.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


@pytest.fixture
def relayed(briefed, tmp_path, monkeypatch):
    """The briefed batch with a store of its own and the findings file a driver saved of the relayed reply: `<` `>`
    `&` escaped (b697)."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "store"))
    (scratch(briefed) / "findings.md").write_text(ESCAPED)
    return briefed


def dispatch(repo, agent, prompt, reply, kind="shopsystem-bdd:pr-reviewer", session="s-1"):
    """A subagent's transcript and meta file in the store's project directory of `repo`: its prompt and its reply,
    started now, after the brief, and finished (b1005)."""
    where = measure_batch_read.project_dir(repo) / session / "subagents"
    where.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now(datetime.UTC).isoformat()
    rows = [{"type": "user", "agentId": agent, "sessionId": session, "timestamp": now,
             "message": {"role": "user", "content": prompt}},
            {"type": "assistant", "agentId": agent, "sessionId": session, "timestamp": now,
             "message": {"role": "assistant", "id": "m-%s" % agent, "content": [{"type": "text", "text": reply}],
                         "usage": {"output_tokens": 9}}}]
    path = where / ("agent-%s.jsonl" % agent)
    path.write_text("".join(json.dumps(row) + "\n" for row in rows))
    (where / ("agent-%s.meta.json" % agent)).write_text(json.dumps({"agentType": kind, "finished": True}))
    return path


def kept_title(repo):
    rel = batch_findings.rel_of(repo, "batch-1", 1)
    return batch_findings.parse((repo / rel).read_text(), rel).findings[0].title


@pytest.mark.requirement("review-guarantees#r13")
def test_the_review_keeps_the_reply_of_the_dispatch_that_names_the_brief(relayed):
    brief = str((scratch(relayed) / "brief.md").resolve())
    dispatch(relayed, "a1", brief, REPLY)
    dispatch(relayed, "a2", "/elsewhere/batch-9-review-1/brief.md", FIX_NOW_B1)
    dispatch(relayed, "a3", brief, FIX_NOW_B1, kind="general-purpose")
    ok(work(relayed, "batch", "reviewed", "batch-1"))
    assert kept_title(relayed) == "abandon leaves <b>started</b> & open"


@pytest.mark.requirement("review-guarantees#r13")
def test_the_review_keeps_the_reply_of_the_transcript_named(relayed, tmp_path):
    path = dispatch(relayed, "a1", "a brief somewhere", REPLY, session="other")
    ok(work(relayed, "batch", "reviewed", "batch-1", "--reply", str(path)))
    assert kept_title(relayed) == "abandon leaves <b>started</b> & open"


def test_with_no_transcript_the_findings_file_is_read(relayed):
    ok(work(relayed, "batch", "reviewed", "batch-1"))
    assert kept_title(relayed) == "abandon leaves &lt;b&gt;started&lt;/b&gt; &amp; open"


def test_a_transcript_named_with_no_reply_is_refused(relayed, tmp_path):
    path = tmp_path / "empty.jsonl"
    path.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": "x"}}) + "\n")
    done = work(relayed, "batch", "reviewed", "batch-1", "--reply", str(path))
    assert done.returncode == 1 and str(path) in done.stderr, done.stderr


STRAY = CLEAN.replace("None.", "### Minor observation: a note\n- item: b1235\n- where: -\nA note.")


@pytest.mark.requirement("review-guarantees#r14")
def test_an_observation_naming_an_item_outside_the_batch_is_kept_with_no_item(briefed):
    """i1235: one wrong tag of an observation never fails the batch; the session is told of it."""
    done = ok(reviewed(briefed, STRAY))
    r = record(briefed)
    assert [(f.title, f.item) for f in r.findings] == [("a note", None)]
    assert batch_plan.find(briefed, "batch-1").status == "awaiting-merge"
    assert 'f1 Minor "a note" names - item: b1235, not an item of the batch; kept with no item' in done.stdout


def test_advance_says_the_finding_kept_with_no_item(monkeypatch):
    import batch_advance
    import batch_reviewed
    note = batch_findings.Finding("f3", "Minor", "observation", "a note", None, None, "")
    review = batch_findings.Review(1, "batch-1", "r", URL, "h", "a..h", "clean", "v", [note], unnamed=[(note, "b9")])
    monkeypatch.setattr(batch_reviewed, "reviewed", lambda root, name: review)
    assert batch_advance._reviewed(None, "batch-1", {}) == (
        'shop work batch reviewed batch-1; f3 Minor "a note" names - item: b9, not an item of the batch; kept with no item')


TITLED = FIX_NOW_B1.replace("- item: b1\n", '- item: b1 "Abandon"\n')


@pytest.mark.requirement("review-guarantees#r18")
def test_a_finding_whose_item_line_gives_the_title_after_the_id_cites_the_item(briefed):
    """i1428 (i1265 run 5 W2): `- item: b1 "Abandon"` is read as the item b1, the title after it left out."""
    ok(reviewed(briefed, TITLED))
    assert [f.item for f in record(briefed).findings] == ["b1", None]
    assert batch_plan.find(briefed, "batch-1").status == "building"


@pytest.mark.requirement("review-guarantees#r17")
@pytest.mark.parametrize("line", ['- item: b1 Abandon', '- item: "Abandon"', '- item: b1 "Abandon'])
def test_an_item_line_not_read_as_an_id_is_a_reply_outside_the_findings_form(briefed, line):
    """i1428: an item line that is neither `<id>` nor `<id> "<title>"` is refused with the reason, naming the reply."""
    before = state(briefed)
    done = reviewed(briefed, FIX_NOW_B1.replace("- item: b1\n", line + "\n"))
    assert done.returncode == 1 and "reply outside the findings form" in done.stderr, done.stderr
    assert line in done.stderr and state(briefed) == before, done.stderr
