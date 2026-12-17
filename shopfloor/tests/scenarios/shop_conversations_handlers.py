"""The handlers of features/shop-conversations.feature (shop-conversations r2-r4, i1711, i1714): each When runs `work
converse` in the world's repository on the conversation message `MESSAGE`, with the conversation handoff `HANDOFF`
where a step names one, its shop agent a stand-in `claude` first on the PATH (`STAND_IN`), which keeps the words it was
run with and answers `ANSWER`, or fails where the When says the shop agent fails. No agent runs. The Givens keep
nothing but whether a handoff is named; the Thens read the words the stand-in was run with and the command's
envelope."""
import json
import os
import sys
import tempfile
from pathlib import Path

import shop_run
from plumbing import domain_envelope

W = sys.modules["shop_work_queue_world"]
MESSAGE = "What is the next batch going to build?"
HANDOFF = "The person asked earlier which items are ready."
ANSWER = "The next batch builds the item i7, the one ready item."
STAND_IN = """#!%s
import json, sys
with open(%r, "w", encoding="utf-8") as f:
    json.dump(sys.argv[1:], f)
if %r:
    print(json.dumps({"type": "result", "is_error": True, "result": "the agent stopped"}))
    sys.exit(1)
print(json.dumps({"type": "result", "is_error": False, "result": %r}))
"""


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "shop-conversations"


def world(step):
    return step.context.setdefault("shop conversation", {"handoff": False})


def given(step):
    """`a conversation handoff c2`: the When names the handoff; every other Given is the When's own run."""
    if not mine(step):
        return False
    if "conversation handoff" in step.text:
        world(step)["handoff"] = True
    return None


def when(step):
    """`work converse` run on the message, with the handoff where one is named, its shop agent the stand-in."""
    if not mine(step):
        return False
    w = world(step)
    folder = Path(tempfile.mkdtemp(prefix="shop-agent-"))
    said = folder / "said.json"
    claude = folder / "claude"
    claude.write_text(STAND_IN % (sys.executable, str(said), " fails " in step.text, ANSWER), encoding="utf-8")
    claude.chmod(0o755)
    words = ["converse", "--message", MESSAGE, "--json"]
    if w["handoff"]:
        words += ["--handoff", HANDOFF]
    done = shop_run.run("work", *words, cwd=step.repo,
                        env=dict(os.environ, PATH=os.pathsep.join([str(folder), os.environ["PATH"]])))
    w["done"], w["envelope"] = done, domain_envelope.read(done.stdout)
    step.context["result"] = done
    w["said"] = json.loads(said.read_text(encoding="utf-8")) if said.is_file() else None
    return None


def then(step):
    """The shop agent asked (r4), the run's answer returned (r2), its failure the run's, naming the message (r3), its
    node run denying no tool call (r4)."""
    if not mine(step) or "done" not in world(step):
        return False
    w, text = world(step), step.text
    done, envelope, said = w["done"], w["envelope"], w["said"]
    if " answers the conversation message " in text:
        assert said is not None and said[said.index("--agent") + 1] == "shop-agent", said
        prompt = said[said.index("-p") + 1]
        assert MESSAGE in prompt and (HANDOFF in prompt) == (" with the conversation handoff " in text), prompt
    elif "completes the request to take forward" in text or "exits successfully to take forward" in text:
        assert done.returncode == 0 and envelope.outcome == "done", (done.stdout, done.stderr)
    elif "returns the conversation answer" in text:
        assert envelope.content["conversation answer"] == ANSWER, envelope
    elif "fails the request to take forward" in text:
        assert envelope.outcome == "failed", (done.stdout, done.stderr)     # its exit 0, as decision 0156 says
    elif "names the conversation message" in text:
        assert "conversation message:%s" % MESSAGE in [n for e in envelope.errors for n in e["names"]], envelope
    elif "denies no tool call" in text:     # r4: bypassing permissions, and no allow-list narrowing them
        assert said is not None and "--allowedTools" not in said, said
        assert "--permission-mode" in said and said[said.index("--permission-mode") + 1] == "bypassPermissions", said
    elif " the node run " in text:          # r4: the shop agent's answer node was run, its words kept by the stand-in
        assert said is not None and said[said.index("--agent") + 1] == "shop-agent", said
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenRuns", "GivenRequests"):
    W.local(_template)(given)
for _template in ("WhenRuns", "WhenRequests", "WhenHappens", "WhenDoes"):
    W.local(_template)(when)
for _template in ("ThenDoes", "ThenExitsOk", "ThenExitsErr", "ThenPrints", "ThenK_A", "ThenCompletes"):
    W.local(_template)(then)
for _operation in ("shop.converse", "shop agent.answer"):
    sys.modules["vocab"].handler("WhenRequests", _operation)(when)     # claims `features vocab --check` sees
# ThenDoes answer: context_runs_handlers_then claims it; `then` above is reached through W.local's chain all the same
