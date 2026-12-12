"""`shop features test <pytest arguments>`: a context's scenarios run by pytest with the plugin's pytest plugin
(`-p work_items`, so an `unbuilt:` id's scenario is a strict xfail) and the plugin's scripts last on PYTHONPATH, by the
interpreter that runs `shop` (batches r297, i1341). The batch brief gives each task's acceptance tests as this command
run by the base checkout's interpreter (batch_driver, b940), so its test invocation holds no variable and a session
granted that interpreter runs it as the brief says. Its output is pytest's; its outcome is said by pytest's exit
(`OUTCOMES`: passed, failed when a test failed or none was collected, broken when pytest itself could not run) and
its own exit is 0 but for broken (decision 0156, review finding f2). A leading `--root <folder>` runs pytest in that
folder, so the brief's command names the task's worktree and runs as given from any folder (batches r434, i1456)."""
import os
import subprocess
import sys

from adapter_cli_respond import say
from batch_git import scripts_env

USAGE = "shop features test [--root <folder>] [<pytest argument>...]"
HELP = ("run the scenarios by pytest with `-p work_items` and the plugin's scripts on PYTHONPATH, in --root's folder "
        "when given first; every other argument after `test` is pytest's; its outcome passed, failed or broken")
OUTCOMES = {0: "passed", 1: "failed", 5: "failed"}     # pytest's exits: 1 a test failed, 5 no test collected


def outcome(code):
    """The outcome of a pytest run that exited `code`: broken for an interruption, an internal or a usage error."""
    return OUTCOMES.get(code, "broken")


def run(args):
    """Run pytest with the plugin's pytest plugin and the given arguments, say its outcome, and give the exit:
    1 only when pytest broke."""
    folder = None
    if args[:1] == ["--root"] or args[:1] and args[0].startswith("--root="):
        folder = args[1] if args[0] == "--root" and len(args) > 1 else args[0].partition("=")[2]
        args = args[2:] if args[0] == "--root" else args[1:]
        if not folder or not os.path.isdir(folder):
            sys.stderr.write("features test: --root names no folder: %s\n" % (folder or "(none)"))
            say("broken")
            return 1
    sys.stdout.flush()
    code = subprocess.call([sys.executable, "-m", "pytest", "-p", "work_items", *args], env=scripts_env(), cwd=folder)
    said = outcome(code)
    if code == 5:
        sys.stderr.write("features test: no test was collected\n")
    say(said)
    return 1 if said == "broken" else 0
