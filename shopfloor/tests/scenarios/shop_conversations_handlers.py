"""The handlers of features/shop-conversations.feature (shop-conversations r2, r3, r5-r10, i1711, i1871): each When
runs `work converse` in the world's repository on a conversation message with its conversation handoff, its shop agent
a stand-in `claude` first on the PATH (`STAND_IN`), which keeps the words of each of its runs: the answering agent
gives `ANSWER`, the judging one the route `JUDGED`, and the one the When says fails fails. No agent runs. The Givens
choose the message: one a route rule matches by its words (`RULED`), by the question its handoff leaves open where the
handoff is given (`ASSENT`, r5), or none (`UNRULED`) where no rule matches or the shop agent judges. The Thens read the
words the stand-in was run with and the command's envelope."""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import shop_run
from plumbing import domain_envelope, plugin_home

W = sys.modules["shop_work_queue_world"]
RULED, RULED_ROUTE = "Is anything running?", "recall"
ASSENT, ASSENT_ROUTE = "Yes, go ahead.", "build"        # its route is told by the open question of HANDOFF alone
UNRULED, JUDGED = "The board feels crowded to me.", "discuss"
HANDOFF = "The person asked earlier which items are ready.\n\nThe item i7 is. Shall I start a batch on it?"
ANSWER = "The next batch builds the item i7, the one ready item."
AGENTS = {"answer": "shop-agent", "judge": "message-router"}
TOOLS = {"writing": ["Edit", "Write", "Bash"], "read-only": ["Read"]}
STAND_IN = """#!%s
import json, sys
agent = sys.argv[sys.argv.index("--agent") + 1]
with open(%r, "a", encoding="utf-8") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
if agent == %r:
    print(json.dumps({"type": "result", "is_error": True, "result": "the agent stopped"}))
    sys.exit(1)
print(json.dumps({"type": "result", "is_error": False, "result": %r if agent == "message-router" else %r}))
"""


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "shop-conversations"


def world(step):
    return step.context.setdefault("shop conversation", {"message": RULED, "tools": {}, "node": None})


def given(step):
    """The message the scenario is about, and the tool of each tool call whose effect it names; every other Given is
    the When's own run."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    effect = re.search(r"the effect of the tool call (\w+) is `([\w-]+)`", text)
    if effect:
        taken = [tool for tool in w["tools"].values() if tool in TOOLS[effect.group(2)]]
        w["tools"][effect.group(1)] = TOOLS[effect.group(2)][len(taken)]
    elif text.startswith("no route rule matches") or " judges the conversation message " in text:
        w["message"] = UNRULED
    elif re.search(r"\ba conversation handoff\b", text):
        w["message"] = ASSENT
    return None


def when(step):
    """`work converse` run on the message with the handoff, its shop agent the stand-in."""
    if not mine(step):
        return False
    w = world(step)
    folder = Path(tempfile.mkdtemp(prefix="shop-agent-"))
    said = folder / "said.jsonl"
    fails = next((AGENTS[operation] for operation in AGENTS
                  if "fails the request to %s " % operation in step.text), None)
    w["judge failed"] = fails == AGENTS["judge"]
    claude = folder / "claude"
    claude.write_text(STAND_IN % (sys.executable, str(said), fails, "It says how a page is.\n\nroute: %s" % JUDGED,
                                  ANSWER), encoding="utf-8")
    claude.chmod(0o755)
    done = shop_run.run("work", "converse", "--message", w["message"], "--handoff", HANDOFF, "--json", cwd=step.repo,
                        env=dict(os.environ, PATH=os.pathsep.join([str(folder), os.environ["PATH"]])))
    w["done"], w["envelope"] = done, domain_envelope.read(done.stdout)
    step.context["result"] = done
    lines = said.read_text(encoding="utf-8").splitlines() if said.is_file() else []
    w["runs"] = {words[words.index("--agent") + 1]: words for words in map(json.loads, lines)}
    w["order"] = [words[words.index("--agent") + 1] for words in map(json.loads, lines)]
    return None


def asked(w, operation):
    """The words the operation's agent was run with, its prompt holding the message and its handoff."""
    words = w["runs"].get(AGENTS[operation])
    assert words is not None, (operation, w["order"], w["done"].stdout, w["done"].stderr)
    prompt = words[words.index("-p") + 1]
    assert w["message"] in prompt and HANDOFF in prompt, prompt
    return words


def granted(words):
    """The permission mode and the allow-list an agent was run with."""
    mode = words[words.index("--permission-mode") + 1]
    return mode, words[words.index("--allowedTools") + 1:] if "--allowedTools" in words else None


def denies(words, tool):
    """Whether the run denies a call of the tool: neither its grants nor its agent's definition give it."""
    mode, allowed = granted(words)
    definition = (plugin_home.AGENTS / ("%s.md" % words[words.index("--agent") + 1])).read_text(encoding="utf-8")
    declared = re.search(r"(?m)^tools: (.+)$", definition).group(1).split(", ")
    if mode == "bypassPermissions" and allowed is None:
        return False
    assert mode == "dontAsk", words         # any other mode asks, or accepts edits
    return not any(re.match(r"%s\b" % tool, one) for one in allowed or []) and tool not in declared


def expected(w):
    """The route the message takes: its route rule's, the judged one, or `answer` where the judging failed."""
    if w["message"] != UNRULED:
        return {RULED: RULED_ROUTE, ASSENT: ASSENT_ROUTE}[w["message"]]
    return "answer" if w["judge failed"] else JUDGED


def then_route(w, text):
    """The conversation route kept (r5, r6, r9, r10), the judging agent run, first, only where no rule matches."""
    kept, named = w["envelope"].content["conversation route"], re.search(r" is `(\w+)`", text)
    assert kept == (named.group(1) if named else expected(w)), w["envelope"]
    judged = ["message-router"] if w["message"] == UNRULED else []
    assert w["order"] == judged + ["shop-agent"], w["order"]


def then(step):
    """The message routed, judged and answered, each with its handoff and in a node run with its grants, and the run's
    answer returned (r2) or its failure the run's, naming the message (r3)."""
    if not mine(step) or "done" not in world(step):
        return False
    w, text = world(step), step.text
    done, envelope = w["done"], w["envelope"]
    denied = re.search(r" (denies|does not deny) the tool call (\w+)", text)
    if " routes the conversation message " in text or "conversation route" in text:
        then_route(w, text)
    elif " answers the conversation message " in text or " judges the conversation message " in text:
        w["node"] = asked(w, "judge" if " judges " in text else "answer")
    elif " has the conversation handoff " in text:      # every agent run of the message is given its handoff
        assert w["order"], (done.stdout, done.stderr)
        for operation, agent in AGENTS.items():
            if agent in w["order"]:
                asked(w, operation)
    elif "completes the request to take forward" in text or "exits successfully to take forward" in text:
        assert done.returncode == 0 and envelope.outcome == "done", (done.stdout, done.stderr)
    elif "returns the conversation answer" in text:
        assert envelope.content["conversation answer"] == ANSWER, envelope
    elif "fails the request to take forward" in text:
        assert envelope.outcome == "failed", (done.stdout, done.stderr)     # its exit 0, as decision 0156 says
    elif "names the conversation message" in text:
        assert "conversation message:%s" % w["message"] in [n for e in envelope.errors for n in e["names"]], envelope
    elif "denies no tool call" in text:     # bypassing permissions, and no allow-list narrowing them
        assert granted(w["node"]) == ("bypassPermissions", None), w["node"]
    elif denied:
        assert denies(w["node"], w["tools"][denied.group(2)]) == (denied.group(1) == "denies"), (text, w["node"])
    elif " keeps the node run " in text:    # the node of the operation the Then before named, its words kept
        assert w["node"] is not None, w["order"]
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenRuns", "GivenRequests"):
    W.local(_template)(given)
for _template in ("WhenRuns", "WhenRequests", "WhenHappens", "WhenDoes"):
    W.local(_template)(when)
for _template in ("ThenDoes", "ThenExitsOk", "ThenExitsErr", "ThenPrints", "ThenK_A", "ThenCompletes",
                  "ThenDoesNot"):
    W.local(_template)(then)
for _operation in ("shop.converse", "shop agent.answer", "shop.route", "shop agent.judge"):
    sys.modules["vocab"].handler("WhenRequests", _operation)(when)     # claims `features vocab --check` sees


def untaken(step):
    """The registry's own handler of the keys below, reached only by a step `then` did not take."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


for _key in (("ThenDoes", "judge"), ("ThenDoesNot", "deny"), ("ThenK_A", "conversation route")):
    sys.modules["vocab"].handler(*_key)(untaken)
# ThenDoes answer: context_runs_handlers_then claims it; `then` above is reached through W.local's chain all the same
