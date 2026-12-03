"""analysis-tools' project folder (code-analysis r22, b1064): the scenario's repository is the project folder, below the
top level of a git repository of its own (project_folder.py, the `repo` fixture), and `tools` runs from it, so the
Python files git names relative to that top level are the project folder's only relative to it. `a project folder
p1` and `this session works in the project folder p1` are what that fixture made."""
import sys

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py


@four("GivenK", "project folder", "analysis-tools")
def given_folder(step):
    """A project folder: the scenario's repository, which the `repo` fixture made below the top level."""
    assert step.repo.name == step.names[0], (step.text, step.repo)


@four("GivenDoes", "work", "analysis-tools")
def given_works(step):
    """`this session works in the project folder p1`: `tools` runs from the scenario's repository, a folder below the
    top level of its git repository."""
    assert (step.repo.parent / ".git").is_dir(), (step.text, "the project folder is not below a top level")
    assert not (step.repo / ".git").exists(), (step.text, "the project folder is a git repository of its own")
