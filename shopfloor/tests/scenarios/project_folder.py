"""The repository of a scenario whose session works in a project folder (b1063): its top level a git repository of its
own, the temporary directory, and the scenario's repository (the `repo` fixture, the context folder every handler
writes and runs in) the project folder in it, named as the scenario names it (`p1`). work_queue_world's `init` commits
at that top level and makes no repository of the project folder's own. Standard library and spec_unbuilt."""
import re
import subprocess

import spec_unbuilt

WORKS = re.compile(r"\bworks in the project folder ([a-z]+\d+)\b")


def name(node):
    """The project folder the scenario of the test `node` says its session works in, or None."""
    found = spec_unbuilt.scenario_of(getattr(node, "obj", None) or getattr(node, "function", None))
    for step in (found.steps if found is not None else ()):
        match = WORKS.search(step.name)
        if match:
            return match.group(1)
    return None


def repository(tmp_path, node):
    """The scenario's repository: `tmp_path`, or of a session that works in a project folder that folder in it, with
    `tmp_path` made a git repository on main."""
    folder = name(node)
    if folder is None:
        return tmp_path
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    for key, value in (("user.name", "someone"), ("user.email", "someone@example.com"), ("commit.gpgsign", "false")):
        subprocess.run(["git", "config", key, value], cwd=tmp_path, check=True)
    (tmp_path / folder).mkdir()
    return tmp_path / folder

