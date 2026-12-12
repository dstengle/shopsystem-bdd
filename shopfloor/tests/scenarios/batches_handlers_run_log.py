"""Handlers of a batch's run log kept at its close (batches r424, r425, i1474), first in their keys' chains: the batch
made with the driver folder of a batch the graph runner ran, holding its brief and its run log (`node-runs.jsonl`),
then merged (the proposed change merged) or abandoned. The Then reads the run log in its place, as it was, and the
brief gone: the measurement of the batch reads the log after the close."""
import sys

import batch_git

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
GROUPS = {"g424", "g425"}
LOG = '{"run": 1, "operation": "build", "session": "s1"}\n'


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _folder(step):
    return batch_git.trees_dir(step.repo) / ("%s-driver" % T.batch_name(step, "b1"))


@first("GivenK", "run log")
def given_run_log(step):
    if not mine(step):
        return False
    T.given(step, "run log", step.names[0])
    return None


@first("GivenDoes", "has")
def given_has(step):
    """`the batch b1 has the run log r1`; any other `has` is left to the handlers after it."""
    if not mine(step) or not step.nps[0].startswith("the run log "):
        return False
    T.given(step, "run log", step.names[1])["batch"] = step.names[0]
    return None


def _driver_folder(step, name):
    """The driver folder of the batch the world made: its brief and the run log the Givens give it."""
    if not mine(step):
        return
    folder = _folder(step)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "brief.md").write_text("the batch brief\n")
    for log, found in step.context["given"].get("run log", {}).items():
        if found.get("batch") == name:
            (folder / "node-runs.jsonl").write_text(LOG)
            step.context["run log"] = (folder / "node-runs.jsonl", LOG)


T.AFTER_BATCH.append(_driver_folder)


@first("ThenDoes", "write")
def keeps(step):
    """`the batches service keeps the run log r1`: the log is where it was, as it was; the brief beside it is gone."""
    if not mine(step):
        return False
    path, text = step.context["run log"]
    assert path.read_text() == text, (step.text, path)
    assert not (path.parent / "brief.md").exists(), (step.text, sorted(p.name for p in path.parent.iterdir()))
    return None
