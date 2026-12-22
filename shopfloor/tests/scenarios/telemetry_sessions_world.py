"""The sessions of a measured batch (b1003, measurement r14): the scenario's repository committed at a fixed time
(`AT`), so its batch's window starts there, and Claude Code's transcripts written into the scenario's own store
around it. The session that started the batch works on it before it dispatches the driver (`batch-<n> driver`): its
start-up; each digression the scenario names is that session's work after the dispatch (the first) or another main
session's (the others), each of its own number of requests; each review wait is a review of the batch, recorded at a
time of its own, whose `pr-reviewer` (`batch-<n> review <k>`) last ran a number of seconds of its own before it."""
import contextlib
import datetime
import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
AT = datetime.datetime(2026, 11, 5, 10, 0, tzinfo=datetime.UTC)
STARTER = "session-start"


def _testing():
    name = "shop_measure_batch_testing"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, HERE.parent / "scripts" / "measure_batch_testing.py")
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


def wanted(step):
    given = step.context.get("given", {})
    return bool(given.get("digression") or given.get("review wait") or given.get("node run") or given.get("run log")
                or sys.modules["shop_telemetry_prices_world"].wanted(step))


@contextlib.contextmanager
def committed_at(step, seconds=0):
    """Every commit made inside it dated AT plus `seconds`, when the scenario names a digression or a review wait."""
    with pytest.MonkeyPatch.context() as patch:
        if wanted(step):
            patch.setenv("GIT_COMMITTER_DATE", (AT + datetime.timedelta(seconds=seconds)).isoformat())
        yield


def _iso(seconds):
    return (AT + datetime.timedelta(seconds=seconds)).isoformat()


def write(step, T, W, name):
    """The transcripts and the review records, each kept in `step.context["sessions world"]` with what its figure is."""
    if not wanted(step):
        return
    import batch_findings
    import batch_plan
    import measure_batch_read
    testing, given, batch = _testing(), step.context["given"], T.batch_name(step, name)
    project = T.outside(step) / "store" / "projects" / measure_batch_read.project_dir(step.repo).name
    kept = step.context["sessions world"] = {"start-up": 2, "digression": {}, "review wait": {}}
    starter = [-30, 10, 20]                       # one before the start: not the batch's
    driver = "driver-1"
    testing.write_agent(project, STARTER, driver, testing.store_rows(STARTER, [_iso(30), _iso(40)], agent=driver),
                        "general-purpose", "%s driver" % batch)
    for k, part in enumerate(sorted(given.get("digression", {})), 1):
        count = 2 + k
        if dispatched(step, project, batch, part, count):
            continue
        if k == 1:
            starter += [50 + 10 * n for n in range(count)]
            kept["digression"][part] = (STARTER, count)
            continue
        session = "session-%s" % part
        testing.write_session(project, session, testing.store_rows(session, [_iso(15 + 10 * n) for n in range(count)]))
        kept["digression"][part] = (session, count)
    testing.write_session(project, STARTER, testing.store_rows(STARTER, [_iso(s) for s in starter]))
    sys.modules["shop_telemetry_runs_world"].write(step, sys.modules[__name__], project, batch)     # i1474
    sys.modules["shop_telemetry_prices_world"].write(step, sys.modules[__name__], project, batch)     # i1833
    head = T.git(step, "rev-parse", batch).strip()
    rng = "%s..%s" % (batch_plan.find(step.repo, batch).forked_from, head)
    for k, part in enumerate(sorted(given.get("review wait", {})), 1):
        recorded, wait = 600 * k, 30 + 7 * k
        agent = "reviewer-%d" % k
        rows = testing.store_rows(STARTER, [_iso(recorded - wait - 60), _iso(recorded - wait)], agent=agent)
        testing.write_agent(project, STARTER, agent, rows, "shopsystem-bdd:pr-reviewer", "%s review %d" % (batch, k))
        review = batch_findings.Review(k, batch, "review/ex.com/prod/ctx/%s/review-%d" % (batch, k),
                                       T.URL % 1, head, rng, "clean", "No findings.")
        (step.repo / batch_findings.rel_of(step.repo, batch, k)).write_text(batch_findings.render(review), encoding="utf-8")
        with committed_at(step, recorded):
            W.init(step.repo)
        kept["review wait"][part] = (k, wait)


def dispatched(step, project, batch, part, count):
    """b1156: a digression a dispatch has is that dispatch, a subagent of the starting session after the driver's
    dispatch, of `count` requests, described as its dispatch description is: with no word of the batch's name when
    the Givens say it does not mention the batch, else `<batch> t1 b1`; kept in the world's `dispatch`."""
    given = step.context["given"]
    dispatch = given.get("digression", {}).get(part, {}).get("dispatch")
    if dispatch is None:
        return False
    found = given.get("dispatch", {}).get(dispatch, {})
    description = given.get("dispatch description", {}).get(found.get("description"), {})
    text = "review the backlog" if description.get("not mentioning") else "%s t1 b1" % batch
    agent = "dispatch-%s" % dispatch
    rows = _testing().store_rows(STARTER, [_iso(60 + 10 * n) for n in range(count)], agent=agent)
    _testing().write_agent(project, STARTER, agent, rows, "general-purpose", text)
    step.context["sessions world"].setdefault("dispatch", {})[part] = (agent, count)
    return True


def request_cost(step, count):
    """The cost of `count` of the world's requests, priced as the repository prices them."""
    import measure_batch_read
    import measure_cost
    usage = _testing().USAGE
    one = measure_batch_read.Request("q", "s", None, AT, "claude-opus-5-5", usage["input_tokens"], 0, 0,
                                     usage["cache_read_input_tokens"], usage["output_tokens"])
    return round(count * measure_cost.cost(one, measure_cost.prices(step.repo)), 6)
