"""`work batch reviewed` (capability pr-review r5, r7; workflow simplification plan 5, D10, D12, D13): the reply
`pr-reviewer` gave for the batch's next review, recorded.

Under the lock: the batch is `in-review` on its base and the batch branch is still at the brief's `Head:`. The reply
is read from the pr-reviewer dispatch's transcript, the one `--reply` names, else the newest of the session's store
whose prompt names the brief (review_reply, b697: the relay to the session escapes `<` `>` `&`); the findings file
only when no transcript is found. It parses against the batch's items, its open findings and the places its proposed
change holds (batch_place), and is refused once with every slip in it (review-guarantees r19-r21). The record
`.shop/batches/<n>/review-<k>.md` is rendered in the review's scratch directory and posted on the pull request
(`gh pr comment --body-file`); a clean review marks the pull request ready (`gh pr ready`). Last, the batch is
`building` while a finding is open, else `awaiting-merge`, committed on the base with the record. A gh that fails is
refused with nothing committed."""
from pathlib import Path

import backlog_items
import batch_brief
import batch_findings
import batch_place
import batch_plan
import batch_refusals
import review_reply
from batch_findings import Review
from batch_git import current_branch, git, locked
from plumbing import batch_gh, shop_files
from plumbing.shop_files import Refused

COMMAND = "work batch reviewed"


def _batch(root, name):
    batch = batch_plan.find(root, name)
    branch = current_branch(root)
    if branch != batch.base:
        raise Refused("%s: %s is built from %s; run it on %s, not %s" % (
            COMMAND, batch.name, batch.base, batch.base, branch or "a detached HEAD"))
    if batch.status != "in-review":
        raise Refused("%s: %s is %s; %s takes a batch that is in-review, after shop work batch brief and pr-reviewer" % (
            COMMAND, batch.name, batch.status, COMMAND))
    return batch


def _label(root, finding):
    try:
        return backlog_items.label(backlog_items.find(root, finding.item))
    except Refused:
        return finding.item


def _open_after(review, before):
    still = [f for f in before if not batch_findings.fixed(review.earlier.get(f.fid, ""))]
    return still + [f for f in review.findings if f.triage == "fix now"]


def _reply(root, batch, where, transcript):
    """(the reply's text, where it was read): the transcript named, else the one found in the store, else the
    findings file (b697)."""
    path = transcript or review_reply.found(root, where / "brief.md")
    if path:
        return review_reply.reply(Path(path), COMMAND), str(path)
    path = where / "findings.md"
    if not path.is_file():
        raise Refused("%s: %s has no findings file %s and no transcript of pr-reviewer names its brief; run shop work "
                      "batch brief %s, then the pr-reviewer agent on its brief %s, and give its transcript with --reply"
                      % (COMMAND, batch.name, path, batch.name, where / "brief.md"))
    return path.read_text(encoding="utf-8", errors="replace"), str(path)


def reviewed(root, name, transcript=None):
    """The review recorded (D12), its reply read from `transcript` or as `_reply` finds it; a refusal kept as one of
    the batch's refused concludes in a row, a conclude done forgetting them (batch_refusals' `concluding`, r381, r382)."""
    with batch_refusals.concluding(root, name):
        return _reviewed(root, name, transcript)


def _reviewed(root, name, transcript):
    with locked(root):
        batch = _batch(root, name)
        done = batch_findings.reviews(root, batch.name)
        k = len(done) + 1
        where = batch_findings.scratch(root, batch.name, k)
        head = git(root, "rev-parse", batch.branch).stdout.strip()
        if not (where / "brief.md").is_file():
            raise Refused("%s: %s has no brief %s; run shop work batch brief %s, then the pr-reviewer agent on it" % (
                COMMAND, batch.name, where / "brief.md", batch.name))
        if batch_brief.head_of(where / "brief.md", COMMAND) != head:
            raise Refused("%s: %s: the batch branch moved since the brief; run shop work batch brief %s again" % (
                COMMAND, batch.name, batch.name))
        text, source = _reply(root, batch, where, transcript)
        items = {t.item: backlog_items.find(root, t.item) for t in batch.tasks}
        in_batch = {n for n, i in items.items() if i.status == "in-batch"}
        before, unnamed = batch_findings.open_findings(root, batch.name), []
        try:
            verdict, found, earlier = batch_findings.parse_findings(
                text, source, set(items), in_batch, {f.fid for f in before}, unnamed,
                batch_place.Change(root, batch, head))
        except Refused as refused:
            raise Refused("%s: %s: %s" % (COMMAND, batch.name, refused), reason=refused.reason,
                          names=refused.names) from None
        first = batch_findings.next_fid(root, batch.name)
        for m, finding in enumerate(found, first):
            finding.fid = "f%d" % m
        review = Review(number=k, batch=batch.name,
                        ident="review/%s/%s/review-%d" % (shop_files.context_path(root), batch.name, k),
                        pull_request=batch.pull_request, head=head,
                        range="%s..%s" % (done[-1].head if done else batch.forked_from, head),
                        result="fix-now", verdict=verdict, findings=found, earlier=earlier, unnamed=unnamed)
        still = _open_after(review, before)
        review.result = "fix-now" if still else "clean"
        text, body = batch_findings.render(review), where / ("review-%d.md" % k)
        body.write_text(text, encoding="utf-8")
        batch_gh.gh(root, "pr", "comment", batch.pull_request, "--body-file", str(body),
                    command=COMMAND)
        if not still:
            batch_gh.gh(root, "pr", "ready", batch.pull_request, command=COMMAND)
        batch.status = "building" if still else "awaiting-merge"
        said = "; open %s" % ", ".join("%s %s" % (f.fid, _label(root, f)) for f in still) if still else ""
        batch_plan.commit(root, batch, [], "%s: %s review %d -> %s%s" % (COMMAND, batch.name, k, batch.status, said),
                          files={batch_findings.rel_of(root, batch.name, k): text})
        return review


def notices(review):
    """A line for each finding kept with no item, as it named an item outside the batch (review-guarantees r14)."""
    return ['%s %s %s names - item: %s, not an item of the batch; kept with no item' % (
        f.fid, f.grade, batch_findings.quoted(f.title), item) for f, item in review.unnamed]


def said(root, review):
    """What `work batch reviewed` prints (D12), right after it: the findings still open, after a notice of each finding
    kept with no item."""
    return "\n".join(notices(review) + [_still(root, review)])


def _still(root, review):
    still = batch_findings.open_findings(root, review.batch)
    fix = sum(f.triage == "fix now" for f in review.findings)
    count = "%d finding%s" % (len(review.findings), "" if len(review.findings) == 1 else "s")
    if not still:
        return "%s review %d: %s -> awaiting-merge; the pull request %s is ready for the person's merge" % (
            review.batch, review.number, count, review.pull_request)
    lines = ["%s review %d: %s, %d fix now -> building" % (review.batch, review.number, count, fix)]
    lines += ["  open %s %s %s %s: %s" % (f.fid, f.grade, _label(root, f), f.where or "-", f.title) for f in still]
    return "\n".join(lines)


def status_line(root, batch):
    """`reviews: none`, or `reviews: <k>, last <result>; open f3 b2 "..."` (D15)."""
    done = batch_findings.reviews(root, batch.name)
    if not done:
        return "reviews: none"
    still = batch_findings.open_findings(root, batch.name)
    return "reviews: %d, last %s%s" % (len(done), done[-1].result, "; open %s" % ", ".join(
        "%s %s" % (f.fid, _label(root, f)) for f in still) if still else "")


def as_json(root, batch):
    return {"reviews": [{"review": r.number, "result": r.result, "findings": [f.fid for f in r.findings]}
                        for r in batch_findings.reviews(root, batch.name)],
            "open": [f.fid for f in batch_findings.open_findings(root, batch.name)]}
