"""decisions' Then of a design-decision `work decision` wrote in the kind form (r27, b928), a `local` of
work_queue_world's table of decisions' g27 alone: the one file under `spec/decisions/` HEAD added is the decision of
the path the command printed, and module_forms' `kind` finds nothing that keeps it from the form."""
import subprocess
import sys
from pathlib import Path

from scenarios import module_forms

W = sys.modules["shop_work_queue_world"]


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "decisions" and "g27" in found.tags


@W.local("ThenDoes")
def conforms(step):
    """`the design-decision d2 conforms to the kind form`."""
    if step.term not in ("conform", "conforms") or not mine(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    rel = done.stdout.strip().splitlines()[-1]
    added = subprocess.run(["git", "show", "--name-only", "--diff-filter=A", "--format=", "HEAD", "--",
                            "spec/decisions/0*.md"], cwd=step.repo, capture_output=True, text=True).stdout.split()
    assert added == [rel], (added, rel)
    text = (step.repo / rel).read_text()
    assert not module_forms.kind(text, rel), (module_forms.kind(text, rel), text)
    return None
