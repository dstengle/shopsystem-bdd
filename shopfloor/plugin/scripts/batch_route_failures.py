"""The routing decisions of batches.run's lines of the test failures a batch keeps (b1196, batches r534, r535, reviews
r40-r42): `work batch done` and `work batch review` themselves keep each failed test (batch_failures) and no later run
removes one, so each line routes to no next request: what follows the finish or the submit is another line's."""
from batch_route_build import decides
from batch_tasks import BREAKING


@decides("batches.finish", "refused", "batches#r534", None, reason=BREAKING)
def finish_broke(run):
    """r534: the failed tests are kept by `work batch done` as it refuses; no request of it."""


@decides("batches.finish", "done", "batches#r535", None)
def finish_done(run):
    """r535: a finish done leaves the batch's test failures as they are; no request of it."""


@decides("batches.submit", "refused", "reviews#r40", None, reason=BREAKING)
def submit_broke(run):
    """r40: the failed tests are kept by `work batch review` as it refuses; no request of it."""


@decides("batches.submit", "done", "reviews#r41", None)
def submit_passed_alone(run):
    """r41: so are those of a submit done, which passed when run again alone; no request of it."""


@decides("batches.submit", "done", "reviews#r42", None)
def submit_done(run):
    """r42: a submit done leaves the batch's test failures as they are; no request of it."""
