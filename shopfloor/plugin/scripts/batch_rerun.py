"""The tests that failed in a task's last `work batch done`, run first by its next one (b474).

A refused `done` keeps the ids pytest's short summary names (`FAILED <id>`, `ERROR <id>`) in the git dir,
`<git common dir>/shopsystem-bdd/rerun/<key>`, never committed. The next `done` of that task runs those ids first: a
fix that still fails is refused in seconds; once they pass, the whole of `[batch] tests` is run, and a pass forgets
them. A focused run that fails naming no test (an id gone, a usage error) falls back to the whole run.

At `work batch review` (`alone`, b1188, reviews r23) a whole run that failed naming tests runs those ids alone once
more: when they pass, nothing is kept and the ids are the scenarios that succeed alone, so a test broken only by the
load of the whole suite neither fails the review nor sends a judging agent.

A test's failure (`failure`, batches r367) is the last lines the run printed of it: of its section in pytest's
failures report (`____ <test> ____`), its assertion and the end of its traceback, else its short summary line."""
import re

import outcome_read
from batch_git import common_dir

SUMMARY = re.compile(r"^(?:FAILED|ERROR) (\S.*?)(?: - .*)?$")
HEADER = re.compile(r"^_{3,} (.+?) _{3,}$")       # a section of pytest's failures or errors report
LAST = 15           # the lines of a failure kept


def failed(output):
    """The ids of the tests pytest's short summary names failed or in error, in its order, each once."""
    found = []
    for line in output.splitlines():
        match = SUMMARY.match(line.rstrip())
        if match and match.group(1) not in found:
            found.append(match.group(1))
    return found


def failure(output, test):
    """The last lines `output` printed of the failed test `test`: its report section's, else its summary line."""
    lines, name, found, inside = output.splitlines(), test.rpartition("::")[2], [], False
    for line in lines:
        header = HEADER.match(line.rstrip())
        if header or line.startswith("==="):
            inside = bool(header) and header.group(1).split(" ")[-1].split(".")[-1] == name
            continue
        if inside and line.strip():
            found.append(line.rstrip())
    if found:
        return "\n".join(found[-LAST:])
    return next((line.rstrip() for line in lines if SUMMARY.match(line.rstrip())
                 and SUMMARY.match(line.rstrip()).group(1) == test), "")


def named(output, ids):
    """A breaking run's names (batches r367): each failed test, `scenario:<id>`, then each one's failure,
    `failure:<text>` in the same order."""
    return ["scenario:%s" % i for i in ids] + ["failure:%s" % failure(output, i) for i in ids]


def said(output, ids):
    """The failures of a breaking run said after its refusal: `failure of <id>:` and its text, each."""
    return "".join("\n\nfailure of %s:\n%s" % (i, failure(output, i)) for i in ids)


def where(root, key):
    return common_dir(root) / "shopsystem-bdd" / "rerun" / key


def kept(root, key):
    path = where(root, key)
    return path.read_text().split("\n")[:-1] if path.is_file() else []


def keep(root, key, ids):
    """`ids` kept for the task `key`; none forgets what was kept."""
    path = where(root, key)
    if not ids:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(i + "\n" for i in ids))


def tests(root, key, run):
    """(command, completed process) of the task's tests: `run(args)` runs `[batch] tests` with `args` after it; the
    kept ids first, then, once they pass, the whole run, whose failures are kept."""
    return ran(root, key, run)[:2]


def ran(root, key, run):
    """(command, completed process, whether it is the whole run) of `tests`: false when the kept ids failed again."""
    ids = kept(root, key)
    if ids:
        command, done = run(ids)
        again = failed(done.stdout + done.stderr)
        if not outcome_read.holds(done) and again:
            keep(root, key, again)
            return command, done, False
    command, done = run(())
    keep(root, key, failed(done.stdout + done.stderr) if not outcome_read.holds(done) else [])
    return command, done, True


def alone(root, key, run, done):
    """The ids the failed whole run `done` named (never a focused run of kept ids, review-1 f1), when they pass run again alone (`run(ids)`), now forgotten; else none."""
    ids = failed(done.stdout + done.stderr)
    if outcome_read.holds(done) or not ids or not outcome_read.holds(run(ids)[1]):
        return []
    keep(root, key, [])
    return ids
