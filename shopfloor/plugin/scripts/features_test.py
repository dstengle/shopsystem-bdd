"""`shop features test <pytest arguments>`: a context's scenarios run by pytest with the plugin's pytest plugin
(`-p work_items`, so an `unbuilt:` id's scenario is a strict xfail) and the plugin's scripts last on PYTHONPATH, by the
interpreter that runs `shop` (batches r297, i1341). The batch brief gives each task's acceptance tests as this command
run by the base checkout's interpreter (batch_driver, b940), so its test command holds no variable and a session
granted that interpreter runs it as the brief says. Its output and exit are pytest's."""
import os
import sys

from batch_git import scripts_env

USAGE = "shop features test [<pytest argument>...]"
HELP = ("run the scenarios by pytest with `-p work_items` and the plugin's scripts on PYTHONPATH; every argument "
        "after `test` is pytest's")


def run(args):
    """Replace this process by pytest with the plugin's pytest plugin and the given arguments."""
    command = [sys.executable, "-m", "pytest", "-p", "work_items", *args]
    sys.stdout.flush()
    os.execve(sys.executable, command, scripts_env())
