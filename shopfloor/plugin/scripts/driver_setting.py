"""The driver setting (batches r430, r431, r458, r459, shop r28, i1475, i1548): `[batch] driver` of `.shop/delivery.toml`,
what drives each batch a session starts, the graph runner or the batch workflow. Where the settings choose none it is the
graph runner, or the batch workflow while the graph library it needs is missing (graph_library). `conforms`, whether a
value is in the delivery settings form (delivery_settings); `held`, the setting of a repository or None, refused where it
is out of the form, never read as none; `chosen`, the chosen driver of a repository; `problem`, what is wrong with the
setting a settings file holds, for `work inspect`. The two names are those a driving run says it is by
(batch_driving)."""
import graph_library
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


def held(root):
    """The driver setting `root`'s settings file holds, or None."""
    data = delivery(root)
    wrong = problem(data)
    if wrong:
        raise Refused("work batch start: .shop/delivery.toml: %s" % wrong,
                      reason="driver setting outside the delivery settings form", names=["driver setting:%s" % SETTING])
    return data.get("batch", {}).get("driver")


def chosen(root):
    """The chosen driver of `root`: its driver setting, else the graph runner, or the batch workflow while the graph
    library is missing."""
    return held(root) or (GRAPH_RUNNER if graph_library.installed() else WORKFLOW)
