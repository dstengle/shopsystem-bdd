"""The figures an operational review follows across batches (b1157, measurement r16): the measurements of the batches
since one batch, the newest of each (`measurements`), and each measurement's figures by name with what kind of
figure each is (`figures`): the cost of every role, the wall time, the session time, the agent time of every role
and of every agent type, the duration of a run of every test run kind, the opening time, the duration of every
opening phase, the time of every tool run and every signal. Standard library only."""
import re

import measure_show
import measure_write
from plumbing import layout
from plumbing.transcripts import Refused

NAME = re.compile(r"\d{4}-\d{2}-\d{2}-batch-([1-9]\d*)\.md")
MAIN = "main session"      # a session no agent type names: the session the person started


def number(batch):
    """The number of `batch-<n>`; refused for any other word."""
    found = re.fullmatch(r"batch-([1-9]\d*)", batch)
    if not found:
        raise Refused("%s is not a batch; name one as batch-<n>" % batch)
    return int(found.group(1))


def measurements(root, since):
    """[(batch, figures)] of every batch from `since` on that has a measurement, in batch order, each batch's newest
    measurement (by name, which is by date); refused when there is none."""
    first, folder, newest = number(since), measure_write.directory(root), {}
    for path in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        found = NAME.fullmatch(path.name)
        if found and int(found.group(1)) >= first:
            newest[int(found.group(1))] = path
    if not newest:
        raise Refused("no measurement of %s or a later batch in %s/; run shop measure batch <batch>"
                      % (since, layout.located(root).relative(folder)))
    return [("batch-%d" % n, measure_show.figures_of(newest[n])) for n in sorted(newest)]


def _sum(pairs):
    out = {}
    for key, value in pairs:
        out[key] = out.get(key, 0) + (value or 0)
    return out


def _roles(figures):
    roles = figures.get("cost_by_role") or {}
    return ([("cost", "cost of %s" % r, f.get("cost")) for r, f in roles.items()],
            [("agent time", "agent time of %s" % r, f.get("session_time_seconds")) for r, f in roles.items()])


def _agent_types(figures):
    times = _sum((s.get("agent_type") or MAIN, s.get("session_time_seconds")) for s in figures.get("sessions") or [])
    return [("agent time", "agent time of %s" % t, v) for t, v in times.items()]


def _runs(figures):
    runs = figures.get("test_runs") or []
    totals = _sum((r.get("kind"), r.get("seconds")) for r in runs)
    counts = _sum((r.get("kind"), 1) for r in runs)
    test = [("test run", "duration of a %s run" % k, round(totals[k] / counts[k], 1)) for k in totals]
    tool = [("tool run", "%s runs" % k, round(v)) for k, v in totals.items()]
    if runs:
        tool.append(("tool run", "full-suite runs", figures.get("test_time_seconds")))
    return test, tool


def _phases(figures):
    return [("opening phase", "duration of %s" % p.get("phase"), p.get("seconds"))
            for p in figures.get("opening_phases") or []]


def _signals(figures):
    """The counts that tell how a batch went beyond its cost and time."""
    items = figures.get("items") or []
    grades = figures.get("findings_by_grade") or {}
    per = max(len([i for i in items if i.get("status") == "delivered"]), 1)
    found = [("signal", "%s findings per item" % g.lower(), round(grades[g] / per, 2)) for g in grades]
    runs = figures.get("test_runs") or []
    after = (figures.get("defects") or {}).get("after_merge") or {}
    found += [("signal", "fix rounds", max(len(figures.get("reviews") or []) - 1, 0)),
              ("signal", "parked items", len([i for i in items if i.get("status") != "delivered"])),
              ("signal", "refused done runs", len([r for r in runs if r.get("kind") == "done" and not r.get("passed")])),
              ("signal", "defects after merge", sum(after.values())),
              ("signal", "changed lines", (figures.get("knobs") or {}).get("changed_lines")),
              ("signal", "digressions", len(figures.get("digressions") or []))]
    return found


def figures(figures):
    """[(kind, figure, value)] of one measurement, in the order an operational review prints them; a value the
    measurement does not give is None."""
    costs, agent_roles = _roles(figures)
    test, tool = _runs(figures)
    return (costs + [("wall time", "wall time", figures.get("wall_time_seconds")),
                     ("session time", "session time", figures.get("session_time_seconds"))]
            + agent_roles + _agent_types(figures) + test
            + [("opening time", "opening time", figures.get("opening_time_seconds"))]
            + _phases(figures) + tool + _signals(figures))
