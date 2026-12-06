"""items r89-r96 (b1095): a report told when an item that refers to it moves. The report is backlog_handlers_reports'
issue in the stand-in gh; `work shape`, `work ready`, `work allocate`, `work deliver` and `work withdraw` run with that
stand-in whenever the scenario has a report (backlog_world's `run_work`). An entry the Thens name is the comment the
run posted on an issue, a reason the reason the person withdraws the item with, and the report's status `closed` the
run's `gh issue close` of its issue."""
import re
import sys

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
OWN = ("backlog",)
B = sys.modules["shop_backlog_world"]


class _Reports:
    """backlog_handlers_reports, loaded by the handlers' glob after this module: looked up when a step first uses it."""
    def __getattr__(self, name):
        found = next(m for m in list(sys.modules.values())
                     if (getattr(m, "__file__", None) or "").endswith("backlog_handlers_reports.py"))
        return getattr(found, name)


REPORTS = _Reports()


def reason_text(name):
    return "The reason %s: it is no longer wanted." % name


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done


def _posted(step):
    """[(issue URL, body)] of each comment the run posted, in order."""
    return [(a[2], a[a.index("--body") + 1]) for a in REPORTS.R.gh_calls(step) if a[:2] == ["issue", "comment"]]


@four("GivenK", "reason", *OWN)
def a_reason(step):
    step.context.setdefault("reasons", {})[step.names[0]] = reason_text(step.names[0])


@four("WhenRuns", "`work withdraw`", *OWN)
def work_withdraw(step):
    """`withdraws the item i1 with the reason r2`: the item withdrawn with the reason's text."""
    given = dict(getattr(step, "options", None) or []).get("`--reason`")
    if not given or F.kind(given)[1] not in step.context.get("reasons", {}):
        return False
    B.run_work(step, "withdraw", B.ident(step.names[0]), "--reason", step.context["reasons"][F.kind(given)[1]])


@four("GivenDoes", "pass", *OWN)
def passes_bar(step):
    """`the item i1 passes this readiness bar`, in a scenario with a report: the item given readiness_world's one
    line that passes the bar."""
    k, name = parts(step)[0]
    if k != "item" or not step.context.get("reports"):
        return False
    readiness = sys.modules["shop_readiness_world"]
    readiness.give_lines(step, name, readiness.PASSING)


@four("ThenDoes", "write", *OWN)
def keeps_entry(step):
    """`work` keeps the entry e1: a comment it posted on an issue, the one the Thens of e1 read."""
    k, name = parts(step)[-1]
    if k != "entry":
        return False
    _done(step)
    posted = [p for p in _posted(step) if p not in step.context.setdefault("entries", {}).values()]
    assert posted, (step.text, REPORTS.R.gh_calls(step))
    step.context["entries"][name] = posted[-1]


@four("ThenDoes", "on", *OWN)
def entry_on(step):
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("entry", "report"):
        return False
    assert step.context["entries"][n1][0] == REPORTS.url_of(step, n2), (step.text, step.context["entries"][n1])


@four("ThenDoes", "holds", *OWN)
def entry_holds(step):
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("entry", "reason"):
        return False
    assert step.context["reasons"][n2] in step.context["entries"][n1][1], (step.text, step.context["entries"][n1])


@four("ThenDoes", "set", *OWN)
@four("ThenDoesNot", "set", *OWN)
def report_closed(step):
    """`work` sets (does not set) the status of the report r1 to `closed`: it closed the report's issue (or did not),
    and the stand-in's issue says so."""
    found = re.match(r"^`work` (sets|does not set) the status of the report (r\d+) to `closed`$", step.text)
    if not found:
        return False
    said, name = found.groups()
    _done(step)
    url = REPORTS.url_of(step, name)
    closed = [a for a in REPORTS.R.gh_calls(step) if a[:3] == ["issue", "close", url]]
    assert bool(closed) == (said == "sets"), (step.text, REPORTS.R.gh_calls(step))
    assert (REPORTS.R.issues(step)[url]["state"] == "CLOSED") == (said == "sets"), (step.text, REPORTS.R.issues(step))
