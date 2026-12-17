"""The mode steps of features/context-runs.feature (context-runs r42-r46, i1716), beside context_runs_handlers (`C`):
`the mode of the transaction t1 is `m`` sets it (context_runs) before the When; `spec mode transaction t1 --mode m`,
the person's change of a transaction's mode (r44, r45), is run in the scenario's repository; and `... sets the mode of
the transaction t1 to `m``, after a When that receives the transaction (r42, r43) or after that run (which exits
successfully), reads the mode context_runs keeps of it, one set, never the default of none."""
import sys

W = sys.modules["shop_work_queue_world"]
C = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/context_runs_handlers.py"))]
TERM = "`spec mode transaction`"


def _mode(step):
    return step.values[0].strip("`")


def given_mode(step):
    """`the mode of the transaction t1 is `m``: the mode set before the When."""
    if not C.mine(step) or getattr(step, "attribute", None) != "mode":
        return False
    C.scripts("context_runs").set_mode(step.repo, C.ident(step.names[0]), _mode(step))
    return None


def runs(step):
    """`spec mode transaction <t> --mode <m>`, each option the When gives."""
    if not C.mine(step) or step.term != TERM:
        return False
    options = [x.strip("`") for option in getattr(step, "options", None) or () for x in option]
    C.world(step)["changed"] = step.names[-1]
    step.context["result"] = step.run("spec", "mode", "transaction", step.names[-1], *options)
    return None


def then(step):
    """`sets the mode of the transaction <t> to `m``: the mode context_runs keeps of the transaction the When received
    (as `C.ident` names it) or the person changed, `m`; the change's run exits successfully."""
    if not C.mine(step) or step.term not in ("set", "sets") or not step.nps[0].startswith("the mode of "):
        return False
    w, name = C.world(step), step.names[0]
    if "changed" in w:
        done = step.context["result"]
        assert done.returncode == 0, done.stdout + done.stderr
        it = w["changed"]
    else:
        it = C.ident(name)
    found = C.scripts("context_runs").mode(step.repo, it, default=None)
    assert found == _mode(step), (it, found)
    return None


W.local("GivenK_A")(given_mode)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then)
sys.modules["vocab"].handler("WhenRuns", TERM)(runs)       # claims `features vocab --check` sees
# `ThenDoes` `set` is claimed already by world_fallbacks' untaken fallback; the local above takes the step first.
