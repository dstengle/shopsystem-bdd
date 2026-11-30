"""The one runner of the plugin's shop programs for its tests (b944, decision 0156): `run("work", "--root", repo, ...)`
runs a program, a name of `scripts/` or a path, and gives what it did as a `Ran`, whose meaning is read from the
outcome the program said and never from its exit alone.

A `Ran` is a CompletedProcess. Its `outcome` is the word of the last `outcome: <word>` line of stderr, which is taken
out of stderr, or under `--json` the outcome of the envelope on stdout, else None: a program that says none is read by
its exit. `gave(word)` is whether the run ended so; with no outcome said, refused, failed and broken are each an exit
other than 0, and done, returned and passed an exit 0. A program that says done, returned or passed and exits other
than 0 crashed after it, so its outcome is broken. `returncode` is 0 for done, returned and passed and 1 otherwise,
and `exit` the process's own.

`start` starts a program and `ran` waits for it, for runs at the same time. `of` reads a process run another way.
`usage_error` is whether a run was refused for a command no parser reads. test_shop_run holds that no test runs a shop
program another way."""
import json
import pathlib
import re
import subprocess
import sys

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"
HELD = ("done", "returned", "passed")
ERRING = ("refused", "failed", "broken")
SAID = re.compile(r"^outcome: (%s)[ \t]*(?:\n|\Z)" % "|".join(HELD + ERRING), re.MULTILINE)
ENVELOPE = {"outcome", "content", "errors", "notices"}


class Ran(subprocess.CompletedProcess):
    """What a run of a shop program did."""

    def __init__(self, args, exit, stdout, stderr, outcome):
        self.outcome, self.exit = outcome, exit
        held = exit == 0 if outcome is None else outcome in HELD
        super().__init__(args, 0 if held else 1, stdout, stderr)

    def gave(self, outcome):
        """Whether the run ended with `outcome`; by its exit, when it said none."""
        if outcome not in HELD + ERRING:
            raise ValueError("no outcome %r" % (outcome,))
        return self.outcome == outcome if self.outcome else (outcome in HELD) == (self.returncode == 0)


def _said(stdout, stderr, as_json):
    """The outcome said, and stderr without the line that says it."""
    lines = list(SAID.finditer(stderr or ""))
    if lines:
        last = lines[-1]
        return last.group(1), stderr[:last.start()] + stderr[last.end():]
    if as_json:
        try:
            envelope = json.loads(stdout or "")
        except ValueError:
            envelope = None
        if isinstance(envelope, dict) and set(envelope) == ENVELOPE and envelope["outcome"] in HELD + ERRING:
            return envelope["outcome"], stderr
    return None, stderr


def of(args, exit, stdout, stderr):
    """The `Ran` of a process of `args` that exited with `exit`, having printed `stdout` and `stderr`."""
    outcome, stderr = _said(stdout, stderr, "--json" in args)
    if outcome in HELD and exit != 0:
        outcome = "broken"
    return Ran(args, exit, stdout, stderr, outcome)


def argv(program, args, python=None):
    """The words that run `program`, a name of `scripts/` or a path, by `python`: an interpreter or its words."""
    words = [sys.executable] if python is None else [python] if isinstance(python, str) else list(python)
    return [*words, str(SCRIPTS / program), *map(str, args)]


def run(program, *args, python=None, check=False, **kwargs):
    """`program` run with `args`, `kwargs` being subprocess.run's; `check` raises on a run that did not hold."""
    if "stdout" not in kwargs and "stderr" not in kwargs:
        kwargs["capture_output"] = True
    process = subprocess.run(argv(program, args, python), text=True, **kwargs)
    done = of(process.args, process.returncode, process.stdout, process.stderr)
    if check and done.returncode:
        raise subprocess.CalledProcessError(done.exit, done.args, done.stdout, done.stderr)
    return done


def start(program, *args, python=None, **kwargs):
    """`program` started with `args`, for `ran`."""
    return subprocess.Popen(argv(program, args, python), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            **kwargs)


def ran(process, timeout=None):
    """What a program `start` started did, once it ended."""
    stdout, stderr = process.communicate(timeout=timeout)
    return of(process.args, process.returncode, stdout, stderr)


def usage_error(done):
    """Whether a run was refused for a command no parser reads: argparse's `usage:` on stderr."""
    return done.returncode != 0 and re.search(r"^usage: ", done.stderr, re.MULTILINE) is not None
