"""The routing decisions of a resumed building batch's running tasks (decision 0193, batches r370, r396-r398): which of
them are finished and which are built, read through batch_queries' `built`, `amended` and `nothing_to_build` as the
poll of `work batch next` reads them, so a resumed batch asks no build a kept change already answers (i1484). Every
running task takes exactly one: one whose item holds no requirement and no chore is finished (r370); of the rest, one
whose branch holds a kept change citing its item is finished (r397), and one whose branch holds none (r398), or an
amendment alone (r396), which builds nothing, is built with the batch brief. A batch with no running task takes none of
them: once its every task is done, batch_route_review corrects its open `fix now` findings (r395) or batch_route_build
submits it (r394)."""
import batch_driver
import batch_queries
from batch_route_build import decides, request


def _running(run):
    """The running tasks of the batch, while it is `building` (none otherwise)."""
    if run.batch.status != "building":
        return []
    return [t for t in batch_queries.tasks(run.root, run.batch) if t.status == "running"]


def _buildable(run, built):
    """The running tasks whose item holds a requirement or a chore, those a kept change on their branch builds
    (`built`) or those none does."""
    running = [t for t in _running(run) if not batch_queries.nothing_to_build(run.root, t)]
    done = batch_queries.built(run.root, run.batch, running)
    return [t for t in running if (t.task in done) == built]


def _finish(run, tasks):
    return [request("batches.finish", batch=run.batch.name, task=t.task, item=t.item) for t in tasks] or None


def _build(run, tasks):
    brief = str(batch_driver.path(run.root, run.batch.name))
    return [request("implementers.build", batch=run.batch.name, task=t.task, item=t.item, branch=t.branch,
                    batch_brief=brief) for t in tasks] or None


@decides("batches.resume", "done", "batches#r398", "implementers.build", precondition=True)
def build_running(run):
    """r398: a resumed building batch builds with the batch brief every running task whose item holds a requirement or
    a chore and whose branch holds no kept change citing the item."""
    return _build(run, [t for t in _buildable(run, built=False) if not batch_queries.amended(run.root, run.batch, t)])


@decides("batches.resume", "done", "batches#r396", "implementers.build", precondition=True)
def build_amended(run):
    """r396: it builds likewise one whose branch holds an amendment and no other kept change citing the item."""
    return _build(run, [t for t in _buildable(run, built=False) if batch_queries.amended(run.root, run.batch, t)])


@decides("batches.resume", "done", "batches#r397", "batches.finish", precondition=True)
def finish_running(run):
    """r397: a resumed building batch finishes every running task whose item holds a requirement or a chore and whose
    branch holds a kept change citing the item, with no build asked."""
    return _finish(run, _buildable(run, built=True))


@decides("batches.resume", "done", "batches#r370", "batches.finish", precondition=True)
def finish_unbuildable(run):
    """r370: a resumed building batch finishes every running task whose item holds no requirement and no chore (only
    model lines or terms, which the batch's opening already wrote), with no build asked, as `work batch advance` does
    (r368)."""
    return _finish(run, [t for t in _running(run) if batch_queries.nothing_to_build(run.root, t)])
