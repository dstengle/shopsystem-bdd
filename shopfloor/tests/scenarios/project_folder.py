"""The repository of a scenario whose session works in a project folder (b1063): its top level a git repository of its
own, the temporary directory, and the scenario's repository (the `repo` fixture, the context folder every handler
writes and runs in) the project folder in it, named as the scenario names it (`p1`). work_queue_world's `init` commits
at that top level and makes no repository of the project folder's own. Standard library and spec_unbuilt."""
import re
import subprocess

import spec_unbuilt

WORKS = re.compile(r"\bworks in the project folder ([a-z]+\d+)\b")
HOLDS = re.compile(r"^the context folder ([a-z]+\d+) holds this repository$")
NAMED = "the context folder %s has the context name "


def name(node):
    """The project folder the scenario of the test `node` says its session works in, or the context folder of a shop
    file's that holds this repository and has a context name (batches r485-r488, b1027), or None."""
    found = spec_unbuilt.scenario_of(getattr(node, "obj", None) or getattr(node, "function", None))
    steps = [step.name for step in (found.steps if found is not None else ())]
    for text in steps:
        match = WORKS.search(text) or HOLDS.match(text)
        if match and (match.re is WORKS or any(t.startswith(NAMED % match.group(1)) for t in steps)):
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

