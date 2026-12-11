"""The routing decisions of batches.run's refused concludes (i1428, batches r380-r382): `work batch reviewed` itself
keeps a batch's refused concludes in a row with the reason of the latest (batch_refusals' `concluding`, r381) and a
conclude done forgets them (r382), so their lines route to no next request: they are read, never written, here. A
conclude refused for a reply outside the findings form (review-guarantees r17) has the batch's proposed change
reviewed again while the batch's conclude is refused at most once in a row (r380); at the second refusal in a row no
decision routes it onward, and the run ends refused with the conclude's own reason (batch_route's r349)."""
import batch_findings
import batch_refusals
from batch_route_build import decides, request

REVIEWED_AGAIN = 1      # the refused concludes in a row up to which the proposed change is reviewed again (r380)


def refusals(run):
    """{"reason", "count"} of the batch's refused concludes in a row, as `work batch reviewed` keeps them (r381)."""
    return batch_refusals.kept(run.root, batch_refusals.conclude_key(run.batch.name))


@decides("reviews.conclude", "refused", "batches#r381", None)
def kept_refused(run):
    """r381: the refused conclude is kept by `work batch reviewed` as it refuses; routing takes no request of it."""


@decides("reviews.conclude", "done", "batches#r382", None)
def kept_none(run):
    """r382: a conclude done keeps no refused conclude, `work batch reviewed` forgetting them; no request of it."""


@decides("reviews.conclude", "refused", "batches#r380", "reviews.review", reason=batch_findings.OUTSIDE,
         precondition=True)
def review_again(run):
    """r380: while the batch's conclude is refused at most once in a row, a conclude refused for a reply outside the
    findings form has the batch's proposed change, its pull request, reviewed again; none at the second refusal."""
    if refusals(run)["count"] > REVIEWED_AGAIN:
        return None
    return [request("reviews.review", batch=run.batch.name, change=run.batch.pull_request or run.batch.branch)]
