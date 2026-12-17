"""What runs one node of a graph `spec compile --target langgraph` writes (decision 0193, i1383), embedded in the
graph's source before langgraph_runtime's by langgraph_source, so that it imports no module of the plugin either
and reads the constants the graph sets (`CONTEXT`, `PLUGIN`, `PROGRAMS`).

A script command is run as the CLI adapter runs it (`run_script`), its reply the envelope as printed, its outcome, its
errors and its content kept, and a plugin agent headless as `claude -p` (`run_agent`), its reply held to the reply
schema of its operation and its prose kept beside it (langgraph_reply, i1495), with the plugin agent, agent model and
agent effort its graph node holds (`chosen`, i1724).
A node run takes the next request it was sent: its arguments are the things the request holds, each spelled as its
node's parameter of that name spells it, positionals in their places, then options (`arguments`), and an agent is
prompted with them and with the reply, errors included, of the node run whose routing returned the request (`prompt`,
graph-runner r18), from its operation's template copied from the batch workflow's where langgraph_prompts holds one
(i1388), with the live directives. An agent run after the node that wrote a review brief keeps its reply byte for
byte at the findings file the brief names (`findings`, `kept`, review-guarantees r15, i1288), so that `work batch
reviewed` reads it there: a headless `claude -p` leaves no dispatch's transcript to read it from; a reviewer asked
again after a refused conclude keeps its at the one of the brief its next request names, and one whose reply is mended
does in the session that gave the reply (`mended`, r22, i1494)."""
import json
import os
import re
import subprocess
import sys

from langgraph_log import figures, last_session
from langgraph_lookups import defined, guarded
from langgraph_prompts import prompt_lookups, prompt_of, prompt_slices
from langgraph_reply import EVENTS, STRUCTURED, held_to, printed, structured

AGENT_TIMEOUT = 3600
VENVS = (".venv", "venv")     # batch_command's: the context's virtual environment, the first of them it holds
PROGRAMS, CONTEXT, PLUGIN = {}, ".", "."     # the graph sets them after this source


def reply(outcome, reason=None, content=None, cost=0.0, errors=None, text=None):
    """A node run's reply: its outcome, first reason, content and cost, every error it names, its text as given, and
    an agent's figures, None until its final result gives them (`figures`), its session as `run_agent` says."""
    return {"outcome": outcome, "reason": reason, "content": content, "cost": cost, "errors": errors or [],
            "text": text, "tokens": None, "denials": None, "session": None}


def run_script(command, arguments=()):
    """A script command run in the context folder: its envelope's outcome, errors and content, its text as printed."""
    words = command.split()
    found = subprocess.run([sys.executable, PROGRAMS.get(words[0], words[0]), *words[1:], "--json", *arguments],
                           capture_output=True, text=True, cwd=CONTEXT)
    try:
        said = json.loads(found.stdout)
    except ValueError:
        return reply("broken", (found.stderr or found.stdout).strip(), text=found.stdout)
    if not isinstance(said, dict):
        return reply("broken", found.stdout.strip(), text=found.stdout)
    errors = [e for e in said.get("errors") or [] if isinstance(e, dict)]
    return reply(said.get("outcome"), (errors or [{}])[0].get("reason"), said.get("content"), errors=errors,
                 text=found.stdout)


def agent_env(grants=None):
    """The environment a plugin agent runs in: this one, the `bin` of the context's virtual environment (`.venv`, else
    `venv`) first on its PATH where the context holds one, so that its `python3` is the venv's and no venv path needs
    a grant (i1419), the sed guard before it where its node's `grants` allow sed -n, so that a call of that read-only
    lookup that writes a file is denied (`guarded`, graph-runner r28, i1461), and its prompt cache written at the
    5-minute rate, not the 1-hour one, unless the environment says otherwise: a node run's turns are seconds apart
    (`FORCE_PROMPT_CACHING_5M`, i1444)."""
    env = dict(os.environ)
    env.setdefault("FORCE_PROMPT_CACHING_5M", "1")
    for venv in VENVS:
        bin_ = os.path.join(os.path.abspath(CONTEXT), venv, "bin")
        if os.path.isdir(bin_):
            env["PATH"] = os.pathsep.join(x for x in (bin_, env.get("PATH")) if x)
            break
    env["PATH"] = guarded(grants, env.get("PATH", ""))
    return env


INSTRUCTIONS = "CLAUDE.md"     # the project instructions' file name, as Claude Code reads it
# every hook of the plugin disabled, its agents still loaded: no session-start text in a node's first prompt (r25)
NO_HOOKS = "--settings=" + json.dumps({"disableAllHooks": True})


def instructions():
    """The context's project instructions (the adapter's r24, adapter decision 0012): the text of each CLAUDE.md from
    the context folder up to its repository's root, the first folder up holding a `.git`, outermost first, so an agent
    run with `--setting-sources ""` still has them; the context folder's own alone outside a repository."""
    found, folder = [], os.path.abspath(CONTEXT)
    while True:
        path = os.path.join(folder, INSTRUCTIONS)
        if os.path.isfile(path):
            with open(path, encoding="utf-8", errors="replace") as f:
                found.append(f.read().strip())
        parent = os.path.dirname(folder)
        if os.path.exists(os.path.join(folder, ".git")) or parent == folder:
            break
        folder = parent
    if not os.path.exists(os.path.join(folder, ".git")):
        found = found[:1] if os.path.isfile(os.path.join(os.path.abspath(CONTEXT), INSTRUCTIONS)) else []
    return "\n\n".join(x for x in reversed(found) if x)


def chosen(node):
    """{agent, model, effort} the agent node `node` runs with: what the graph node holds, as its compile settled them
    (graph-runner r44-r46, i1724), its binding's plugin agent where it holds none; no settings read."""
    return {"agent": node.get("agent") or node["invokes"]["plugin agent"], "model": node.get("model"),
            "effort": node.get("effort")}


def run_agent(agent, prompt, timeout=AGENT_TIMEOUT, grants=None, keep=None, model=None, effort=None,
              session=None, operation=None, resume=None):
    """A plugin agent run headless: the outcome, reason and question of its final result's `structured_output`, to
    which the reply schema of `operation` holds it (`held_to`, the adapter's r33, i1495), kept with its prose as their
    `report` (r34), all as JSON its text, which the route reads (i1391); the run broken naming its result
    when the final result's `is_error` is true, whatever claude's exit (i1319). It runs with
    the permission mode and the allowed tools its node grants (r48, r49), which `--setting-sources ""` leaves it
    without otherwise, a call of its read-only sed -n that writes a file denied (r28, i1461), its definition
    given the Bash its read-only lookups need where it declares none (`defined`, i1469) and the tool its reply is
    held by, and with the
    context's virtual environment first on its PATH (`agent_env`, i1419), its
    project instructions appended to its system prompt (`instructions`, r24, i1452), no settings read for them, and
    every hook of the plugin disabled, so no session-start text comes before its prompt, which gives the live
    directives once (`NO_HOOKS`, r25, i1457, adapter decision 0013): one word, as it grants nothing. With
    `keep`, a findings file, its reply is the findings form, held to no schema, and is kept there (`kept`); with `model`, it runs on that agent model (`--model`,
    graph-runner r44), else on its agent definition's, and with `effort` at that agent effort (`--effort`, r45). The
    figures of its final result, an error's too, are the
    reply's (`figures`, the adapter's r31, r32, i1471); with `session`, a UUID, it runs in the session of that id, the
    reply's when no final result names one, as of an agent timed out (adapter decision 0015), and with `resume` it goes on
    in the session of that id, every turn before it read (`--resume`, i1494)."""
    args = ["claude", "-p", prompt, *EVENTS, "--setting-sources", "", "--plugin-dir", PLUGIN, NO_HOOKS,
            "--agent", agent, *([] if keep else held_to(operation))]
    if model:
        args += ["--model", model]
    if effort:
        args += ["--effort", effort]
    if resume:
        args += ["--resume", resume]
    elif session:
        args += ["--session-id", session]
    session = resume or session
    told = instructions()
    if told:
        args += ["--append-system-prompt", told]
    grants = grants or {}
    args += defined(agent, grants, PLUGIN, [] if keep else [STRUCTURED])
    if grants.get("permission mode"):
        args += ["--permission-mode", grants["permission mode"]]
    if grants.get("allowed tools"):
        args += ["--allowedTools", *grants["allowed tools"]]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=CONTEXT,
                               env=agent_env(grants))
    try:
        out, err = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        process.terminate()
        process.communicate()
        return {**reply("broken", "timed out"), "session": session}
    result, report, rest = printed(out)
    if result is None:
        return {**reply("broken", err.strip() or rest or "no final result"), "session": session}
    said = figures(result)
    return {**answered(result, keep, report), **said, "session": said["session"] or session}


def answered(result, keep=None, report=None):
    """The reply an agent's final result `result` gives, as `run_agent` says, with its `report`, the prose it wrote
    before it, or kept at the findings file `keep`."""
    cost = float(result.get("total_cost_usd") or 0.0)
    if result.get("is_error") is True:
        return reply("broken", str(result.get("result") or result.get("subtype") or "error"), cost=cost)
    if keep:
        return kept(str(result.get("result") or ""), keep, cost)
    said = structured(result, report)
    return reply(said["outcome"], said.get("reason"), said, cost, text=json.dumps(said))


REVIEWS = ("reviews.review", "reviews.mend")     # the node runs whose reply is a findings file
UNSESSIONED = "no session to resume"


def mended(node, request, ran):
    """The reviewer's reply mended (review-guarantees r22): one more turn of the session that gave it, the last node
    run of a review in the run's log, prompted with the slips alone, its reply kept at the findings file of the brief.
    Failed, so that the change is reviewed afresh (batches r454), with no session to resume or any end but done."""
    session, keep = last_session(REVIEWS), findings(None, request)
    if not session or not keep:
        return reply("failed", UNSESSIONED)
    said = run_agent(ran["agent"], prompt(node, request, None), grants=node.get("grants"), keep=keep,
                     model=ran["model"], effort=ran["effort"], resume=session)
    return said if said["outcome"] == "done" else {**said, "outcome": "failed"}


def briefed(because, request=None):
    """The review brief the next request names (`review brief`, a reviewer asked again), else the one the node run
    before returned, the last line of its reply's content (`because`, the reply the node run follows), as a path; None
    when neither names such a file."""
    content = (request or {}).get("review brief") or (because or {}).get("content")
    lines = [x.strip() for x in content.splitlines() if x.strip()] if isinstance(content, str) else []
    brief = os.path.join(CONTEXT, lines[-1]) if lines else None
    return brief if brief and os.path.isfile(brief) else None


def findings(because, request=None):
    """The findings file the review brief `briefed` reads names (its `Findings file:` line); None when it names no such
    file."""
    brief = briefed(because, request)
    if not brief:
        return None
    with open(brief, encoding="utf-8", errors="replace") as f:
        named = [x[len("Findings file: "):].strip() for x in f.read().splitlines() if x.startswith("Findings file: ")]
    return named[-1] if named else None


def kept(text, path, cost):
    """An agent's reply kept at the findings file `path` (review-guarantees r15): its text, a JSON outcome it ends
    with left out, and returned with the file; done, or the JSON's outcome, and broken when it replied nothing."""
    found = re.search(r"\n?\s*(\{[^{}]*\"outcome\"[^{}]*\})\s*$", text)
    said = json.loads(found.group(1)) if found else {}
    text = text[:found.start()].rstrip("\n") + "\n" if found else text
    if not text.strip():
        return reply("broken", "no reply", cost=cost)
    where = os.path.join(CONTEXT, path)
    os.makedirs(os.path.dirname(where), exist_ok=True)
    with open(where, "w", encoding="utf-8") as f:
        f.write(text)
    return reply(said.get("outcome") or "done", said.get("reason"), {"reply": text, "findings file": path}, cost,
                 text=text)


DIRECTIVES = {}     # the person's live directives, read once a run


def directives():
    """The person's live directives, a line each, as `work directives --hook` prints them; empty when it fails or the
    graph names no work script to ask (a runtime run outside a compiled graph)."""
    if "work" not in PROGRAMS:
        return ""
    if "text" not in DIRECTIVES:
        said = run_script("work directives", ["--hook"])
        content = said.get("content") if isinstance(said.get("content"), str) else ""
        DIRECTIVES["text"] = "\n".join(x for x in content.splitlines() if x.startswith("- directive-"))
    return DIRECTIVES["text"]


def prompt(node, request, because):
    """An agent node's prompt, of its own operation (graph-runner r18): its operation's template copied from the batch
    workflow's (`prompt_of`, i1388), filled with the things the next request it takes holds, the reply, errors
    included, of the node run whose routing returned it (`because`), the context folder, the shop command and the
    live directives; else each thing of the request and that reply, never the run's inputs as a whole; either naming
    the read-only lookups its node grants, to combine in one call (`prompt_lookups`, graph-runner r27), a reviewer's
    the slice rule (`prompt_slices`, r29)."""
    work = PROGRAMS.get("work")
    shop = "python3 %s" % os.path.join(os.path.dirname(work), "shop") if work else "shop"
    if node["operation"] in ("implementers.build", "implementers.repair", "implementers.correct", *REVIEWS):
        said = prompt_of(node["operation"], request, because, os.path.abspath(CONTEXT), shop,
                         "" if node["operation"] in REVIEWS else directives(), briefed(because, request),
                         node.get("grants"), node.get("role"))
        if said:
            return said
    said = ["the %s %s" % (k, json.dumps(v)) for k, v in (request or {}).items() if k not in UNSPELLED]
    on = " with %s" % ", ".join(said) if said else ""
    gave = ""
    if because:
        follows = {k: because.get(k) for k in ("outcome", "reason", "errors", "content")}
        gave = " It follows the %s node run, which gave back %s." % (because.get("node"), json.dumps(follows))
    tools = (prompt_lookups(node.get("grants")) + prompt_slices(node.get("role"))).replace("\n\n", " ")
    return ("Carry out the operation %s%s.%s%s Write what you did as text, for the person to read, then give your "
            "outcome, `done`, `refused` or `failed`, with the reason of one that is not `done` and your question where "
            "you have one." % (node["operation"], on, gave, tools))


def ident(x):
    return x.get("id", x.get("name", json.dumps(x, sort_keys=True))) if isinstance(x, dict) else x


UNSPELLED = ("operation", "lines")     # what a next request holds that is no thing of its operation


def arguments(node, request):
    """The words of a node run that takes the next request `request`: each of the node's parameters the request holds
    a thing of, as the parameter spells it, a list once for each of its values; positionals first, in their places."""
    positionals, options = [], []
    for p in node.get("parameters") or []:
        held = (request or {}).get(p["name"])
        if held is None or held is False or held == []:
            continue
        values = held if isinstance(held, list) else [held]
        if p.get("positional") is not None:
            positionals += [(p["positional"], str(ident(v))) for v in values]
        elif p.get("flag"):
            options.append(p["option"])
        else:
            for v in values:
                options += [p["option"], str(ident(v))]
    return [v for _, v in sorted(positionals, key=lambda x: x[0])] + options
