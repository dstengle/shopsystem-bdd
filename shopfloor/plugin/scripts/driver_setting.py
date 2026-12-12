"""The driver setting (batches r426, r430, r431, shop r28, i1475): `[batch] driver` of `.shop/delivery.toml`, what drives
each batch a session starts, the graph runner or the batch workflow, the batch workflow where the settings choose none.
`conforms`, whether a value is in the delivery settings form (delivery_settings); `chosen`, the chosen driver of a
repository, refused where the setting is out of the form, never read as the batch workflow; `problem`, what is wrong
with the setting a settings file holds, for `work inspect`. The two names are those a driving run says it is by
(batch_driving)."""
from batch_git import delivery
from plumbing.shop_refused import Refused

GRAPH_RUNNER, WORKFLOW = "graph-runner", "batch-workflow"
DRIVERS = (GRAPH_RUNNER, WORKFLOW)
SETTING = "batch.driver"
DRIVER_FORM = "one of %s" % ", ".join(DRIVERS)


def conforms(value):
    return isinstance(value, str) and value in DRIVERS


def problem(data):
    """What is wrong with the driver setting of a settings file's data, or None: it conforms or the file holds none."""
    batch = data.get("batch")
    if not isinstance(batch, dict) or "driver" not in batch or conforms(batch["driver"]):
        return None
    return "the driver setting is out of form: %r is not %s" % (batch["driver"], DRIVER_FORM)


def chosen(root):
    """The chosen driver of `root`'s driver setting, the batch workflow where its settings file holds none."""
    data = delivery(root)
    wrong = problem(data)
    if wrong:
        raise Refused("work batch start: .shop/delivery.toml: %s" % wrong,
                      reason="driver setting outside the delivery settings form", names=["driver setting:%s" % SETTING])
    return data.get("batch", {}).get("driver", WORKFLOW)
