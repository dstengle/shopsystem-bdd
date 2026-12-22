"""The tests that failed in a task's last `work batch done`, run first by its next one (b474).

A refused `done` keeps the ids pytest's short summary names (`FAILED <id>`, `ERROR <id>`) in the git dir,
`<git common dir>/shopsystem-bdd/rerun/<the context's place>/<key>` (batch_git's `place`: a batch of another bounded
context may have the same number, i1870), never committed. The next `done` of that task runs those ids first: a fix
that still fails is refused in seconds; once they pass, the whole of `[batch] tests` is run, and a pass forgets them. A focused run that fails naming no test (an id gone, a usage error) falls back to the whole run.

At `work batch review` (`alone`, b1188, reviews r23) a whole run that failed naming tests runs those ids alone once
more: when they pass, nothing is kept and the ids are the scenarios that succeed alone, so a test broken only by the
load of the whole suite neither fails the review nor sends a judging agent; when some fail again, the refusal names
each that failed alone too with its failure in the run alone, and each that succeeded alone (`breaking_alone`, r30).
A run alone that names no failed test and does not hold ran none of them (r33, i1421): they neither succeed nor fail
alone, and the refusal names each with its failure in the whole run.

A test's id is the one the runner collects it by (`collected`, reviews r31, r32): a parallel run by xdist group
prints a failed test as `<id>@<group>`, which a run of it alone would not collect.

A test's failure (`failure`, batches r367) is the last lines the run printed of it: of its section in pytest's
failures report (`____ <test> ____`), its assertion and the end of its traceback, else its short summary line."""
import re

import outcome_read
from batch_git import common_dir, place

SUMMARY = re.compile(r"^(?:FAILED|ERROR) (\S.*?)(?: - .*)?$")
HEADER = re.compile(r"^_{3,} (.+?) _{3,}$")       # a section of pytest's failures or errors report
GROUP = re.compile(r"@[^\[\]@/:]+$")              # xdist's `@<group>` after an id of `--dist loadgroup`
LAST = 15           # the lines of a failure kept


def collected(test):
    """The id the runner collects the test by: `test` without the `@<group>` xdist prints after it."""
    return GROUP.sub("", test)


def failed(output):
    """The ids (`collected`) of the tests pytest's short summary names failed or in error, in its order, each once."""
    found = []
    for line in output.splitlines():
        match = SUMMARY.match(line.rstrip())
        if match and collected(match.group(1)) not in found:
            found.append(collected(match.group(1)))
    return found


def sections(output, test):
    """The lines, none blank, of each section of pytest's report in `output` headed by the name of the test `test`."""
    name, found, inside = test.rpartition("::")[2], [], False
    for line in output.splitlines():
        header = HEADER.match(line.rstrip())
        if header or line.startswith("==="):
            inside = bool(header) and header.group(1).split(" ")[-1].split(".")[-1] == name
            found += [[]] if inside else []
        elif inside and line.strip():
            found[-1].append(line.rstrip())
    return found


def failure(output, test):
    """The last lines `output` printed of the failed test `test`: its report section's, else its summary line."""
    found = [line for section in sections(output, test) for line in section]
    if found:
        return "\n".join(found[-LAST:])
    return next((line.rstrip() for line in output.splitlines() if SUMMARY.match(line.rstrip())
                 and collected(SUMMARY.match(line.rstrip()).group(1)) == test), "")


def named(output, ids):
    """A breaking run's names (batches r367): each failed test, `scenario:<id>`, then each one's failure,
    `failure:<text>` in the same order."""
    return ["scenario:%s" % i for i in ids] + ["failure:%s" % failure(output, i) for i in ids]


def said(output, ids):
    """The failures of a breaking run said after its refusal: `failure of <id>:` and its text, each."""
    return "".join("\n\nfailure of %s:\n%s" % (i, failure(output, i)) for i in ids)


def where(root, key):
    return common_dir(root) / "shopsystem-bdd" / "rerun" / place(root) / key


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
    return tried_alone(root, key, run, done)[0]


def tried_alone(root, key, run, done):
    """(`alone`'s ids, the run of them alone when it did not hold, else None)."""
    ids = failed(done.stdout + done.stderr)
    if outcome_read.holds(done) or not ids:
        return [], None
    again = run(ids)[1]
    if not outcome_read.holds(again):
        return [], again
    keep(root, key, [])
    return ids, None


def breaking_alone(done, again):
    """(names, text) of a whole run `done` whose failed tests did not all pass run again alone in `again` (reviews
    r30): each that failed alone too, `scenario:<id>`, its failure in the run alone, `failure:<text>`, then each that
    succeeded alone, `alone:<id>`; said: `succeeded alone:` those, then each failure as `said` says it. A run alone
    that names no failed test ran none of them (r33): each, `scenario:<id>`, and its failure in the whole run."""
    out = again.stdout + again.stderr
    broke = failed(out)
    if not broke:
        whole, ids = done.stdout + done.stderr, failed(done.stdout + done.stderr)
        return named(whole, ids), "\n\nnot run alone: %s%s" % (", ".join(ids), said(whole, ids))
    fine = [i for i in failed(done.stdout + done.stderr) if i not in broke]
    return (named(out, broke) + ["alone:%s" % i for i in fine],
            "\n\nsucceeded alone: %s%s" % (", ".join(fine) or "none", said(out, broke)))
