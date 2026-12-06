"""The operational review of the batches since a batch (b1157, measurement r16): what the Givens say the review has
(roles, agent types, test runs, opening phases, tool runs, signals, outliers it has and one it has not), the
measurements of five batches from the scenario's batch on written so that each outlier the review has stands apart
in a figure of its own and the one it has not lies near its trend (`measurement`), `measure review batches`
run on them, and its Thens: the figure each `has` names bound to the figure of the review it is, checked when its
trend is named, against the values written; each outlier returned or not. Named to load after telemetry_handlers_thens*, so
its `local`s are tried first."""
import copy
import sys

W = sys.modules["shop_work_queue_world"]
ROLES = ("planning", "implementing", "review", "fixing")
RUNS = ("done", "review")
BATCHES = 5
NOUNS = ("role", "agent type", "test run", "opening phase", "tool run", "signal", "outlier")
FIGURES = {"wall time": "wall time", "session time": "session time", "opening time": "opening time"}


def _worlds():
    """batches_world and telemetry_handlers, the module vocab loaded from that file."""
    telemetry = next(m for m in list(sys.modules.values())
                     if str(getattr(m, "__file__", "") or "").endswith("/telemetry_handlers.py"))
    return sys.modules["shop_batches_world"], telemetry


def reviewing(step):
    """True in the scenario of an operational review."""
    return sys.modules["vocab"].origin(step.request.node) == "telemetry" and \
        any("reviews the batches since" in t for t in W.scenario_texts(step))


def _given(step, kind):
    return step.context.setdefault("given", {}).get(kind, {})


def _names(step, kind, has=True):
    return sorted((n for n, f in _given(step, kind).items() if f.get("in review", True) == has),
                  key=lambda n: int(n[1:]))


for _noun in NOUNS:
    @W.local("GivenK", _noun)
    def _a(step, _noun=_noun):
        if not reviewing(step):
            return False
        _worlds()[0].given(step, _noun, step.names[0])
        return None


@W.local("GivenDoes")
def review_has(step):
    """`the operational review o1 has the role r1`, ... `the operational review o1 has the outlier o5`."""
    if not reviewing(step) or step.term != "has" or not str(step.subject).startswith("the operational review "):
        return False
    _worlds()[0].given(step, step.nps[0].removeprefix("the ").rsplit(" ", 1)[0], step.names[-1])["in review"] = True
    return None


@W.local("GivenDoesNot")
def review_has_not(step):
    """`the operational review o1 does not have the outlier o7`."""
    if not reviewing(step) or not str(step.subject).startswith("the operational review "):
        return False
    _worlds()[0].given(step, step.nps[0].removeprefix("the ").rsplit(" ", 1)[0], step.names[-1])["in review"] = False
    return None


def figure_of(step, kind, name):
    """The figure of the review the Given's `name` of `kind` stands for, as `measure review batches` names it."""
    k = _names(step, kind).index(name)
    if kind == "role":
        return ROLES[k]
    if kind == "agent type":
        return "agent type %s" % name
    if kind == "test run":
        return "duration of a %s run" % RUNS[k]
    if kind == "opening phase":
        return "duration of phase %s" % name
    if kind == "tool run":
        return "%s runs" % RUNS[k]
    return ("fix rounds", "changed lines")[k]


def planted(step):
    """{outlier: (figure, batch, how far)}: each outlier the review has ten times its trend in a figure of its own
    (the first role's cost, the wall time, ...), the one it has not a fifth above it, in the session time."""
    ones, out = ["cost of %s" % ROLES[0], "wall time", "opening time"], {}
    for k, name in enumerate(_names(step, "outlier")):
        out[name] = (ones[k], 2 + k, 10.0)
    for name in _names(step, "outlier", False):
        out[name] = ("session time", BATCHES - 1, 1.2)
    return out


def measurement(step, batch, k):
    """The figures of the k-th batch (0 ...): each figure its own base, a twentieth more each batch, and the planted
    outliers of that batch."""
    testing = _worlds()[1].shared("shop_measure_batch_testing", "../scripts/measure_batch_testing.py")
    grow = 1 + 0.05 * k
    found = copy.deepcopy(dict(testing.FIGURES, batch=batch))
    bump = {f: by for f, b, by in planted(step).values() if b == k}
    value = lambda figure, base: round(base * grow * bump.get(figure, 1), 2)
    found["cost_by_role"] = {r: dict(found["cost_by_role"][r], session_time_seconds=value("agent time of %s" % r,
                                                                                         60 * (j + 1)),
                                     cost=value("cost of %s" % r, 0.1 * (j + 1))) for j, r in enumerate(ROLES)}
    found["wall_time_seconds"], found["session_time_seconds"] = value("wall time", 3600), value("session time", 900)
    found["sessions"] = [{"session": "s-1", "agent": "a%d" % j, "agent_type": figure_of(step, "agent type", t),
                          "role": "implementing", "session_time_seconds": value(t, 100 * (j + 1))}
                         for j, t in enumerate(_names(step, "agent type"))]
    found["test_runs"] = [{"kind": r, "task": None, "passed": True, "seconds": value(r, 30 * (j + 1))}
                          for j, r in enumerate(RUNS)]
    found["test_time_seconds"] = round(sum(r["seconds"] for r in found["test_runs"]))
    found["opening_time_seconds"] = value("opening time", 90)
    found["opening_phases"] = [{"phase": "phase %s" % p, "seconds": value(p, 5 * (j + 1))}
                               for j, p in enumerate(_names(step, "opening phase"))]
    found["reviews"] = [{"review": n} for n in range(1, 2 + k % 2)]
    found["knobs"] = dict(found["knobs"], changed_lines=round(400 * grow))
    return found


@W.local("WhenRuns")
def review_batches(step):
    """`measure review batches --batch batch-<n>`: five batches' measurements from the scenario's batch on."""
    if not reviewing(step):
        return False
    T, telemetry = _worlds()
    sys.modules["shop_backlog_world"].index(step)       # written once
    first = int(T.batch_name(step, step.names[-1]).split("-")[1])
    step.context["reviewed"] = written = {}
    testing = telemetry.shared("shop_measure_batch_testing", "../scripts/measure_batch_testing.py")
    for k in range(BATCHES):
        batch = "batch-%d" % (first + k)
        written[batch] = measurement(step, batch, k)
        testing.write_measurement(step.repo, "2026-11-%02d" % (k + 1), written[batch])
    W.init(step.repo)
    telemetry.run_measure(step, "review", "batches", "--batch", T.batch_name(step, step.names[-1]))
    return None


def _review(step):
    done = step.context["world"]
    assert done.code == 0, done.err
    return done.figures()


def written(step, figure):
    """{batch: value} of `figure` in the measurements the world wrote."""
    out = {}
    for batch, found in step.context["reviewed"].items():
        role = figure.rsplit(" ", 1)[-1]
        if figure.startswith("cost of "):
            out[batch] = found["cost_by_role"][role]["cost"]
        elif figure.startswith("agent time of agent type "):
            out[batch] = sum(s["session_time_seconds"] for s in found["sessions"] if s["agent_type"] == figure[14:])
        elif figure.startswith("agent time of "):
            out[batch] = found["cost_by_role"][role]["session_time_seconds"]
        elif figure.startswith("duration of a "):
            out[batch] = next(r["seconds"] for r in found["test_runs"] if r["kind"] == figure.split()[3])
        elif figure.startswith("duration of phase "):
            out[batch] = next(p["seconds"] for p in found["opening_phases"] if p["phase"] == figure[12:])
        elif figure.endswith(" runs"):
            out[batch] = round(next(r["seconds"] for r in found["test_runs"] if r["kind"] == figure.split()[0]))
        elif figure == "fix rounds":
            out[batch] = len(found["reviews"]) - 1
        elif figure == "changed lines":
            out[batch] = found["knobs"]["changed_lines"]
        else:
            out[batch] = found[figure.replace(" ", "_") + "_seconds"]
    return out


def _bound(step, subject, noun):
    """The figure `<subject> has <noun>` names: the cost or agent time of a role, the agent time of an agent type,
    the duration of a test run, opening phase or tool run, the review's wall, session or opening time."""
    kind, name = subject.removeprefix("the ").rsplit(" ", 1)
    if kind == "operational review":
        return FIGURES[noun]
    figure = figure_of(step, kind, name)
    if kind == "role":
        return "%s of %s" % (noun, figure)
    return "agent time of %s" % figure if kind == "agent type" else figure


@W.local("ThenDoes")
def review_then(step):
    """`the measurement service keeps the operational review o1`; `the role r1 has the cost c1` (the cost bound to
    the figure); `the cost c1 has the trend t1`, `the signal s2 has the trend t20`: the review's trend of the figure
    is its value in each batch written, the batches in order, and the trends table prints its row."""
    if not reviewing(step):
        return False
    subject = str(step.subject)
    if subject.startswith("the measurement service ") and step.nps and step.nps[0].startswith("the operational review"):
        if step.term not in ("keep", "write"):
            return False
        found, record = _review(step), step.context["world"].record()
        assert record.name.startswith("2026-") and "operational-review-batch-" in record.name, record
        assert "kind: measurement" in record.read_text(), record.read_text()[:200]
        assert found["batches"] == list(step.context["reviewed"]), found["batches"]
        return None
    if step.term != "has":
        return False if returns_outlier(step) is False else None
    noun = step.nps[0].removeprefix("the ").rsplit(" ", 1)[0]
    bound = step.context.setdefault("bound", {})
    if noun != "trend":
        bound[step.names[-1]] = _bound(step, subject, noun)
        return None
    kind, name = subject.removeprefix("the ").rsplit(" ", 1)
    figure = figure_of(step, "signal", name) if kind == "signal" else bound[name]
    trend = next((t for t in _review(step)["trends"] if t["figure"] == figure), None)
    assert trend is not None, (figure, [t["figure"] for t in _review(step)["trends"]])
    assert trend["values"] == written(step, figure), (figure, trend["values"], written(step, figure))
    assert list(trend["values"]) == list(step.context["reviewed"]), trend
    assert any(line.startswith(figure + " ") for line in step.context["world"].out.splitlines()), step.context["world"].out
    return None


def _outlier(step):
    if not reviewing(step) or not step.nps or not step.nps[0].startswith(("the outlier ", "the trend ")):
        return False
    if step.nps[0].startswith("the trend "):
        return "trend"
    figure, k, _ = planted(step)[step.names[-1]]
    batch = list(step.context["reviewed"])[k]
    standing = [(o["figure"], o["batch"]) for o in _review(step)["outliers"]]
    shown = any(line.startswith(figure + " ") and " %s " % batch in line
                for line in step.context["world"].out.split("\noutliers\n", 1)[1].splitlines())
    return (figure, batch) in standing, shown, standing


@W.local("ThenPrints")
def returns_outlier(step):
    """`the measurement service returns the outlier o5`: the batch planted ten times its trend in the outlier's
    figure is one of the review's outliers and the outliers table names it; `returns the trend t1` is checked by the
    figure that has it."""
    found = _outlier(step)
    if found in (False, "trend"):
        return None if found == "trend" else False
    assert found[0] and found[1], (step.text, found[2], step.context["world"].out)
    return None


@W.local("ThenPrintsNot")
def returns_no_outlier(step):
    """`the measurement service does not return the outlier o7`: the batch a fifth above its trend is none of them."""
    found = _outlier(step)
    if found in (False, "trend"):
        return False
    assert not found[0] and not found[1], (step.text, found[2])
    return None
