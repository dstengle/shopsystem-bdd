"""The plugin's pytest plugin: a scenario of an `unbuilt:` requirement is a strict xfail, $SHOPSYSTEM_UNBUILT_NONSTRICT
naming the tree a non-strict one (spec_unbuilt, `work batch done`'s task runs, batches r19). Standard library and
pytest only.

It keeps the name of plugin 0.30's `--work-item` plugin, whose options went with `work run` in 0.31.0 (workflow
simplification plan 9, D14), because `batch_tasks`' default test invocation and consumers' `[batch] tests` load it as
`-p work_items`, the scripts directory on PYTHONPATH; this repository's conftest.py loads it the same way.

It imports `spec_unbuilt` (and with it `spec_read`) only in its collection hook, not at load (b198): `-p work_items`
loads it before a tree's conftest.py runs, and the conftest puts the tree's own scripts first on sys.path, so the
spec modules that mark a tree's scenarios are the tree's, not those of the plugin's scripts on PYTHONPATH.

Each @g<n> and @r<n> tag of the context's features/*.feature is registered as a mark (b419), so that a context's
scenarios run with no PytestUnknownMarkWarning; registering a mark this repository's conftest registers too is
harmless. A context founded by `migrate init` loads this plugin from its tests/scenarios/conftest.py.

Under `work batch done`, each test file `$SHOPSYSTEM_UNREACHED` names (one path a line, relative to where pytest was
started: the tests the task's change does not reach, batch_reach, b456) is left out of collection, and a run that
then collects nothing passes; the set is read and resolved once a session (b1194).

Under `work batch start` (batch_laid, b488), `$SHOPSYSTEM_LAID` names the laid lines' requirement ids
(`<capability>#r<n>`, one a line): every scenario but an unbuilt one of those ids is deselected, and each that passes
(non-strict, so an expected failure that passes is passed with its xfail reason) is written to the file
`$SHOPSYSTEM_LAID_REPORT` names, one line `<its ids, comma separated>\t<its title>`, by the process that reports it
(the controller under xdist, never a worker).

Under a batch's test run (batch_failures, b1196), each test that passed is written, when the session ends, to the file
`$SHOPSYSTEM_PASSED_REPORT` names, one id a line as pytest's short summary would name it, by the controller; the
variable is taken out of the environment at once, so that a pytest a test starts writes nothing there.
Each test selected or left out that did not pass is written likewise to the file `$SHOPSYSTEM_UNPASSED_REPORT` names
(b1198), an xdist worker telling its controller the ones it left out; a run stopped before its end, or whose worker told
nothing, writes no such file.
"""
import os
import pathlib
import re

import pytest

UNREACHED = "SHOPSYSTEM_UNREACHED"      # batch_reach.ENV
LAID, LAID_REPORT = "SHOPSYSTEM_LAID", "SHOPSYSTEM_LAID_REPORT"     # batch_laid's
PASSED_REPORT = "SHOPSYSTEM_PASSED_REPORT"      # batch_failures.ENV
UNPASSED_REPORT = "SHOPSYSTEM_UNPASSED_REPORT"      # batch_failures.UNPASSED
TOLD = "shopsystem_unpassed"      # the key of a worker's output that holds what it left out
_WORKER = False
_REPORT, _PASSED = None, []     # the file the passed tests are written to, and those that passed
_UNREPORT, _UNPASSED = None, set()     # and the ones that did not pass
_UNREACHED_SET = pytest.StashKey()     # the unreached set, kept on a session's config

TAG = re.compile(r"(?<![\w@])@([rg][1-9]\d*)(?![\w-])")
DERIVED = re.compile(r"(?<!\S)@([\w-]+/[a-z]+/\S+)")     # a derived requirement's name (spec_derive, i1600)


def _laid(folder):
    """The layout of `folder`, or None for a shop folder whose shop file lists contexts and that holds none (shop r20's
    refusal, b1047): such a folder is passed over, never a stop at configuration."""
    # at use, not at load: the tree's conftest puts its own scripts first (b198)
    from plumbing import layout, shop_layout
    from plumbing.shop_refused import Refused
    try:
        return layout.located(folder)
    except Refused as why:
        if why.reason == shop_layout.BARE:
            return None
        raise


def spec_root(config):
    """The nearest directory at or above where pytest was started that has spec/capabilities/, else pytest's root;
    None when that root is a shop folder that lists contexts and holds none (b1047)."""
    start = pathlib.Path(config.invocation_params.dir).resolve()
    for here in (start, *start.parents):
        laid = _laid(here)
        if laid is not None and laid.capabilities.is_dir():
            return here
    root = pathlib.Path(config.rootpath)
    return root if _laid(root) is not None else None


def tags(root):
    """Every g<n> and r<n> a tag of a feature under `root`/features/ names, in order, then every derived requirement one
    names; none for no root."""
    found, derived = set(), set()
    laid = _laid(root) if root is not None else None
    for path in sorted(laid.features.glob("*.feature") if laid else ()):
        for line in path.read_text().splitlines():
            if line.strip().startswith("@"):
                found |= set(TAG.findall(line))
                derived |= set(DERIVED.findall(line))
    return sorted(found, key=lambda m: (m[0], int(m[1:]))) + sorted(derived)


def pytest_configure(config):
    global _WORKER, _REPORT, _UNREPORT
    _WORKER = hasattr(config, "workerinput")        # an xdist worker (its environment may be inherited by a child)
    _REPORT = os.environ.pop(PASSED_REPORT, _REPORT)      # kept over a session a test runs in this process
    _UNREPORT = os.environ.pop(UNPASSED_REPORT, _UNREPORT)
    for mark in tags(spec_root(config)):     # a scenario's tags are marks (b419)
        config.addinivalue_line("markers", "%s: scenario of %s" % (mark, mark))


def pytest_collection_modifyitems(config, items):
    # imported here, after a tree's conftest has put its own scripts first (b198)
    import spec_unbuilt

    root = spec_root(config)
    if root is not None:
        spec_unbuilt.mark(items, root)     # strict xfail unless $SHOPSYSTEM_UNBUILT_NONSTRICT names root
    if os.environ.get(LAID):
        _keep_laid(config, items)


def _unbuilt_ids(item):
    marker = item.get_closest_marker("xfail")
    reason = str(marker.kwargs.get("reason", "")) if marker else ""
    return set(reason.removeprefix("unbuilt: ").split(", ")) if reason.startswith("unbuilt: ") else set()


def _keep_laid(config, items):
    """Only the unbuilt scenarios of the ids `$SHOPSYSTEM_LAID` names kept, each with its title as a user property."""
    import spec_unbuilt
    wanted = set(filter(None, os.environ[LAID].split()))
    kept, gone = [], []
    for item in items:
        if _unbuilt_ids(item) & wanted:
            item.user_properties.append(("scenario", spec_unbuilt.scenario_of(item.function).name))
            kept.append(item)
        else:
            gone.append(item)
    if gone:
        config.hook.pytest_deselected(items=gone)
        items[:] = kept


def pytest_runtest_logreport(report):
    if _REPORT and not _WORKER and report.when == "call" and report.passed:
        _PASSED.append(report.nodeid)
    if not report.passed or hasattr(report, "wasxfail"):
        _UNPASSED.add(report.nodeid)
    path = os.environ.get(LAID_REPORT)
    reason = getattr(report, "wasxfail", None)
    if not path or _WORKER or report.when != "call" or not report.passed or not reason:
        return
    title = dict(report.user_properties).get("scenario", report.nodeid)
    with open(path, "a", encoding="utf-8") as out:
        out.write("%s\t%s\n" % (str(reason).removeprefix("unbuilt: "), title))


def pytest_deselected(items):
    _UNPASSED.update(item.nodeid for item in items)


@pytest.hookimpl(optionalhook=True)
def pytest_testnodedown(node, error):
    """The tests an xdist worker left out, told as it ends; one that tells nothing (it crashed) leaves no report."""
    global _UNREPORT
    told = getattr(node, "workeroutput", {}).get(TOLD)
    if told is None:
        _UNREPORT = None
    else:
        _UNPASSED.update(told)


def _unreached(config):
    """The resolved test files `$SHOPSYSTEM_UNREACHED` names, read once a session and kept on its config (b1194):
    pytest_ignore_collect is given every path pytest visits."""
    found = config.stash.get(_UNREACHED_SET, None)
    if found is None:
        start = pathlib.Path(config.invocation_params.dir).resolve()
        found = frozenset((start / p).resolve() for p in os.environ.get(UNREACHED, "").splitlines() if p.strip())
        config.stash[_UNREACHED_SET] = found
    return found


def pytest_ignore_collect(collection_path, config):
    if UNREACHED in os.environ and pathlib.Path(collection_path).resolve() in _unreached(config):
        return True
    return None


def pytest_sessionfinish(session, exitstatus):
    if _REPORT and not _WORKER:
        with open(_REPORT, "w", encoding="utf-8") as out:
            out.write("".join(session.config.cwd_relative_nodeid(test) + "\n" for test in _PASSED))
    if hasattr(session.config, "workeroutput"):
        session.config.workeroutput[TOLD] = sorted(_UNPASSED)
    elif _UNREPORT and not session.shouldstop and not session.shouldfail:
        with open(_UNREPORT, "w", encoding="utf-8") as out:
            out.write("".join(session.config.cwd_relative_nodeid(test) + "\n" for test in sorted(_UNPASSED)))
    if os.environ.get(UNREACHED) and exitstatus == 5:     # every test left out: nothing the change reaches failed
        session.exitstatus = 0
