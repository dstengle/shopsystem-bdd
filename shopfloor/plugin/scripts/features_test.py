"""`shop features test <pytest arguments>`: a context's scenarios run by pytest with the plugin's pytest plugin
(`-p work_items`, so an `unbuilt:` id's scenario is a strict xfail) and the plugin's scripts last on PYTHONPATH, by the
interpreter that runs `shop` (batches r297, i1341). The batch brief gives each task's acceptance tests as this command
run by the base checkout's interpreter (batch_driver, b940), so its test invocation holds no variable and a session
granted that interpreter runs it as the brief says. Its outcome is said by pytest's exit
(`OUTCOMES`: passed, failed when a test failed or none was collected, broken when pytest itself could not run) and
its own exit is 0 but for broken (decision 0156, review finding f2). A leading `--root <folder>` runs pytest in that
folder, so the brief's command names the task's worktree and runs as given from any folder (batches r434, i1456).

Its answer is short (scenarios r96-r99, i1791): how many tests passed, alone; where tests broke, each by its pytest id
with the step it broke at and its error (features_breaks), then how many failed and passed and the file that keeps all
pytest printed, `KEPT` in the scratch folder of the context, the last run's in place of the one before. A run that did
not pass and names no test that broke (a usage error, an internal one), or that ran none (`--collect-only`), answers
with what pytest printed."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import adapter_cli_respond
import features_breaks
from adapter_cli_respond import say
from batch_git import scripts_env
from plumbing import layout, shop_layout
from plumbing.shop_refused import Refused

USAGE = "shop features test [--root <folder>] [<pytest argument>...]"
HELP = ("run the scenarios by pytest with `-p work_items` and the plugin's scripts on PYTHONPATH, in --root's folder "
        "when given first; every other argument after `test` is pytest's; prints how many passed and, of each test that "
        "broke, its name, step and error, with the file that keeps pytest's output; its outcome passed, failed or broken")
OUTCOMES = {0: "passed", 1: "failed", 5: "failed"}     # pytest's exits: 1 a test failed, 5 no test collected
KEPT = ("features-test", "output.txt")     # in the scratch folder, in a folder of its own that git ignores


def declare(sub):
    """The command's parser, for its help and the adapter contract's check: `run` reads its arguments itself, since
    every one but a leading --root is pytest's."""
    parser = sub.add_parser("test", usage=USAGE, help=HELP)
    parser.add_argument("--root", help="the folder pytest runs in, given first (default: the current directory)")
    parser.add_argument("arguments", nargs="*", metavar="ARGUMENT", help="an argument of pytest's")


def outcome(code):
    """The outcome of a pytest run that exited `code`: broken for an interruption, an internal or a usage error."""
    return OUTCOMES.get(code, "broken")


def kept(folder):
    """The file that keeps the output of a run in `folder`, its folder made: the scratch folder of its context, or the
    default layout's in a shop folder that lists contexts and holds none."""
    start = Path(folder or layout.start_folder()).resolve()
    try:
        lay = layout.of(start)
    except Refused as why:
        if why.reason != shop_layout.BARE:
            raise
        lay = layout.default(start)
    path = lay.scratch.joinpath(*KEPT)
    path.parent.mkdir(parents=True, exist_ok=True)
    (path.parent / ".gitignore").write_text("*\n", encoding="utf-8")
    return path


def pytest_run(args, folder, path):
    """Pytest's exit, and what features_breaks read of the run (None when it read none); all it printed kept at `path`
    once it ends, so that two runs at a time never mix their output there."""
    with tempfile.TemporaryDirectory(dir=path.parent) as own:
        printed, breaks = Path(own) / "printed", Path(own) / "breaks"
        with open(printed, "wb") as out:
            code = subprocess.call([sys.executable, "-m", "pytest", "-p", "work_items", "-p", "features_breaks", *args],
                                   env={**scripts_env(), features_breaks.ENV: str(breaks)}, cwd=folder, stdout=out,
                                   stderr=subprocess.STDOUT)
        os.replace(printed, path)
        return code, json.loads(breaks.read_text(encoding="utf-8")) if breaks.is_file() else None


def answer(said, found, path, none_collected=False):
    """What the command prints of a run whose outcome is `said`."""
    if found is None or said != "passed" and not found["breaks"] and not none_collected:
        return path.read_text(encoding="utf-8", errors="replace").rstrip("\n")
    if not found["breaks"]:
        return "%d passed" % found["passed"]
    lines = []
    for broke in found["breaks"]:
        lines += [broke["test"]] + (["  step: %s" % broke["step"]] if broke["step"] else [])
        lines.append("  error: %s" % broke["error"].replace("\n", "\n    "))
    return "\n".join(lines + ["%d failed, %d passed" % (len(found["breaks"]), found["passed"]), "output: %s" % path])


def run(args):
    """Run pytest with the plugin's pytest plugins and the given arguments, print its answer, say its outcome, and give
    the exit: 1 only when pytest broke. A context whose layout cannot be read is refused, its file named."""
    folder = None
    if args[:1] == ["--root"] or args[:1] and args[0].startswith("--root="):
        folder = args[1] if args[0] == "--root" and len(args) > 1 else args[0].partition("=")[2]
        args = args[2:] if args[0] == "--root" else args[1:]
        if not folder or not os.path.isdir(folder):
            sys.stderr.write("features test: --root names no folder: %s\n" % (folder or "(none)"))
            say("broken")
            return 1
    try:
        path = kept(folder)
    except Refused as why:     # a layout or shop file out of its form: pytest is not run
        sys.stderr.write(adapter_cli_respond.said("features", str(why)))
        say("refused")
        return 0
    code, found = pytest_run(args, folder, path)
    said = outcome(code)
    print(answer(said, found, path, code == 5), flush=True)
    if code == 5:
        sys.stderr.write("features test: no test was collected\n")
    say(said)
    return 1 if said == "broken" else 0
