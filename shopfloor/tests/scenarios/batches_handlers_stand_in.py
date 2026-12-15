"""The stand-in `claude` of a batch that `work batch run` takes to its graph in batches_world's repository (i1639):
each agent the graph asks keeps the batch's driving runs as it finds them (`held`, the first agent's), then replies, a
reviewer with no finding, so that the run ends done, and any other agent failed. No agent runs. It registers no
handler: the handlers of the runs it stands in for find it among the loaded modules when they run."""
import json
import os
import sys

import batch_driving

STAND_IN = """#!%s
import json, os, shutil, sys
if os.path.isfile(%r) and not os.path.isfile(%r):
    shutil.copyfile(%r, %r)
agent = sys.argv[sys.argv.index("--agent") + 1]
said = {"structured_output": {"outcome": "failed", "reason": "no agent runs here"}}
if agent == "pr-reviewer":
    said = {"result": "## Verdict\\n\\nReviewed.\\n\\n## Findings\\n\\nNone.\\n\\n" + json.dumps({"outcome": "done"})}
print(json.dumps({"type": "result", "total_cost_usd": 0.0, "is_error": False, **said}))
"""


def _snapshot(where):
    return where / "driving-runs-held.json"


def env(step, where, batch):
    """The variables of a run of the batch named `batch` whose agents the stand-in, in the folder `where`, answers:
    it first on the PATH."""
    stand_in = where / "stand-in" / "claude"
    stand_in.parent.mkdir(parents=True, exist_ok=True)
    runs, kept = str(batch_driving.where(step.repo, batch)), str(_snapshot(where))
    stand_in.write_text(STAND_IN % (sys.executable, runs, kept, runs, kept))
    stand_in.chmod(0o755)
    return {"PATH": os.pathsep.join([str(stand_in.parent), os.environ["PATH"]])}


def asked(where):
    """Whether the graph asked an agent."""
    return _snapshot(where).is_file()


def held(where):
    """The driving runs of the batch as the graph's first agent found them."""
    return json.loads(_snapshot(where).read_text(encoding="utf-8"))
