"""`work converse --message <text> --handoff <text>` (shop-conversations r2, r3, r5-r10, i1711, i1871): a message of a
conversation with the shop taken forward by the shop's conversation graph, shop.converse, run in the shop's own
process as context.run's and product.run's are. The message is routed first with the conversation's handoff
(`routed`): the route rule that matches it gives its conversation route (conversation_routes), else the shop agent
judges it (`judge`), and one it cannot tell takes the route `answer`. Whatever the route, the shop agent then answers
the message, until the route's own node is built, and the run returns its conversation answer, which messaging's shop
agent port posts in the conversation. The run is kept in the shop's store (conversation_runs): its route once settled,
before the answer is asked for, and each node run of the shop agent as it ends; the response gives the route too.

The shop agent's default adapter (`answer`, `judge`) is the plugin agent the graph adapter contract binds to the
operation (graph.toml, langgraph_target's `contract`), else the plugin's own binding of it (`PLUGINS`), run headless
as `claude -p` in the context folder with the grants of its binding, its prompt the handoff and the message
(`dispatched`). The answering agent's reply is the answer; the judging one's ends with the line `route: <destination>`.
A run that ends in an error, or gives no reply, or a judging one naming no route, fails the request; a failed answer
fails the run, naming the conversation message (`failed`)."""
import json
import re
import subprocess

import conversation_routes
import conversation_runs
import langgraph_log
from plumbing import plugin_home
from plumbing.domain_envelope import Response, error
from plumbing.shop_refused import Refused

ANSWER, JUDGE = "shop agent.answer", "shop agent.judge"
PLUGINS = {                                             # the plugin's own binding of each
    ANSWER: {"agent": "shop-agent",                     # bypassing permissions with no allow-list, so its node run
             "permission_mode": "bypassPermissions"},   # denies no tool call (r7, r9, r10, i1714)
    JUDGE: {"agent": "message-router", "permission_mode": "dontAsk",    # denies every writing tool call (r8)
            "allowed_tools": ["Read", "Glob", "Grep"]}}
FAILED = "conversation message not answered"
UNTOLD = "conversation route not told"
AGENT_TIMEOUT, JUDGE_TIMEOUT = 3600, 600
READ = "## The conversation's handoff\n\n%s\n\n## The message\n\n%s\n"
PROMPT = ("Answer a message of a conversation with the shop, as the shop's agent in this repository: act on the shop "
          "as the message asks, then write your answer to the person as your reply, nothing after it.\n\n" + READ)
JUDGING = ("Judge which one route a message of a conversation with the shop takes, read with the conversation's "
           "handoff. Don't answer it, don't act on it and change nothing.\n\n## The routes\n\n"
           + "\n".join("- `%s`: %s" % one for one in conversation_routes.DESTINATIONS.items())
           + "\n\n" + READ + "\nEnd your reply with the line `route: <the route's name>`.\n")


def failed(message, why, reason=FAILED):
    return Refused("{names}: %s: %s" % (reason, why), reason=reason, names=["conversation message:%s" % message])


def dispatched(root, operation, prompt, message, handoff, run=None, timeout=AGENT_TIMEOUT, reason=FAILED,
               reads=str):
    """What `reads` takes from the reply of the plugin agent bound to the operation, run headless on the prompt with the
    handoff and the message (by `run`, else subprocess.run), its node run kept; refused with the reason (see the
    module), a ValueError of `reads` too."""
    import langgraph_target
    run = run or subprocess.run
    binding = langgraph_target.contract(root)["nodes"].get(operation) or PLUGINS[operation]
    args = ["claude", "-p", prompt % (handoff or "(none)", message), "--output-format", "json", "--plugin-dir",
            str(plugin_home.HOME), "--agent", binding["agent"]]
    if binding.get("permission_mode"):
        args += ["--permission-mode", binding["permission_mode"]]
    if binding.get("allowed_tools"):
        args += ["--allowedTools", *binding["allowed_tools"]]
    start, result = langgraph_log.begun(), {}
    try:
        done = run(args, capture_output=True, text=True, cwd=str(root), timeout=timeout)
        result = json.loads(done.stdout or "{}")
        said = reads(replied(done, result))
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        conversation_runs.log(operation, start, result, str(e))
        raise failed(message, e, reason) from e
    conversation_runs.log(operation, start, result)
    return said


def replied(done, result):
    """The reply of an agent's run, its final result `result`; a ValueError saying why where it has none."""
    said = str(result.get("result") or "").strip()
    if done.returncode != 0 or result.get("is_error") or not said:
        raise ValueError(said.splitlines()[-1] if said else (done.stderr or "").strip() or "no reply")
    return said


def answer(root, message, handoff, run=None):
    """The conversation answer of the shop agent's answer, the reply of its agent."""
    return dispatched(root, ANSWER, PROMPT, message, handoff, run)


def judge(root, message, handoff, run=None):
    """The destination the shop agent's judge names in the last line of its reply; refused when it names none."""
    return dispatched(root, JUDGE, JUDGING, message, handoff, run, JUDGE_TIMEOUT, UNTOLD, destination)


def destination(said):
    """The destination the last line of the judge's reply names; a ValueError when it names none."""
    named = re.fullmatch(r"[*`]*route:[*` ]*(\w+)[*`.]*", said.splitlines()[-1].strip(), re.IGNORECASE)
    if named is None or named.group(1).lower() not in conversation_routes.DESTINATIONS:
        raise ValueError("no route named")
    return named.group(1).lower()


def routed(root, message, handoff, judging=judge):
    """The destination of the message's conversation route: its route rule's (r6), else the one the shop agent judges
    (r8, r9), `answer` where it cannot tell (r10)."""
    rule = conversation_routes.matching(message, handoff)
    if rule is not None:
        return rule.destination
    try:
        return judging(root, message, handoff)
    except Refused:
        return conversation_routes.ANSWER


def add_parser(sub):
    p = sub.add_parser("converse", help="take forward a message of a conversation with the shop: the shop's "
                                        "conversation graph run on it, its answer printed")
    p.add_argument("--message", required=True, help="the conversation message, as the person wrote it")
    p.add_argument("--handoff", default="", help="the conversation's handoff, what the run reads first of it")


def cmd_converse(args):
    """shop.converse's graph run: the message routed (r5), then answered by the shop agent whatever its route (r7, r9,
    r10), its answer returned (r2) or its failure the run's (r3), the route kept before it is answered."""
    kept = conversation_runs.opened(args.root, args.message, args.handoff)
    route = routed(args.root, args.message, args.handoff)
    conversation_runs.keep_route(kept, route)
    content = {"conversation message": args.message, "conversation route": route}
    try:
        said = answer(args.root, args.message, args.handoff)
    except Refused as why:
        return Response("failed", content, [error(why.reason or str(why), getattr(why, "names", []))])
    if not args.json:
        print(said)
    return Response("done", dict(content, **{"conversation answer": said}))


COMMANDS = {"converse": cmd_converse}
