"""The tests a task's change reaches (b456, batches r78): `work batch done` runs only them, `work batch review` the
whole suite.

A capability's scenario test `tests/scenarios/test_<capability>.py` is reached when the item holds a requirement id
of the capability, or a kept change of the task (a commit on its branch from the batch's lines commit on, the lines
commit among them, so that a page or feature the lay writes reaches its tests: batches r507, i1733) touches the
capability's feature `features/<capability>.feature` or the test itself. A test of `tests/scripts/` is reached when
the change touches it, or touches a module it names: a file of `scripts/` or a helper of `tests/scripts/` whose stem
the test's text holds as a word, a module of a package also after its package's dotted name (`plumbing.shop_files`,
b771) (a helper that names a touched module counting as touched), or whose stem's first part opens the test's name (`batch_tasks.py` reaches `test_batch_*.py`);
or when the test reads a file the change touches: its text names the file by its name, as a guard that counts the
lines of a grammar file names that file (`reads`, batches r463, i1516). `tests/scripts/test_bound.py`, the one script test that reads every
feature's step bindings (`features vocab --check`), is reached by any change under `features/` or `tests/scenarios/`
(b782). Every other test is run. A change to a `conftest.py` or `pytest.ini` reaches every test.

The tests not reached are given to the pytest plugin `work_items` as `$SHOPSYSTEM_UNREACHED`, one path a line
relative to where the tests run, which it leaves out of collection whatever `[batch] tests` names (`work_items`)."""
import re
from pathlib import Path

from plumbing import layout

ENV = "SHOPSYSTEM_UNREACHED"
EVERYTHING = ("conftest.py", "pytest.ini")
BOUND = "test_bound.py"     # in the script tests' folder


def touched(git, tree, since, branch):
    """The paths the commits on `branch` after `since` change in the context folder `tree`, relative to it (b1063)."""
    return set(filter(None, git(tree, "diff", "--name-only", "--relative", since, branch).stdout.splitlines()))


def _scenario_tests(tree, capabilities, changed):
    found, lay = [], layout.located(tree)
    for spec in sorted(lay.capabilities.glob("*.md")):
        cap = spec.stem
        test = lay.relative(lay.scenario_test(cap))
        reached = cap in capabilities or {test, lay.relative(lay.feature(cap))} & changed
        if (Path(tree) / test).is_file() and not reached:
            found.append(test)
    return found


def _names(text, module):
    """Whether `text` names `module`, a (package, stem) pair, as a word not after a dot, or after its package's name
    and a dot."""
    package, stem = module
    after = r"|(?<=(?<![\w.])%s\.)" % re.escape(package) if package else ""
    return re.search(r"(?:(?<![\w.])%s)%s(?!\w)" % (after, re.escape(stem)), text) is not None


def reads(text, path):
    """Whether a test's text `text` names the file `path` by its name (`bounds.txt`, `Context.gf`), not inside a longer
    name: the test reads the file (batches r463)."""
    return re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(Path(path).name), text) is not None


def _module(lay, path):
    """A changed file's (package, stem): its package the dotted folders between a code folder and it ("" when none)."""
    for code in lay.code:
        top = Path(lay.relative(code))
        if Path(path).is_relative_to(top):
            return ".".join(Path(path).relative_to(top).parts[:-1]), Path(path).name.removesuffix(".py")
    return "", Path(path).name.removesuffix(".py")


def _script_tests(tree, changed):
    lay = layout.located(tree)
    here = lay.script_tests
    codes, tests = tuple(lay.relative(c) + "/" for c in lay.code), lay.relative(here) + "/"
    stems = {_module(lay, p) for p in changed
             if p.startswith(codes) or (p.startswith(tests) and "/" not in p[len(tests):])}
    helpers = [p for p in sorted(here.glob("*.py")) if not p.name.startswith("test_")]
    stems |= {("", p.stem) for p in helpers if any(_names(p.read_text(), s) for s in stems)}
    bound = any(p.startswith((lay.relative(lay.features) + "/", lay.relative(lay.scenarios) + "/")) for p in changed)
    found = []
    for test in sorted(here.glob("test_*.py")):
        rel = test.relative_to(tree).as_posix()
        text = test.read_text()
        reached = rel in changed or (bound and rel == lay.relative(here / BOUND)) or any(
            _names(text, s) or test.stem.startswith("test_%s" % s[1].split("_")[0]) for s in stems) or any(
            reads(text, p) for p in changed)
        if not reached:
            found.append(rel)
    return found


def unreached(git, tree, since, branch, ids):
    """The test files of `tree` the task's change does not reach, its item holding the requirement ids `ids`
    (`<capability>#r<n>`); none when the change touches a `conftest.py` or `pytest.ini`."""
    changed = touched(git, tree, since, branch)
    if any(Path(p).name in EVERYTHING for p in changed):
        return []
    capabilities = {i.split("#")[0] for i in ids}
    return _scenario_tests(tree, capabilities, changed) + _script_tests(tree, changed)


def laid(tree, capabilities):
    """The test files of `tree` but the scenario tests of `capabilities` (b488): what `work batch start`'s run of the
    laid lines' scenarios (batch_laid) leaves out."""
    return _scenario_tests(tree, set(capabilities), set()) + _script_tests(tree, set())
