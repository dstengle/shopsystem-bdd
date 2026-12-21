"""The pytest plugin `shop features test` loads beside work_items (`-p features_breaks`, scenarios r96-r99, i1791): what
a run came to, written as JSON to the file `$SHOPSYSTEM_BREAKS` names when the session ends: `passed`, how many tests
passed, and `breaks`, each test that broke, or file that could not be collected, once, with its pytest id (`test`),
the step of its scenario it broke at (`step`, None where it has none) and its error alone (`error`). An xdist worker
writes nothing: its controller is given every report. Nothing is written by a run that only lists the tests
(`--collect-only`) or that ends before a session, as for a usage error."""
import json
import os

ENV = "SHOPSYSTEM_BREAKS"
_PASSED, _BREAKS = set(), {}


def step_of(report):
    """The step a scenario's report failed at: the first that failed, since pytest-bdd fails each after it too."""
    steps = getattr(report, "scenario", {}).get("steps", ())
    return next(("%s %s" % (s["keyword"], s["name"]) for s in steps if s["failed"]), None)


def error_of(report):
    """The message of the error a report failed with, else its `E` lines, else what the report holds."""
    crash = getattr(report.longrepr, "reprcrash", None)
    if crash is not None:
        return crash.message.strip()
    text = report.longreprtext.strip()
    return "\n".join(line[1:].strip() for line in text.splitlines() if line.startswith("E  ")) or text


def _broke(report):
    _BREAKS.setdefault(report.nodeid, {"test": report.nodeid, "step": step_of(report), "error": error_of(report)})


def pytest_runtest_logreport(report):
    if report.failed:
        _broke(report)
    elif report.when == "call" and report.passed and not hasattr(report, "wasxfail"):
        _PASSED.add(report.nodeid)


def pytest_collectreport(report):
    if report.failed:
        _broke(report)


def pytest_sessionfinish(session):
    config = session.config
    path = os.environ.get(ENV)
    if path and not hasattr(config, "workerinput") and not config.option.collectonly:
        with open(path, "w", encoding="utf-8") as out:
            json.dump({"passed": len(_PASSED - set(_BREAKS)), "breaks": list(_BREAKS.values())}, out)
