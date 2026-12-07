"""The started epics a merged batch names to read again (b1212, batches r246, r247): the epics the Givens name (kept
by batches_handlers_epics) written as epic files once every task has its item (batches_world's `BEFORE_BATCH`), "the
epic e1 holds no item in the batch b1" an epic of its own with no item, and the Thens read from what `work batch
merged` printed: an epic by its `epic-<n> "<title>"` heading, each item to read again on a line of its own under it,
`  b<j> "<title>" ...`."""
import sys

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
EPICS = "batches_handlers_epics"


def _epics():
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % EPICS))


def write(step):
    """Before a batch is made by hand (no `work batch start`): the epic files of the epics the Givens name."""
    found = step.context.get("batch_epics")
    if found:
        _epics().write_epics(step, found)


if write not in T.BEFORE_BATCH:
    T.BEFORE_BATCH.append(write)


@four("GivenDoes", "holds", "batches")
def holds_none(step):
    """`the epic e1 holds no item in the batch b1`: the epic, holding no item at all."""
    (k1, n1), (k2, _) = parts(step)
    if (k1, k2) != ("epic", "no item in the batch"):
        return False
    _epics().held(step, n1)


def merged(step):
    """What `work batch merged` printed, once it exited 0."""
    runs = sys.modules["shop_work_queue_world"].runs(step)
    if not runs or runs[-1]["args"][1:3] != ["batch", "merged"]:
        return None
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done.stdout


@four("ThenPrints", "`work`", "batches")
@four("ThenPrintsNot", "`work`", "batches")
def returns_epic(step):
    """The epic's heading line in what `merged` printed, or none."""
    k, name = F.kind(step.nps[0])
    out = merged(step) if k == "epic" else None
    if out is None:
        return False
    heading = 'epic-%d "Title of %s"' % (int(name[1:]), name)
    shown = any(line.startswith(heading) for line in out.splitlines())
    assert shown == (step.template == "ThenPrints"), (step.text, out)


@four("ThenPrintsNot", "`work`", "batches")
def returns_no_item(step):
    """No line of what `merged` printed names the item to read again."""
    k, name = F.kind(step.nps[0])
    out = merged(step) if k == "item" else None
    if out is None:
        return False
    assert "  %s " % step.context["says"][name] not in out, (step.text, out)
