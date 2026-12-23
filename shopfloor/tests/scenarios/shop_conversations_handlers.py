"""The handlers of features/shop-conversations.feature (shop-conversations r2, r3, r5-r29, i1711, i1871, i1874): each
When runs `work converse` in the world's repository on a conversation message with its conversation handoff, its shop
agent a stand-in `claude` first on the PATH (`STAND_IN`), which keeps the words of each of its runs and replies by the
operation its prompt asks for: answering and shaping give `ANSWER`, judging the route the Givens name (`JUDGED` where
they name none), picking the items of the build's world (shop_conversations_handlers_build) or its one question
(`QUESTION`), and the operation the When says fails fails. No agent runs. The Givens choose the message: one a route
rule matches by its words (`RULED`), by the question its handoff leaves open where the handoff is given (`ASSENT`, r5),
or none (`UNRULED`) where no rule matches or the shop agent judges. The Thens read the words the stand-in was run with,
the conversation run the shop's store keeps (conversation_runs), as it is after the run and as it was when each agent
was run, and the command's envelope; those of a build are the other module's."""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import conversation_runs
import shop_converse
import shop_run
from plumbing import domain_envelope, plugin_home

W = sys.modules["shop_work_queue_world"]
sys.modules["shop_conversation"] = sys.modules[__name__]
RULED = {"recall": "Is anything running?", "shape": "Shape i1.", "build": "Build i1."}      # {route: its message}
ASSENT, ASSENT_ROUTE = "Yes, go ahead.", "build"        # its route is told by the open question of HANDOFF alone
UNRULED, JUDGED = "The board feels crowded to me.", "discuss"
HANDOFF = "The person asked earlier which items are ready.\n\nThe item i7 is. Shall I start a batch on it?"
ANSWER = "The next batch builds the item i7, the one ready item."
QUESTION = "Which of i7 and i8 shall I build?"
# {operation: (the name in shop_converse of the prompt that asks for it, the agent it runs)}: the prompt is read when a
# scenario runs, as the vocabulary's audit loads this file beside scripts that may not hold it
OPERATIONS = {"answer": ("PROMPT", ("shop-agent", "shop-conversant")), "judge": ("JUDGING", ("message-router",)),
              "pick items": ("PICKING", ("item-picker",))}
SAID = {"answers": "answer", "judges": "judge", "picks": "pick items"}
FAILS = {"answer": "answer", "judge": "judge", "pick": "pick items"}
TOOLS = {"writing": ["Edit", "Write", "Bash"], "read-only": ["Read"]}
UNPERMITTED = ["Edit", "Write", "NotebookEdit"]     # tool calls that edit a file: recall and discuss permit none
STAND_IN = """#!%s
import json, pathlib, sys
prompt = sys.argv[sys.argv.index("-p") + 1]
operation = next(name for name, asks in %r.items() if prompt.startswith(asks))
kept = [json.loads(one.read_text(encoding="utf-8")) for one in sorted(pathlib.Path(%r).glob("*/%s"))]
with open(%r, "a", encoding="utf-8") as f:
    f.write(json.dumps({"operation": operation, "words": sys.argv[1:], "kept": kept}) + "\\n")
reply = %r[operation]
if reply is None:
    print(json.dumps({"type": "result", "is_error": True, "result": "the agent stopped"}))
    sys.exit(1)
print(json.dumps({"type": "result", "is_error": False, "result": reply}))
"""


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "shop-conversations"


def world(step):
    return step.context.setdefault("shop conversation", {"judged": False, "assent": False, "route": None, "tools": {},
                                                         "node": None, "picks": None})


def given(step):
    """The message the scenario is about by its route, and the tool of each tool call whose effect it names; every
    other Given is the When's own run."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    effect = re.search(r"the effect of the tool call (\w+) is `([\w-]+)`", text)
    route = re.search(r"the destination of the conversation route \w+ is `(\w+)`", text)
    unpermitted = re.search(r"the conversation route \w+ does not permit the tool call (\w+)", text)
    if effect:
        taken = [tool for tool in w["tools"].values() if tool in TOOLS[effect.group(2)]]
        w["tools"][effect.group(1)] = TOOLS[effect.group(2)][len(taken)]
    elif unpermitted:
        w["tools"][unpermitted.group(1)] = UNPERMITTED[len(w["tools"])]
    elif route:
        w["route"] = route.group(1)
    elif text.startswith("no route rule matches") or " judges the conversation message " in text:
        w["judged"] = True
    elif re.search(r" picks the items of the conversation message ", text):
        w["route"] = "build"
    elif re.search(r"\ba conversation handoff\b", text):
        w["assent"] = True
    return None


def settle(w):
    """The message the run is on and the route it takes: its route rule's, the judged one, or `answer` where the
    judging failed."""
    if w["judged"]:
        w["message"], w["route"] = UNRULED, "answer" if w["fails"] == "judge" else w["route"] or JUDGED
    elif w["assent"]:
        w["message"], w["route"] = ASSENT, ASSENT_ROUTE
    else:
        w["route"] = w["route"] or "recall"
        w["message"] = RULED[w["route"]]


def when(step):
    """`work converse` run on the message with the handoff, its shop agent the stand-in."""
    if not mine(step):
        return False
    w = world(step)
    fails = re.search(r" fails the request to (\w+) ", step.text)
    w["fails"] = FAILS[fails.group(1)] if fails else None
    settle(w)
    env = sys.modules["shop_conversation_build"].prepared(step, w)
    folder = Path(tempfile.mkdtemp(prefix="shop-agent-"))
    said = folder / "said.jsonl"
    replies = {"answer": ANSWER, "judge": "It says how a page is.\n\nroute: %s" % w["route"],
               "pick items": "They are.\n\nitems: %s" % ", ".join(w["picks"]) if w["picks"] else
               "Two are ready.\n\nquestion: %s" % QUESTION}
    if w["fails"]:
        replies[w["fails"]] = None
    asks = {name: getattr(shop_converse, prompt).split("\n")[0].replace("%%", "%")
            for name, (prompt, _agent) in OPERATIONS.items()}
    claude = folder / "claude"
    claude.write_text(STAND_IN % (sys.executable, asks, str(conversation_runs.folder(step.repo)), conversation_runs.FILE,
                                  str(said), replies), encoding="utf-8")
    claude.chmod(0o755)
    done = shop_run.run("work", "converse", "--message", w["message"], "--handoff", HANDOFF, "--json", cwd=step.repo,
                        env=dict(env, PATH=os.pathsep.join([str(folder), os.environ["PATH"]])))
    w["done"], w["envelope"] = done, domain_envelope.read(done.stdout)
    step.context["result"] = done
    ran = [json.loads(line) for line in said.read_text(encoding="utf-8").splitlines()] if said.is_file() else []
    w["runs"] = {one["operation"]: one["words"] for one in ran}
    w["order"] = [one["operation"] for one in ran]
    w["kept then"] = {one["operation"]: one["kept"] for one in ran}
    w["kept"] = conversation_runs.kept(step.repo)
    return None


def asked(w, operation, route=False):
    """The words the operation's agent was run with, its prompt holding the message and its handoff, and the route
    where `route` is true."""
    words = w["runs"].get(operation)
    assert words is not None, (operation, w["order"], w["done"].stdout, w["done"].stderr)
    prompt = words[words.index("-p") + 1]
    assert w["message"] in prompt and HANDOFF in prompt, prompt
    assert not route or "## The route\n\n`%s`:" % w["route"] in prompt, prompt
    assert words[words.index("--agent") + 1] in OPERATIONS[operation][1], words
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


def node(w):
    """The operation of the node that takes the message by its route."""
    return "pick items" if w["route"] == "build" else "answer"


def ordered(w):
    """The shop agent run for the node of the route alone, after the judging where no rule matches."""
    assert w["order"] == (["judge"] if w["judged"] else []) + [node(w)], w["order"]


def then_route(w, text):
    """The conversation route kept in the shop's store with its message (r5, r6, r10, r15-r17), before the route's node
    runs, the judging agent run, first, only where no rule matches."""
    named = re.search(r" is `(\w+)`", text)
    route = named.group(1) if named else w["route"]
    for kept in (w["kept"], w["kept then"][node(w)]):
        assert [(run["conversation message"], run["conversation route"]) for run in kept] == [(w["message"], route)], kept
    assert w["envelope"].content["conversation route"] == route, w["envelope"]
    ordered(w)


def then(step):
    """The message routed, judged and taken by its route's node, each with its handoff and in a node run with its
    grants, and the run's answer returned (r2, r18) or its failure the run's, naming the message (r3, r19, r22)."""
    if not mine(step) or "done" not in world(step):
        return False
    w, text = world(step), step.text
    done, envelope = w["done"], w["envelope"]
    denied = re.search(r" (denies|does not deny) the tool call (\w+)", text)
    does = re.search(r" (answers|judges|picks the items of) the conversation message ", text)
    if does:        # an answer with the conversation route is told the route (r30, r31)
        w["operation"] = SAID[does.group(1).split()[0]]
        w["node"] = asked(w, w["operation"], " with the conversation route " in text)
    elif " routes the conversation message " in text or "conversation route" in text:
        then_route(w, text)
    elif " has the conversation handoff " in text:      # every agent run of the message is given its handoff
        assert w["order"], (done.stdout, done.stderr)
        for operation in w["order"]:
            asked(w, operation)
    elif "completes the request to take forward" in text or "exits successfully to take forward" in text:
        assert done.returncode == 0 and envelope.outcome == "done", (done.stdout, done.stderr)
        ordered(w)
    elif "returns the conversation answer" in text:
        answer = envelope.content["conversation answer"]
        assert answer if node(w) == "pick items" else answer == ANSWER, envelope    # what a build's holds, its own Thens
    elif "fails the request to take forward" in text:
        assert envelope.outcome == "failed", (done.stdout, done.stderr)     # its exit 0, as decision 0156 says
        ordered(w)
    elif "names the conversation message" in text:
        assert "conversation message:%s" % w["message"] in [n for e in envelope.errors for n in e["names"]], envelope
    elif "denies no tool call" in text:     # bypassing permissions, and no allow-list narrowing them
        assert granted(w["node"]) == ("bypassPermissions", None), w["node"]
    elif denied:
        assert denies(w["node"], w["tools"][denied.group(2)]) == (denied.group(1) == "denies"), (text, w["node"])
    elif " keeps the node run " in text:    # of the operation the Then before named, in the store's conversation run
        ran = [(one["operation"], one["outcome"]) for run in w["kept"] for one in run["node runs"]]
        ended = "refused" if w["operation"] == "pick items" and not w["picks"] else "done"      # it asked its question
        assert ran.count(("shop agent.%s" % w["operation"], ended)) == 1, ran
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenRuns", "GivenRequests"):
    W.local(_template)(given)
for _template in ("WhenRuns", "WhenRequests", "WhenHappens", "WhenDoes"):
    W.local(_template)(when)
for _template in ("ThenDoes", "ThenExitsOk", "ThenExitsErr", "ThenPrints", "ThenK_A", "ThenCompletes",
                  "ThenDoesNot"):
    W.local(_template)(then)
for _operation in ("shop.converse", "shop agent.answer", "shop.route", "shop agent.judge", "shop agent.pick items",
                   "shop.start run"):
    sys.modules["vocab"].handler("WhenRequests", _operation)(when)     # claims `features vocab --check` sees


def untaken(step):
    """The registry's own handler of the keys below, reached only by a step `then` did not take."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


for _key in (("ThenDoes", "judge"), ("ThenDoesNot", "deny"), ("ThenK_A", "conversation route"), ("ThenDoes", "start"),
             ("ThenDoesNot", "start")):
    sys.modules["vocab"].handler(*_key)(untaken)
# ThenDoes answer: context_runs_handlers_then claims it; `then` above is reached through W.local's chain all the same
