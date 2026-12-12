"""The routing decisions of batches.run's refused concludes and of the mends they lead to (i1428, i1494, batches r381,
r382, r451-r454): `work batch reviewed` itself keeps a batch's refused concludes in a row with the reason of the latest
(batch_refusals' `concluding`, r381) and a conclude done forgets them (r382), so their lines route to no next request:
they are read, never written, here. Of a conclude refused for a reply outside the findings form (review-guarantees
r19-r21), the first refusal in a row has the review mended by the reviewer that gave the reply, told every slip the
refusal names (r451), and a second has the batch's proposed change reviewed afresh (r452); at a third no decision
routes it onward, and the run ends refused with the conclude's own reason (batch_route's r349). A review mended is
concluded (r453); a mend that fails has the change reviewed afresh (r454).

A reviewer asked again follows a conclude or a mend, which names no review brief, so the next request does (`review
brief`): its reply is kept where the brief says, for the next conclude to read."""
import batch_findings
import batch_refusals
from batch_route_build import decides, request

MENDED, REVIEWED_AGAIN = 1, 2      # the refused concludes in a row at which the review is mended, and made afresh
SLIP = "slip:"


def refusals(run):
    """{"reason", "count"} of the batch's refused concludes in a row, as `work batch reviewed` keeps them (r381)."""
    return batch_refusals.kept(run.root, batch_refusals.conclude_key(run.batch.name))


def _folder(run):
    """The review folder of the batch's next review, the one under way until its conclude is done."""
    k = len(batch_findings.reviews(run.root, run.batch.name)) + 1
    return batch_findings.scratch(run.root, run.batch.name, k).resolve()


def _again(run):
    """The batch's proposed change, its pull request, reviewed afresh on the brief already written."""
    return [request("reviews.review", batch=run.batch.name, change=run.batch.pull_request or run.batch.branch,
                    review_brief=str(_folder(run) / "brief.md"))]


@decides("reviews.conclude", "refused", "batches#r381", None)
def kept_refused(run):
    """r381: the refused conclude is kept by `work batch reviewed` as it refuses; routing takes no request of it."""


@decides("reviews.conclude", "done", "batches#r382", None)
def kept_none(run):
    """r382: a conclude done keeps no refused conclude, `work batch reviewed` forgetting them; no request of it."""


@decides("reviews.conclude", "refused", "batches#r451", "reviews.mend", reason=batch_findings.OUTSIDE,
         precondition=True)
def mend_refused(run):
    """r451: while the batch has exactly one refused conclude and its review folder a findings file that holds a
    reply, the review is mended, with every slip the refusal names."""
    reply = _folder(run) / "findings.md"
    if refusals(run)["count"] != MENDED or not (reply.is_file() and reply.read_text(
            encoding="utf-8", errors="replace").strip()):
        return None
    return [request("reviews.mend", batch=run.batch.name, review=str(reply),
                    slip=[n[len(SLIP):] for n in run.names if n.startswith(SLIP)],
                    review_brief=str(_folder(run) / "brief.md"))]


@decides("reviews.conclude", "refused", "batches#r452", "reviews.review", reason=batch_findings.OUTSIDE,
         precondition=True)
def review_again(run):
    """r452: while the batch has exactly two refused concludes, its proposed change is reviewed again."""
    return _again(run) if refusals(run)["count"] == REVIEWED_AGAIN else None


@decides("reviews.mend", "done", "batches#r453", "reviews.conclude")
def conclude_mended(run):
    """r453: a review mended, the reviewer's reply, is concluded with its batch."""
    return [request("reviews.conclude", batch=run.batch.name, review=run.reply)]


@decides("reviews.mend", "failed", "batches#r454", "reviews.review")
def review_unmended(run):
    """r454: a review whose mend fails has the batch's proposed change reviewed again."""
    return _again(run)
