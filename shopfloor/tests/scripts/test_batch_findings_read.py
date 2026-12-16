"""A reply read alone in the findings form (review-guarantees r23, r24, i1658): `work batch findings --reply <file>`
returns the triage and the place of each review finding of a reply in the form, and refuses one out of it, naming the
reply and every slip in it at once with the `reply outside the findings form` reason."""
import json

import pytest
from backlog_testing import state, work
from review_testing import FIX_NOW_B1

OUT = """Here is my review.

## Findings

### a heading with no grade
- item: -
"""


def read(repo, text):
    reply = repo / "reply.md"
    reply.write_text(text)
    return reply, work(repo, "batch", "findings", "--reply", str(reply), "--json")


@pytest.mark.requirement("review-guarantees#r23")
def test_a_reply_in_the_findings_form_gives_the_triage_and_place_of_each_finding(backlog_repo):
    _, done = read(backlog_repo, FIX_NOW_B1)
    found = json.loads(done.stdout)
    assert done.returncode == 0 and found["outcome"] == "returned", done.stdout + done.stderr
    assert [(f["triage"], f["where"]) for f in found["content"]["findings"]] == [
        ("fix now", "src/b1.txt:1"), ("observation", None)], found


def test_a_reply_read_as_text_prints_each_finding_with_its_triage_and_place(backlog_repo):
    reply = backlog_repo / "reply.md"
    reply.write_text(FIX_NOW_B1)
    done = work(backlog_repo, "batch", "findings", "--reply", str(reply))
    assert done.returncode == 0, done.stderr
    assert "fix now: abandon leaves the initiative started (src/b1.txt:1)" in done.stdout, done.stdout
    assert "observation: the message could name the initiative (-)" in done.stdout, done.stdout


@pytest.mark.requirement("review-guarantees#r24")
def test_a_reply_outside_the_findings_form_is_refused_naming_every_slip(backlog_repo):
    before = state(backlog_repo)
    reply, done = read(backlog_repo, OUT)
    found = json.loads(done.stdout)
    assert done.returncode != 0 and found["outcome"] == "refused", done.stdout + done.stderr
    [error] = found["errors"]
    assert error["reason"] == "reply outside the findings form", error
    slips = [n for n in error["names"] if n.startswith("slip:")]
    assert error["names"][0] == "file:%s" % reply and len(slips) == 4, error
    assert any("a line before the first" in s for s in slips) and any("## Verdict is missing" in s for s in slips)
    assert any("'### a heading with no grade'" in s for s in slips), slips
    assert any("is not `- where: <value>`" in s for s in slips), slips
    reply.unlink()
    assert state(backlog_repo) == before


def test_a_reply_that_is_not_there_is_refused_naming_it(backlog_repo):
    done = work(backlog_repo, "batch", "findings", "--reply", str(backlog_repo / "none.md"), "--json")
    found = json.loads(done.stdout)
    assert found["outcome"] == "refused" and "none.md" in json.dumps(found["errors"]), found
