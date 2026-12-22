"""A review finding's status, open, corrected or fixed (batches r286-r288, r316, r317, i1316, i1379, decision 0190):
every finding of a batch's reviews, read whole with its status, never only the open ones. A finding is open when
raised; an implementer's correction sets it to corrected: the correction completes with a commit on the finding's
item's branch after the last review citing it (`Finding: f<m>`, as the implementer commits it; an amendment
of the item that cites it corrects nothing until the finding's correction completes, i1820). A later review that says it is `fixed` confirms it, and its conclusion sets it to fixed. A finding a
later review says is `not fixed` is open again until its next correction."""
import batch_findings
import batch_fix

STATUSES = ("open", "corrected", "fixed")


def statuses(root, batch):
    """[{finding, title, item, triage, status}] of every finding of the batch's reviews, by its number."""
    done = batch_findings.reviews(root, batch.name)
    if not done:
        return []
    found, fixed = {}, set()
    for review in done:
        for fid, said in review.earlier.items():
            (fixed.add if batch_findings.fixed(said) else fixed.discard)(fid)
        found.update({f.fid: f for f in review.findings})
    cited = batch_fix.corrections(root, batch)
    return [{"finding": f.fid, "title": f.title, "item": f.item, "triage": f.triage,
             "status": "fixed" if f.fid in fixed else "corrected" if cited.get(f.fid) else "open"}
            for f in sorted(found.values(), key=lambda f: int(f.fid[1:]))]
