"""A ready item whose laid scenario neither succeeds nor breaks (b507, batches r231): "the scenario s1 does not
succeed in the workspace w1" and "the scenario s1 does not break in the workspace w1", both said of the item's
scenario, make `[batch] tests` of `work batch start` a run that stops before any scenario (a test file that cannot
be imported); "the batches service names the scenario s1" (batches_handlers_xpass' `names_scenario`) reads its title
in what the start printed."""
import sys

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")


@four("GivenDoesNot", "pass", *BOTH)
@four("GivenDoesNot", "fail", *BOTH)
def neither(step):
    """A scenario of an item does not succeed, or does not break: when both are said, its run never reaches it."""
    k, name = parts(step)[0]
    if k != "scenario" or name not in step.context.get("scenario_of", {}):
        return False
    step.context.setdefault("neither", {}).setdefault(name, set()).add(step.term)


def unrun_on_lay(step):
    """Under `work batch start`, `[batch] tests` a pytest run of a test file that fails to import, so that it stops
    before any scenario, writing no report."""
    if not any(said == {"pass", "fail"} for said in step.context.get("neither", {}).values()):
        return
    test = T.outside(step) / "unrun" / "test_unrun.py"
    test.parent.mkdir(exist_ok=True)
    test.write_text("import no_such_module_of_the_world\n", encoding="utf-8")
    step.context["delivery"] = "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider %s'\n" % test


T.BEFORE_START.append(unrun_on_lay)
