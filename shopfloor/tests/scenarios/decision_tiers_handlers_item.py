"""decisions' `work decision --item` (g33, r33, b207), `local`s of work_queue_world's table of g33 alone: the Thens
that `work decision` keeps one kept change, the commit HEAD made since the run began, holding the design-decision it
printed, and that the kept change cites the item: its message's `Item:` trailer names the item a Given wrote."""
import subprocess
import sys
from pathlib import Path

W = sys.modules["shop_work_queue_world"]


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "decisions" and "g33" in found.tags


def git(step, *args):
    return subprocess.run(["git", *args], cwd=step.repo, capture_output=True, text=True, check=True).stdout


def kept(step):
    """The one commit the run made: HEAD, whose parent is the head before it, holding the decision it printed."""
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    assert git(step, "rev-parse", "HEAD^").strip() == git(step, "rev-parse", step.context["head"]).strip(), \
        git(step, "log", "--oneline", "-3")
    rel = done.stdout.strip().splitlines()[-1]
    assert rel in git(step, "show", "--name-only", "--format=", "HEAD").split(), rel
    return git(step, "rev-parse", "HEAD").strip()


@W.local("ThenDoes")
def keeps_change(step):
    """`work` writes (the decisions service keeps) the kept change k1: the commit the run made."""
    if step.term != "write" or not mine(step) or not step.nps[-1].startswith("the kept change "):
        return False
    step.context.setdefault("kept", {})[step.names[-1]] = kept(step)
    return None


@W.local("ThenDoes")
def cites_item(step):
    """`the kept change k1 cites the item i1`: its message's `Item:` trailers are the item's name, nothing else."""
    if step.term not in ("cite", "cites") or not mine(step):
        return False
    change, item = step.names
    sha = step.context.get("kept", {}).get(change) or kept(step)
    cited = git(step, "log", "-1", "--format=%(trailers:key=Item,valueonly)", sha).split()
    assert cited == [Path(step.context["items"][item]).stem], (cited, git(step, "log", "-1", "--format=%B", sha))
    return None
