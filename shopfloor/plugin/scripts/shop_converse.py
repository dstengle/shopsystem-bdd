"""`work converse --message <text> --handoff <text>` (shop-conversations r1-r3, i1711): a message of a conversation
with the shop taken forward by the shop's conversation graph, shop.converse, run in the shop's own process as
context.run's and product.run's are: its one node, the shop agent's answer, answers the message with the
conversation's handoff, and the run returns its conversation answer, which messaging's shop agent port posts in the
conversation. Later nodes grow from it.

The shop agent's default adapter (`answer`) is the plugin agent the graph adapter contract binds to `shop agent.answer`
(graph.toml, langgraph_target's `contract`), else the plugin's own binding of it (`PLUGINS`, the plugin's
shop-agent), run headless as `claude -p` in the context folder with the grants of its
binding, its prompt the handoff and the message; its reply is the answer. A run that ends in an error, or gives no
reply, fails the request, and so the run, naming the conversation message (`failed`)."""
import json
import subprocess

from plumbing import plugin_home
from plumbing.domain_envelope import Response, error
from plumbing.shop_refused import Refused

ANSWER = "shop agent.answer"
PLUGINS = {"agent": "shop-agent", "permission_mode": "dontAsk",               # the plugin's own binding of it,
           "allowed_tools": ["Read", "Glob", "Grep", "Bash(python3:*)", "Bash(git:*)", "Bash(grep:*)",
                             "Bash(sed -n:*)", "Bash(head:*)"]}                # its grants decision 0201's
FAILED = "conversation message not answered"
AGENT_TIMEOUT = 3600
PROMPT = ("Answer a message of a conversation with the shop, as the shop's agent in this repository: act on the shop "
          "as the message asks, then write your answer to the person as your reply, nothing after it.\n\n"
          "## The conversation's handoff\n\n%s\n\n## The message\n\n%s\n")


def failed(message, why):
    return Refused("{names}: %s: %s" % (FAILED, why), reason=FAILED, names=["conversation message:%s" % message])


def answer(root, message, handoff, run=None):
    """The conversation answer of the plugin agent bound to the shop agent's answer, run headless for the message
    with the handoff (by `run`, else subprocess.run); refused as failed (see the module)."""
    import langgraph_target
    run = run or subprocess.run
    binding = langgraph_target.contract(root)["nodes"].get(ANSWER) or PLUGINS
    args = ["claude", "-p", PROMPT % (handoff or "(none)", message), "--output-format", "json", "--plugin-dir",
            str(plugin_home.HOME), "--agent", binding["agent"]]
    if binding.get("permission_mode"):
        args += ["--permission-mode", binding["permission_mode"]]
    if binding.get("allowed_tools"):
        args += ["--allowedTools", *binding["allowed_tools"]]
    try:
        done = run(args, capture_output=True, text=True, cwd=str(root), timeout=AGENT_TIMEOUT)
        result = json.loads(done.stdout or "{}")
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        raise failed(message, e) from e
    said = str(result.get("result") or "").strip()
    if done.returncode != 0 or result.get("is_error") or not said:
        raise failed(message, said.splitlines()[-1] if said else (done.stderr or "").strip() or "no reply")
    return said


def converse(root, message, handoff, agent=answer):
    """The conversation answer of shop.converse's graph run on the message with its handoff: the shop agent asked to
    answer it (r1), its answer returned (r2), its failure the run's, naming the message (r3)."""
    return agent(root, message, handoff)


def add_parser(sub):
    p = sub.add_parser("converse", help="take forward a message of a conversation with the shop: the shop's "
                                        "conversation graph run on it, its answer printed")
    p.add_argument("--message", required=True, help="the conversation message, as the person wrote it")
    p.add_argument("--handoff", default="", help="the conversation's handoff, what the run reads first of it")


def cmd_converse(args):
    try:
        said = converse(args.root, args.message, args.handoff)
    except Refused as why:
        return Response("failed", {"conversation message": args.message},
                        [error(why.reason or str(why), getattr(why, "names", []))])
    if not args.json:
        print(said)
    return Response("done", {"conversation message": args.message, "conversation answer": said})


COMMANDS = {"converse": cmd_converse}
