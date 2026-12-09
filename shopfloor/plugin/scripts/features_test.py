"""`shop features test <pytest arguments>`: a context's scenarios run by pytest with the plugin's pytest plugin
(`-p work_items`, so an `unbuilt:` id's scenario is a strict xfail) and the plugin's scripts last on PYTHONPATH, by the
interpreter that runs `shop` (batches r297, i1341). The batch brief gives each task's acceptance tests as this command
run by the base checkout's interpreter (batch_driver, b940), so its test command holds no variable and a session
granted that interpreter runs it as the brief says. Its output is pytest's; its outcome is said by pytest's exit
(`OUTCOMES`: passed, failed when a test failed or none was collected, broken when pytest itself could not run) and
its own exit is 0 but for broken (decision 0156, review finding f2)."""
import subprocess
import sys

from adapter_cli_respond import say
from batch_git import scripts_env

USAGE = "shop features test [<pytest argument>...]"
HELP = ("run the scenarios by pytest with `-p work_items` and the plugin's scripts on PYTHONPATH; every argument "
        "after `test` is pytest's; its outcome passed, failed or broken")
OUTCOMES = {0: "passed", 1: "failed", 5: "failed"}     # pytest's exits: 1 a test failed, 5 no test collected


def outcome(code):
    """The outcome of a pytest run that exited `code`: broken for an interruption, an internal or a usage error."""
    return OUTCOMES.get(code, "broken")


def run(args):
    """Run pytest with the plugin's pytest plugin and the given arguments, say its outcome, and give the exit:
    1 only when pytest broke."""
    sys.stdout.flush()
    code = subprocess.call([sys.executable, "-m", "pytest", "-p", "work_items", *args], env=scripts_env())
    said = outcome(code)
    if code == 5:
        sys.stderr.write("features test: no test was collected\n")
    say(said)
    return 1 if said == "broken" else 0
