"""items r97-r102 (b1093): the reports reviewed. A report is backlog_handlers_reports' issue in the stand-in gh; an
answer, a reason (backlog_handlers_report_news') and a shaping note are texts the person gives, and an original is
another report, its own issue. `work list reports`, `work answer report`, `work decline report`, `work take in` and
`work take in to` run with the stand-in gh. A report holds an answer or a reason when a comment the run posted on its
issue says it, and duplicates its original when that comment names the original's issue."""
import sys

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
OWN = ("backlog",)
B = sys.modules["shop_backlog_world"]
TEXT = {"answer": "The answer %s: the command reads the file it is given.",
        "shaping note": "The shaping note %s: what the report asks, as the backlog takes it in."}


class _Module:
    """A handler module loaded by the glob (backlog_handlers_reports, _report_news), looked up when first used."""
    def __init__(self, ending):
        self.ending = ending

    def __getattr__(self, name):
        found = next(m for m in list(sys.modules.values())
                     if (getattr(m, "__file__", None) or "").endswith(self.ending))
        return getattr(found, name)


REPORTS, NEWS = _Module("backlog_handlers_reports.py"), _Module("backlog_handlers_report_news.py")


def text_of(step, kind, name):
    """The text of the answer, reason or shaping note `name`."""
    if kind == "reason":
        return step.context["reasons"][name]
    return step.context.setdefault("texts", {}).setdefault((kind, name), TEXT[kind] % name)


@four("GivenK", "answer", *OWN)
@four("GivenK", "shaping note", *OWN)
def a_text(step):
    text_of(step, step.kind, step.names[0])


@four("GivenK", "original", *OWN)
def an_original(step):
    """`an original o1`: a report of its own, its own issue."""
    REPORTS.url_of(step, step.names[0])


@four("GivenK_A", "report", *OWN)
def report_open(step):
    """`the status of the report r1 is `open``: the stand-in's issue is open, as it is opened."""
    if step.attribute != "status" or step.values != ["`open`"]:
        return False
    issues = REPORTS.R.issues(step)
    issues[REPORTS.url_of(step, step.names[0])]["state"] = "OPEN"
    REPORTS.R.write_issues(step, issues)


def _option(step, name):
    """The name the step's option `--<name>` is given, else None."""
    given = dict(getattr(step, "options", None) or []).get("`--%s`" % name)
    return F.kind(given)[1] if given else None


def _env(step):
    return REPORTS.R.env(step)


@four("WhenRuns", "`work list reports`", *OWN)
def work_list_reports(step):
    B.run_work(step, "list", "reports", env=_env(step))


@four("WhenRuns", "`work answer report`", *OWN)
def work_answer_report(step):
    report, answer = _option(step, "report"), _option(step, "answer")
    B.run_work(step, "answer", "report", "--report", REPORTS.url_of(step, report), "--answer",
               text_of(step, "answer", answer), env=_env(step))


@four("WhenRuns", "`work decline report`", *OWN)
def work_decline_report(step):
    report, reason, original = (_option(step, n) for n in ("report", "reason", "original"))
    more = ("--original", REPORTS.url_of(step, original)) if original else ()
    B.run_work(step, "decline", "report", "--report", REPORTS.url_of(step, report), "--reason",
               text_of(step, "reason", reason), *more, env=_env(step))


@four("WhenRuns", "`work take in`", *OWN)
def work_take_in(step):
    B.run_work(step, "take", "in", "--report", REPORTS.url_of(step, _option(step, "report")), env=_env(step))


@four("WhenRuns", "`work take in to`", *OWN)
def work_take_in_to(step):
    report, item, note = (_option(step, n) for n in ("report", "item", "shaping-note"))
    B.run_work(step, "take", "in", "to", "--report", REPORTS.url_of(step, report), "--item", B.ident(item),
               "--shaping-note", text_of(step, "shaping note", note), env=_env(step))


def _posted(step, url=None):
    """[(issue URL, body)] of each comment the run posted (on the issue `url`), in order."""
    return [(a[2], a[a.index("--body") + 1]) for a in REPORTS.R.gh_calls(step)
            if a[:2] == ["issue", "comment"] and url in (None, a[2])]


def _given_text(step, kind):
    """The text of the answer or reason the When gave."""
    found = [text for (k, _), text in step.context.get("texts", {}).items() if k == kind]
    return found if kind != "reason" else list(step.context.get("reasons", {}).values())


@four("ThenDoes", "write", *OWN)
def keeps_held(step):
    """`work` keeps the answer a2 (the reason r3): a comment the run posted that holds the answer (reason) the person
    gave, the one the Thens of a2 (r3) read."""
    k, name = parts(step)[-1]
    if k not in ("answer", "reason"):
        return False
    NEWS._done(step)
    held = [p for p in _posted(step) if any(t in p[1] for t in _given_text(step, k))]
    assert held, (step.text, REPORTS.R.gh_calls(step))
    step.context.setdefault("held", {})[(k, name)] = held[-1]


@four("ThenDoes", "post", *OWN)
def report_entry(step):
    """`work` keeps the report r1 (declined as a duplicate): it posted an entry on the report's issue."""
    k, name = parts(step)[-1]
    if k != "report":
        return False
    NEWS._done(step)
    assert _posted(step, REPORTS.url_of(step, name)), (step.text, REPORTS.R.gh_calls(step))


@four("ThenDoes", "has", *OWN)
def report_has(step):
    """The report r1 has the answer a2 (the reason r3): the comment holding it is on the report's issue; the item i1
    has the shaping note s1: its ## Notes holds the note's text."""
    (k1, n1), (k2, n2) = parts(step)
    if k1 == "item" and k2 == "shaping note":
        notes = B.item_file(step, n1).read_text().split("\n## Notes\n", 1)[-1].split("\n## ", 1)[0]
        assert text_of(step, k2, n2) in notes, (step.text, notes)
        return
    if k1 != "report" or k2 not in ("answer", "reason"):
        return False
    assert step.context["held"][(k2, n2)][0] == REPORTS.url_of(step, n1), (step.text, step.context["held"])


@four("ThenDoes", "duplicate", *OWN)
def duplicates(step):
    """The report r1 duplicates the original o1: an entry the run posted on r1's issue names o1's issue."""
    (_, n1), (_, n2) = parts(step)
    NEWS._done(step)
    said = [body for _, body in _posted(step, REPORTS.url_of(step, n1))]
    assert any(REPORTS.url_of(step, n2) in body for body in said), (step.text, said)
