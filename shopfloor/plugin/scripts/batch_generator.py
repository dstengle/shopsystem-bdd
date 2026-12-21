"""A feature written by the generator the tree holds (b740, batches r170): a tree that holds the plugin's own feature
generator (`scripts/features` and `scripts/features_generate.py`: the repository is the plugin, and a batch's
workspace may hold a newer generator than the checkout a command runs in) has its features written by that tree's
`scripts/features generate --root <tree>`, run with this interpreter in a process of its own; any other tree (a
consumer's, whose generator is the plugin's own) by features_generate in this process. Read by spec_apply's
prepare and by batch_reached, so `work batch start`, `park` and `amend` all write with the tree's generator. A
run holds by the outcome it says (outcome_read, b943). A run that outlasts its time limit
(`$SHOPSYSTEM_GENERATE_TIMEOUT` seconds, default 600) or cannot be
started is a GenerateError naming the feature generator (`Unresponsive`, b871), which those commands refuse with (b749, batches r175,
r176)."""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import features_generate
import outcome_read
from plumbing import layout

TIMEOUT = 600
PROGRAM = "features"     # the generator's script, in a code folder


class Unresponsive(features_generate.GenerateError):
    """A run of the tree's generator that outlasts its time limit or cannot start: the feature generator
    unresponsive (b871), the refusal reason of the specification service's apply."""

    def __init__(self, message, program):
        super().__init__(message)
        self.program = str(program)


def _timeout():
    """The time limit of a run of the tree's generator, in seconds."""
    try:
        return float(os.environ.get("SHOPSYSTEM_GENERATE_TIMEOUT", TIMEOUT))
    except ValueError:
        return TIMEOUT


def _program(tree):
    """The tree's own `features` in its code folders, or None when it holds no generator of its own."""
    for scripts in layout.located(tree).code:
        found = scripts / PROGRAM
        if found.is_file() and (scripts / "features_generate.py").is_file():
            return found
    return None


def _run(program, *args):
    """The tree's `features` run with this interpreter, its own scripts first on its path (none inherited); a run
    that outlasts its time limit or cannot start a GenerateError naming the feature generator and why."""
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    limit = _timeout()
    try:
        return subprocess.run([sys.executable, str(program), *args], capture_output=True, text=True, env=env,
                              timeout=limit, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        raise Unresponsive("the feature generator %s timed out after %g s" % (program, limit), program) from None
    except OSError as err:
        raise Unresponsive("the feature generator %s could not start: %s" % (program, err), program) from None


def generate(tree, path):
    """The feature of the capability file `path` as the tree's generator writes it, None when it writes none (a
    capability whose every line is retired, i1664); GenerateError when it refuses."""
    program = _program(tree)
    if program is None:
        if features_generate.retired(tree, path):
            return None
        with contextlib.redirect_stderr(io.StringIO()):     # the groups it skips are the bar's to name
            return features_generate.generate(tree, path)
    done = _run(program, "generate", "--root", str(tree), "--preview", str(path))
    if not outcome_read.holds(done):
        said = [line for line in done.stderr.splitlines() if line.strip() and "goes in the next release" not in line
                and not outcome_read.of(line)]
        raise features_generate.GenerateError(said[-1] if said else outcome_read.why(done))
    return done.stdout or None


def written(tree, paths):
    """{path: its feature, or None when the generator writes none} of each capability file of `paths`, by one run of the
    tree's own generator; {} when the tree holds none, GenerateError when the run does not hold (b893)."""
    program = _program(tree)
    if program is None or not paths:
        return {}
    with tempfile.TemporaryDirectory() as out:
        done = _run(program, "--dir", out, "generate", "--root", str(tree), *[Path(p).stem for p in paths])
        if not outcome_read.holds(done):
            raise features_generate.GenerateError(outcome_read.why(done) + "".join(
                "\n" + line for line in done.stderr.splitlines()[-5:]))
        return {p: _read(Path(out) / ("%s.feature" % Path(p).stem)) for p in paths}


def generate_all(tree, paths):
    """{path: its feature, or None when the generator refuses it or writes none} of each capability file of `paths`:
    one run of the tree's own generator for them all, each by itself when that run fails (b749: times out or cannot
    start among them)."""
    with contextlib.suppress(features_generate.GenerateError):
        found = written(tree, paths)
        if found:
            return found
    found = {}
    for path in paths:
        try:
            found[path] = generate(tree, path)
        except features_generate.GenerateError:
            found[path] = None
    return found


def _read(path):
    return path.read_text() if path.is_file() else None
