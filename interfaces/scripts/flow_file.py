"""The flows of a channel as its file `channels/<name>.toml` keeps them, beside its pages (channel_file):

    [[flows]]
    name = "read-an-item"
    entry = "work"                         # the page the task starts at
    done = ["item"]                        # each page the task is done at

    [flows.task]
    name = "Read an item"
    outcome = "<one sentence: what is true once the task is done>"

    [[flows.steps]]
    name = "open-the-item"
    leaves = "work"                        # from a page
    enters = "item"                        # to a page
    operation = "pages.open"               # by an operation a surface in a place of the page it leaves offers
    guard = "<the state it is taken in>"   # in words, where it is taken only in some state
"""
from dataclasses import dataclass

from table_form import Malformed, held, named

FLOW_KEYS = {"name": str, "entry": str, "done": list, "task": dict, "steps": list}
TASK_KEYS = {"name": str, "outcome": str}
STEP_KEYS = {"name": str, "leaves": str, "enters": str, "operation": str, "guard": str}


@dataclass(frozen=True)
class Step:
    name: str
    leaves: str
    enters: str
    operation: str
    guard: str | None = None


@dataclass(frozen=True)
class Flow:
    name: str
    task: str           # the name of its task
    outcome: str        # what is true once the task is done
    entry: str
    done: tuple
    steps: tuple

    def pages(self):
        """The name of each page of the flow, once: its entry page, those its steps leave and enter, its done pages."""
        ends = [page for step in self.steps for page in (step.leaves, step.enters)]
        return list(dict.fromkeys([self.entry, *ends, *self.done]))


def read(tables):
    """The flows of the tables under `flows` of a channel's file."""
    return tuple(named(tables, "name", "flow", _flow).values())


def _flow(table, what):
    held(table, FLOW_KEYS, what, ("entry",))
    done = table.get("done", [])
    if not done or not all(isinstance(page, str) and page.strip() for page in done):
        raise Malformed("done of %s is not a list of one or more page names" % what)
    if "task" not in table:
        raise Malformed("%s has no task" % what)
    held(table["task"], TASK_KEYS, "the task of %s" % what, ("name", "outcome"))
    if not table.get("steps"):
        raise Malformed("%s has no steps" % what)
    return Flow(table["name"], table["task"]["name"], table["task"]["outcome"], table["entry"], tuple(done),
                tuple(named(table["steps"], "name", "step", _step).values()))


def _step(table, what):
    held(table, STEP_KEYS, what, ("leaves", "enters", "operation") + (("guard",) if "guard" in table else ()))
    return Step(**table)
