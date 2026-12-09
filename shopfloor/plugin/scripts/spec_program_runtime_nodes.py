"""What runs one node of a program `spec compile --target langgraph` writes (graphs r31, r32, r48, r49, r51, r54,
i1286), embedded in the program's source before spec_program_runtime's by spec_program_source, so that it imports no
module of the plugin either and reads the constants the program sets (`CONTEXT`, `PLUGIN`, `PROGRAMS`).

A script command is run as the CLI adapter runs it (`run_script`), a plugin agent headless as `claude -p` (`run_agent`),
each with the arguments of the node run: the read object it takes, when it takes one, as each parameter of the node
that names a thing of the object's kind (its id) or is named after an attribute of the object (that attribute's value)
spells it, positionals in their places, then options (`arguments`), never an argument fixed per operation; an agent
is given its node's agent prompt with the objects its referents are bound to and the earlier nodes' replies
(`prompt`, r55, r56, i1287). An agent run after the node that wrote a review brief keeps its
reply byte for byte at the findings file the brief names (`findings`, `kept`, review-guarantees r15, i1288), so that
`work batch reviewed` reads it there: a headless `claude -p` leaves no dispatch's transcript to read it from."""
import json
import os
import re
import subprocess
import sys

AGENT_TIMEOUT = 3600
PROGRAMS, CONTEXT, PLUGIN = {}, ".", "."     # the program sets them after this source


def reply(outcome, reason=None, content=None, cost=0.0):
    return {"outcome": outcome, "reason": reason, "content": content, "cost": cost}


def run_script(command, arguments=()):
    """A script command run in the context folder: its envelope's outcome, first reason and content."""
    words = command.split()
    found = subprocess.run([sys.executable, PROGRAMS.get(words[0], words[0]), *words[1:], "--json", *arguments],
                           capture_output=True, text=True, cwd=CONTEXT)
    try:
        said = json.loads(found.stdout)
    except ValueError:
        return reply("broken", (found.stderr or found.stdout).strip())
    first = (said.get("errors") or [{}])[0]
    return reply(said.get("outcome"), first.get("reason"), said.get("content"))


def run_agent(agent, prompt, timeout=AGENT_TIMEOUT, grants=None, keep=None):
    """A plugin agent run headless: the outcome and reason of the JSON reply its final result ends with, the run broken
    naming its result when the final result's `is_error` is true, whatever claude's exit (i1319). It runs with
    the permission mode and the allowed tools its node grants (r48, r49), which `--setting-sources ""` leaves it
    without otherwise. With `keep`, a findings file, its reply is kept there (`kept`)."""
    args = ["claude", "-p", prompt, "--output-format", "json", "--setting-sources", "", "--plugin-dir", PLUGIN,
            "--agent", agent]
    grants = grants or {}
    if grants.get("permission mode"):
        args += ["--permission-mode", grants["permission mode"]]
    if grants.get("allowed tools"):
        args += ["--allowedTools", *grants["allowed tools"]]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=CONTEXT)
    try:
        out, err = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        process.terminate()
        process.communicate()
        return reply("broken", "timed out")
    try:
        result = json.loads(out)
    except ValueError:
        return reply("broken", (err or out).strip())
    cost = float(result.get("total_cost_usd") or 0.0)
    if result.get("is_error") is True:
        return reply("broken", str(result.get("result") or result.get("subtype") or "error"), cost=cost)
    if keep:
        return kept(str(result.get("result") or ""), keep, cost)
    found = re.findall(r"\{[^{}]*\"outcome\"[^{}]*\}", str(result.get("result") or ""))
    if not found:
        return reply("broken", "no JSON reply", cost=cost)
    said = json.loads(found[-1])
    return reply(said.get("outcome"), said.get("reason"), said, cost)


def findings(state):
    """The findings file the review brief the last node run returned names (its `Findings file:` line), the brief the
    last line of its reply's content; None when that reply names no such file."""
    content = (state.get("last") or {}).get("content")
    lines = [x.strip() for x in content.splitlines() if x.strip()] if isinstance(content, str) else []
    brief = os.path.join(CONTEXT, lines[-1]) if lines else None
    if not brief or not os.path.isfile(brief):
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
    return reply(said.get("outcome") or "done", said.get("reason"), {"reply": text, "findings file": path}, cost)


def prompt(node, state):
    """An agent node's prompt, of its own operation (r55, r56): the object each referent of its agent prompt is bound
    to, the read object its node run takes when of the referent's kind, else the one the run's request names, and
    what the node of each node reply it holds returned when it ran (`replies`), never the run's inputs as a whole."""
    held, takes = node.get("prompt") or {}, state.get("takes")
    inputs, replied = state.get("inputs") or {}, state.get("replies") or {}
    said = []
    for r in held.get("referents") or []:
        got = takes["object"] if takes and takes["kind"] == r["kind"] else inputs.get(r["name"], inputs.get(r["kind"]))
        if got is not None:
            said.append("the %s %s" % (r["name"], json.dumps(got)))
    on = " on %s" % ", ".join(said) if said else ""
    gave = "".join(" The %s node gave back %s." % (x["node"], json.dumps(replied[x["node"]]))
                   for x in held.get("replies") or [] if x["node"] in replied)
    return ("Carry out the operation %s%s.%s End your reply with one JSON object: "
            '{"outcome": "done" | "refused" | "failed", "reason": "<the reason of a refusal>"}.'
            % (node["operation"], on, gave))


def ident(x):
    return x.get("id", x.get("name", json.dumps(x, sort_keys=True))) if isinstance(x, dict) else x


def arguments(node, kind, taken):
    """The words of a node run that takes the read object `taken` of the kind `kind`: each of the node's parameters
    that names a thing of that kind its id, one named after an attribute of the object that attribute's value."""
    positionals, options = [], []
    for p in node.get("parameters") or []:
        held = ident(taken) if p.get("kind") == kind else taken.get(p["name"]) if isinstance(taken, dict) else None
        if held is None or held is False:
            continue
        if p.get("positional") is not None:
            positionals.append((p["positional"], str(held)))
        elif p.get("flag"):
            options.append(p["option"])
        else:
            options += [p["option"], str(held)]
    return [v for _, v in sorted(positionals)] + options


def asked(node, state, words):
    """The question a node run takes and its words (graph-runner r11, i1335): the reason the node run it is reached
    from replied, its refusal's, spelled as each of the node's parameters of the kind question (`park`'s
    `--question`) after the words it has; none, and the words alone, when that run replied no reason."""
    question = (state.get("last") or {}).get("reason")
    if not question:
        return None, list(words)
    return question, list(words) + arguments({"parameters": [p for p in node.get("parameters") or []
                                                            if p.get("kind") == "question"]}, "question", question)
