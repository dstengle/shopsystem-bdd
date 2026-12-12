"""Handlers of features/shop.feature's inspection of a settings file's driver setting (shop r28, i1475), beside
shop_handlers_inspect.py, whose world and run they share; each a `work_queue_world.local` tried before its. The driver
setting is `[batch] driver` of the context's delivery settings, its chosen driver one no driver has, written before
shop_handlers_inspect's `runs` commits the repository. `names the driver setting d1`: the one error names `driver
setting:batch.driver`."""
import sys

from plumbing import layout

I = next(m for m in list(sys.modules.values())
         if getattr(m, "__file__", None) and m.__file__.endswith("/shop_handlers_inspect.py"))
W = sys.modules["shop_work_queue_world"]


def ours(step):
    """Whether the step is of a scenario that names a driver setting."""
    if not I.ours(step):
        return False
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return any("driver setting" in s.name for s in found.steps)


def given_instance(step):
    """`a driver setting d1`, `a settings file s1`."""
    if not ours(step) or step.kind not in ("driver setting", "settings file"):
        return False


def given_does(step):
    """`the settings file s1 holds the driver setting d1`."""
    if not ours(step) or step.term != "holds":
        return False
    step.context["driver_setting"] = "graph-runner"


def given_not(step):
    """`the driver setting d1 does not conform to the delivery settings form`."""
    if not ours(step) or step.term != "conform":
        return False
    step.context["driver_setting"] = "the graph"


def runs(step):
    """The settings file written, then shop_handlers_inspect's run."""
    if ours(step) and step.term == "`work inspect`":
        delivery = layout.located(step.repo).delivery
        delivery.parent.mkdir(parents=True, exist_ok=True)
        delivery.write_text('[batch]\ndriver = "%s"\n' % step.context["driver_setting"])
    return False


def names(step):
    if not ours(step) or step.term != "name":
        return False
    assert [e["names"] for e in I.envelope(step)["errors"]] == [["driver setting:batch.driver"]], \
        step.context["result"].stdout


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(names)
