"""The tests that broke in a batch's test runs, kept whether or not a later run passes (b1196, batches r534, r535, reviews
r40-r42, measurement r27-r34), so that a flaky test can be told by its name across batches.

A test run of `work batch done` (operation `finish`) or `work batch review` (`submit`) that fails naming tests has each
kept (`keep`): the batch, the operation, the test's id, the first line of its error and the commit it ran on with that
commit's tree, one JSON line each in `<git common dir>/shopsystem-bdd/test-failures.jsonl`, shared by the worktrees and
never committed. No run removes one, and the ids batch_rerun keeps to run first, which a passing run forgets, are not
these.

Where such a test passed later is kept in the same file (`watched`): each run of a batch's tests is told by the pytest
plugin (work_items, the file `$SHOPSYSTEM_PASSED_REPORT` names) which tests passed, and only a test it names passed: one
skipped, failed as expected or not listed did not, and a run that wrote no report, as `[batch] tests` without the plugin,
tells no pass (i1829). Only a pass that changes what a kept failure says is written: the first on the commit it broke on
or on one of the same content, told by their trees as a finish's commit is made again with another id, else the first on
another.

The whole run of a submit is told the tests that did not pass too (`$SHOPSYSTEM_UNPASSED_REPORT`), and its verdicts are
kept for the commit it ran on (check_results, reviews r43, b1198) where the worktree had no uncommitted change.

`listed` reads them back for `shop measure list failures`. The git dir is one for every bounded context of a shop, so
each line names its context's folder, and a context reads its own. A file that cannot be written leaves the line out,
never failing the command; a line that does not read is passed over."""
import json
import tempfile
from pathlib import Path

import batch_rerun
import check_results
import outcome_read
from batch_git import GitFailed, common_dir, git, offset

FILE = "shopsystem-bdd/test-failures.jsonl"
ENV = "SHOPSYSTEM_PASSED_REPORT"      # work_items' PASSED_REPORT
UNPASSED = "SHOPSYSTEM_UNPASSED_REPORT"      # work_items' UNPASSED_REPORT
SAME, ANOTHER, NONE = "same commit", "another commit", "no commit"      # the later pass of a test failure


def path(root):
    return common_dir(root) / FILE


def _append(root, entries):
    here = offset(root).as_posix()
    try:
        where = path(root)
        where.parent.mkdir(parents=True, exist_ok=True)
        with open(where, "a", encoding="utf-8") as handle:
            handle.write("".join(json.dumps({"context": here, **entry}) + "\n" for entry in entries))
    except OSError:
        pass


def _entries(root):
    try:
        text = path(root).read_text(encoding="utf-8")
    except OSError:
        return []
    here, found = offset(root).as_posix(), []
    for line in text.splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if isinstance(entry, dict) and entry.get("context") == here:
            found.append(entry)
    return found


def _head(tree):
    """The commit `tree` is on and that commit's own tree, as an entry keeps them."""
    commit, content = git(tree, "rev-parse", "HEAD", "HEAD^{tree}").stdout.split()
    return {"commit": commit, "tree": content}


def _content(root, entry):
    """The git tree of an entry's commit; of one kept before trees were (i1829), read of the commit, None once it is
    gone."""
    if entry.get("tree"):
        return entry["tree"]
    try:
        return git(root, "rev-parse", "--verify", "--quiet", "%s^{tree}" % entry.get("commit")).stdout.strip()
    except GitFailed:
        return None


def _same(root, one, other):
    """Whether two entries' commits are one, or have the same content."""
    if one.get("commit") == other.get("commit"):
        return True
    content = _content(root, one)
    return content is not None and content == _content(root, other)


def error_line(output, test):
    """The first line of the error `output` printed of the failed test `test`: the first `E` line of its section of
    pytest's report, else what its short summary line says (of two sections of one name too, which tell no test
    apart), else the last lines' first."""
    sections = batch_rerun.sections(output, test)
    if len(sections) == 1:
        for line in sections[0]:
            if line.startswith("E  "):
                return line[1:].strip()
    for line in output.splitlines():
        match = batch_rerun.SUMMARY.match(line.rstrip())
        if match and batch_rerun.collected(match.group(1)) == test and " - " in line:
            return line.partition(" - ")[2].strip()
    return batch_rerun.failure(output, test).partition("\n")[0].strip()


def keep(root, tree, of, done, prefix=""):
    """Each test the run `done` names failed kept as a test failure of `of`, (batch, operation), on `tree`'s commit; none
    of a run of no batch's (`of` None), nor of one that holds. A test of another context's (batch_watched) is named with
    the `prefix` of its context folder, here and in `watched`."""
    output = done.stdout + done.stderr
    broke = batch_rerun.failed(output) if of and not outcome_read.holds(done) else []
    if broke:
        head = _head(tree)
        _append(root, [{"kept": "failure", "batch": of[0], "operation": of[1], "test": prefix + test,
                        "error": error_line(output, test), **head} for test in broke])


def watched(root, tree, run, submit=False, prefix=""):
    """`run(args, env)`, a run of a batch's tests in `tree`, as a run of `args` that keeps the later passes it tells
    and, the whole run (no `args`) of a `submit`, its verdicts for the commit of `tree`."""
    def ran(args):
        commit = check_results.head(tree) if submit and not args else None
        with tempfile.TemporaryDirectory() as own:
            report, others = Path(own) / "passed", Path(own) / "unpassed"
            command, done = run(args, {ENV: str(report), UNPASSED: str(others)})
            said = report.read_text(encoding="utf-8").splitlines() if report.is_file() else []
            if commit and report.is_file() and others.is_file() and check_results.head(tree) == commit:
                _verdicts(tree, commit, said, others.read_text(encoding="utf-8").splitlines(), done)
        _passed(root, tree, {prefix + t for t in {batch_rerun.collected(t) for t in said} - set(
            batch_rerun.failed(done.stdout + done.stderr))})
        return command, done
    return ran


def _verdicts(tree, commit, passed, unpassed, done):
    """The verdicts of the whole run `done` kept for `commit`; a test its output names failed, as in its teardown, did
    not pass."""
    bad = {batch_rerun.collected(t) for t in unpassed} | set(batch_rerun.failed(done.stdout + done.stderr))
    check_results.keep_tests(tree, commit, {batch_rerun.collected(t) for t in passed} - bad, bad)


def _passed(root, tree, tests):
    """The tests of `tests` whose pass on `tree`'s commit changes the later pass of a kept failure, kept."""
    open_ = [(entry, later) for entry, later in _failures(root) if entry.get("test") in tests and later != SAME]
    if open_:
        head = _head(tree)
        _append(root, [{"kept": "pass", "test": test, **head} for test in sorted({
            entry["test"] for entry, later in open_ if later == NONE or _same(root, entry, head)})])


def _failures(root):
    """Each kept failure's entry of the context `root` with its later pass, in the order kept."""
    found = []
    for entry in _entries(root):
        if entry.get("kept") == "failure":
            found.append([entry, NONE])
        elif entry.get("kept") == "pass":
            for pair in found:
                if pair[0].get("test") == entry.get("test") and pair[1] != SAME:
                    pair[1] = SAME if _same(root, pair[0], entry) else ANOTHER
    return found


def listed(root):
    """Every test failure kept of the context `root`, in the order kept: {batch, batch operation, test, error line,
    commit, later pass}, its later pass where the test passed after it: on its own commit or one of the same content, only
    on another, or on none."""
    return [{"batch": entry.get("batch"), "batch operation": entry.get("operation"), "test": entry.get("test"),
             "error line": entry.get("error"), "commit": entry.get("commit"), "later pass": later}
            for entry, later in _failures(root)]


def said(rows):
    """`listed`'s rows for a person."""
    if not rows:
        return "no test failure is kept"
    return "\n".join("%s\n  %s of %s on commit %s\n  error: %s\n  later pass: %s" % (
        row["test"], row["batch operation"], row["batch"], (row["commit"] or "")[:12], row["error line"],
        row["later pass"]) for row in rows)
