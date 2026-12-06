"""Whether a batch's test run starts pytest-xdist workers (b1195, batches r236, r237): a run that selects at most
`LIMIT` tests runs `serial`, in the one process that collects them, since starting workers for a handful of tests
costs more than it saves (about 5 s wall and 20 CPU-s a run); any other is `parallel`, as `[batch] tests` says.

A serial run is given `PYTEST_XDIST_AUTO_NUM_WORKERS=0` (`ENV`): pytest-xdist reads it for `-n auto` (this
repository's pytest.ini), starting no worker; a command with no `-n auto` is left as it is.

- At opening (batch_laid), an item's laid run selects its laid lines' scenarios: serial when the item holds at most
  `LIMIT` of them (`laid`).
- At `work batch done` (batch_tasks), the run selects the tests the change reaches (batch_reach): when more than
  `LIMIT` test files are reached it selects more than `LIMIT` tests; otherwise `[batch] tests`, when it runs pytest,
  is run once with `--collect-only` and the tests it collects counted (`done`). A count that cannot be read
  (another program, a collection error) is no reason for a serial run."""
import re
import shlex
from pathlib import Path

from batch_git import delivery
from plumbing import layout

LIMIT = 10
SERIAL, PARALLEL = "serial", "parallel"
ENV = {"PYTEST_XDIST_AUTO_NUM_WORKERS": "0"}
COLLECTED = re.compile(r"^(?:(\d+)(?:/\d+)? tests? collected|no tests collected)\b", re.MULTILINE)


def env(parallelism):
    """The environment a run of `parallelism` is given."""
    return dict(ENV) if parallelism == SERIAL else {}


def laid(ids):
    """The parallelism of a laid run of the requirement ids `ids`."""
    return SERIAL if len(ids) <= LIMIT else PARALLEL


def reached(tree, unreached):
    """The test files of `tree`'s tests folder (`test_*.py`, `*_test.py`) that `unreached` does not leave out."""
    tests = layout.located(tree).tests
    left = {(Path(tree) / p).resolve() for p in unreached}
    return [p for p in sorted(tests.rglob("*.py")) if (p.name.startswith("test_") or p.name.endswith("_test.py"))
            and p.resolve() not in left] if tests.is_dir() else []


def counted(text):
    """The number of tests a `--collect-only` run says it collected, else None."""
    found = COLLECTED.findall(text)
    return int(found[-1] or 0) if found else None


def runs_pytest(root, default):
    """Whether `[batch] tests` (`default` when it names none) runs pytest."""
    words = shlex.split(delivery(root).get("batch", {}).get("tests", default))
    return any(Path(word).name == "pytest" for word in words)


def done(root, tree, unreached, collect, default):
    """The parallelism of a done run in `tree` that leaves `unreached` out; `collect(args)` runs `[batch] tests`
    with `args` after its words, (command, completed process)."""
    if len(reached(tree, unreached)) > LIMIT or not runs_pytest(root, default):
        return PARALLEL
    _, ran = collect(["--collect-only"])
    count = counted(ran.stdout) if ran.returncode in (0, 5) else None
    return SERIAL if count is not None and count <= LIMIT else PARALLEL
