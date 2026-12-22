"""A request's step taken to the CLI adapter (the domain contract design, §6.2, §9.4): the generated scenarios say a
request of an operation and the request pack's acts (`WhenRequests decisions.enter`, `ThenRefuses`, `ThenReturns`,
`ThenKeeps`, ...); the handlers act through the CLI. `legacy` re-keys a step's Call through `spec/adapters/cli.toml`
in one place: a request becomes the command the contract names with each parameter as its option (`WhenRuns`
`work decision`, `without` the `--tier` option), a session that starts the hook its capability answers with, and
each act of the request pack the CLI's spelling of it (refuse, print, exit, commit), its subject the program the
scenario requested last, a parameter it names as its option (the tier as the `--tier` option). `origin` gives the
capability a scenario's requirement moved from (spec/moves.json), or the one `ADDED` names for a requirement added since (b309),
which the handlers of that capability's world know it by. Not a handler module: vocab4 and vocab import it."""
import json
import re
from functools import cache
from pathlib import Path

import adapter_cli
import spec_unbuilt

if __package__:
    from . import requested_words as W
else:   # loaded by path, as vocab4 is
    import requested_words as W

ROOT = Path(__file__).resolve().parents[2]
REQUEST = ("WhenRequests", "ThenRefuses", "ThenReturns", "ThenReturnsNot", "ThenCompletes", "ThenFails",
           "ThenNotifies", "ThenKeeps")
# a session that starts: the SessionStart hook's command each capability's scenarios are told by (hooks/hooks.json)
STARTS = {"directives": ("`work directives`", "`--hook`"), "request-watch": ("`work watch --hook`", None), "items":
          ("`work names`", "`--hook`"), "upgrades": ("`migrate status --hook`", None), "toolchain": ("`tools probe`", "`--hook`"), "handoffs": ("`work handoff`", "`--hook`")}
# what the CLI's handlers call an act of the request pack, or a verb the reworded lines say for theirs: each tried in
# turn (`trying`) until one handler takes the step
KEEPS = ("write", "commit", "post", "keep", "make", "rewrite", "publish")
THENS = {"ThenRefuses": [("ThenDoes", "refuse")], "ThenReturns": [("ThenPrints", None), ("ThenDoes", "write")],
         "ThenReturnsNot": [("ThenPrintsNot", None)], "ThenCompletes": [("ThenExitsOk", None)],
         "ThenFails": [("ThenExitsErr", None)], "ThenNotifies": [("ThenPrints", None)],
         "ThenKeeps": [("ThenDoes", v) for v in KEEPS]}
NEGATED = {"keep": [("ThenDoesNot", v) for v in KEEPS], "notify": [("ThenPrintsNot", None)],
           "change": [("ThenDoesNot", v) for v in ("change", "rewrite", "relocate", "rename")]}
VERBS = {"change": ("rewrite", "relocate", "rename", "commit", "change")}
# a command whose flagged key is another capability's handler: this capability's runs it plain with the flag
PLAIN = {("design-model-check", "`spec decisions --check`"): "`spec decisions`"}
ALWAYS = ("--by-tag",)
# a cli-only option argparse requires of its command (`features count --by-tag`); the option the command takes for the
# operation's plain request
DEFAULT = {"specification.renew": "--write", "specification.renew graph": "--write", "scenarios.audit": "--check",
           "specification.renew work structure page": "--write"}
MOST = max(len(c) for c in [*THENS.values(), *NEGATED.values(), *VERBS.values()])


@cache
def contract():
    return adapter_cli.read(ROOT)


@cache
def _moved():
    return {new: old for old, new in json.loads((ROOT / "spec" / "moves.json").read_text()).items() if new}


def scenario(node):
    return spec_unbuilt.scenario_of(getattr(node, "obj", None) or getattr(node, "function", None))


def capability(node):
    """The capability of a scenario's feature (`decisions`), or None."""
    found = scenario(node)
    return Path(found.feature.filename).stem if found is not None else None


# requirements added since the move whose scenarios an old capability's handlers take, as its moved ones' (b309);
# one whose own capability has handlers of its own is not listed
ADDED = {"consistency#r33": "design-model-check", "consistency#r34": "design-model-check",     # b418
         **{"consistency#r%d" % n: "design-model-check" for n in (36, 50, *range(53, 72))},  # b543 b233 b192 i1229 i1298 i1344 b542 i1635 i1636 i1810
         **{"consistency#r%d" % n: "design-model-check" for n in (37, 38, 39)},  # b545: a request followed
         "consistency#r40": "design-model-check",                                # b571: a request with none
         **{"consistency#r%d" % n: "design-model-check" for n in range(41, 50)},  # b579 b569 b724 b742 b751 b756 b187
         "drafting#r25": "readiness", "reviews#r6": "batches",   # b354: a term of a new capability; b449
         "reviews#r7": "batches", "reviews#r26": "batches",     # b491: task branches merged in task order; i1270
         **{"drafting#r%d" % n: "readiness" for n in (28, 130, 139, 147, 148)},  # b458: a retired one's decisions; b1165; i1328; i1665
         "measurement#r10": "telemetry", "measurement#r11": "batch-measurement",    # b420: compare's frames of two
         **{"measurement#r%d" % n: "telemetry" for n in (13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 26)},    # b73, b876, b1003, b1156: timings, sessions; b1157: a review; i1224: agent models; i1474: a run log
         "items#r31": "backlog", "items#r32": "backlog",                         # b431: work reopen
         **{"parsing#r%d" % n: "design-model-check" for n in (19, 20, 22)},     # b452: spec parse --item
         **{"items#r%d" % n: "backlog" for n in (33, 34, 38, 39, 42, 43, 44, 45, 46, 47)},   # b281: work merge, work annotate; b465, b484; b480
         "items#r35": "readiness", "items#r36": "readiness",                     # b281: a ready item checked again
         **{"items#r%d" % n: "backlog" for n in (*range(48, 53), 192, 193)},    # b459, i1821: work retitle, work split
         "items#r40": "readiness",                                               # b444: a construct uncatalogued
         "items#r41": "readiness", "items#r109": "readiness",                    # b477: a model line breaks a rule; b398
         "items#r53": "readiness", "items#r54": "readiness",                     # b516: universal conditions only
         **{"items#r%d" % n: "readiness" for n in (178, 179, 180, 182, 183, 167, 168, 169, 170, 190, 191)},   # i1777: b333, b581, b845, i1426; i1668; i1685
         **{"items#r%d" % n: "readiness" for n in (75, 65, 66, 67, 68, 69, 70, 71, 78, 166)},   # b654 (b790), b648, b688, b694, b705, b845, b1061; i1657
         **{"items#r%d" % n: "backlog" for n in (*range(56, 64), *range(84, 103), 110, 111, 120, 121, *range(122, 127), 139, 140, 141, 147, 148, 149, *range(153, 166), *range(210, 232))},   # b578, b585: tracking's operations; b1094, b1095, b1093; b29; b1177; b1214; i1611; i1621; i1631; i1878
         **{"checking#r%d" % n: "design-model-check" for n in (*range(52, 57), 253, 254)},    # i1816
         "checking#r63": "design-model-check", "consistency#r52": "design-model-check",    # b538: senses; b319
         **{"reviews#r%d" % n: "batches" for n in (9, 24, 27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, *range(51, 55))},  # b492: a base merge resubmitted; i1270, i1372; i1367, i1418; i1421; i1434; i1702; i1704; i1706; b1196; b1198; i1838; i1840; i1847
         "reviews#r11": "batches", "reviews#r12": "batches",    # b69: a batch reopened with the person's finding
         **{"reviews#r%d" % n: "batches" for n in (13, 14, 15, 17, 18, 19, 20, 21, 22, 23)},  # b600, b703; b874, b983: a rebuild; b72
         **{"context-requests#r%d" % n: "requests" for n in (51, 52, 54, 55, 56)},    # b68: a thread out of step; b71
         **{"context-requests#r%d" % n: "requests" for n in (57, 58, 59, 60, 64, 65)}, "context-requests#r61": "intake"}    # b42: a term proposal; i1858; i1878; b38


def origin(node):
    """The capability the scenario's requirement moved from (`decision-tiers`), else the one `ADDED` names for one added
    since the move (b309), else its own capability."""
    cap, found = capability(node), scenario(node)
    if found is None:
        return None
    for tag in sorted(found.tags):
        if re.fullmatch(r"r\d+", tag) and "%s#%s" % (cap, tag) in _moved():
            return _moved()["%s#%s" % (cap, tag)].split("#")[0]
        if re.fullmatch(r"r\d+", tag) and "%s#%s" % (cap, tag) in ADDED:
            return ADDED["%s#%s" % (cap, tag)]
    return cap


def command(operation, params=()):
    """The command (with backticks) that requests `operation`, its flags and code-valued positionals written into
    it as the old handler keys spell them, and the rest: ([commands, most specific first], options, without)."""
    op = contract().operations[operation]
    base, options, without, words = op.command, [], [], []
    for name, value in params:
        param = op.parameters.get(name)
        if param is None:
            continue
        if value is None:
            if param.option:
                without.append("`%s`" % param.option)
        elif param.positional is not None:
            if isinstance(value, str) and value.startswith("`"):
                words.append(value.strip("`"))
        elif param.flag or value is True:
            words.append(param.option)
            options.append(("`%s`" % param.option, None))
        else:
            options.append(("`%s`" % param.option, value))
    options += [("`%s`" % o, None) for o in op.cli_only if o in ALWAYS]
    if operation in DEFAULT and not words:      # the option the command takes for the operation's plain request
        words.append(DEFAULT[operation])
        options.append(("`%s`" % DEFAULT[operation], None))
    options += [("`--hook`", None)] if op.hook else []     # a hook's operation: its command run as the hook
    longest = " ".join([base] + words)
    valued = " ".join([longest] + ["%s %s" % (o.strip("`"), v.strip("`")) for o, v in options if v is not None])
    found = ["`%s`" % valued] if valued != longest else []
    return found + ["`%s`" % longest] + (["`%s`" % base] if words else []), options, without


def commands(program):
    """Every command key (with backticks) a request of `program`'s operations is taken to: each command, and each
    with one of its flags; and the hooks' commands of `program`."""
    found = {c for c, flag in STARTS.values() if flag is None and c.strip("`").split()[0] == program}
    for op in contract().operations.values():
        if op.hook is None and op.command.split()[0] == program:
            found.add("`%s`" % op.command)
            found |= {"`%s %s`" % (op.command, p.option) for p in op.parameters.values() if p.flag}
    return sorted(found)


@cache
def _slots(operation):
    """{preposition: parameter} of the frames the vocabulary gives the verb of `operation` (`over <supersedes>`)."""
    found = {}
    for path in sorted((ROOT / "spec" / "vocabulary").glob("*.md")):
        for line in path.read_text().splitlines():
            if "→ operation %s." % operation in line or line.rstrip().endswith("→ operation %s" % operation):
                found.update({prep: param for prep, param in re.findall(r" (\w+) <([a-z -]+)>", line)})
    return found


def _things(call):
    """(parameter, "the K x") of each thing the request's frame names whose kind is a parameter of its operation
    (`recodifies the capability c1 in the item i1`: the capability), the parameters said apart not repeated."""
    op = contract().operations[call.term]
    said = {p for p, _ in call.params}
    found = re.findall(r"(?=\bthe ((?:[a-z-]+ ){0,2}?[a-z-]+) ([a-z]+\d+)\b)", call.text)
    out = [(k, "the %s %s" % (k, n)) for k, n in found if k in op.parameters and k not in said]
    for prep, param in _slots(call.term).items():       # a thing in a frame's slot: `over the design-decision d2`
        thing = re.search(r"\b%s (the [a-z -]+? [a-z]+\d+|`[^`]+`)" % prep, call.text)
        if thing and param in op.parameters and param not in said | {k for k, _ in out}:
            out.append((param, thing.group(1)))
    codes = [c for c in re.findall(r"`[^`]+`", call.text) if c not in {v for _, v in call.params}]
    open_ = [p for p, param in op.parameters.items() if param.option and p not in said | {k for k, _ in out}]
    return out + list(zip(open_, codes))      # a code the frame names: the first option left (`universal`)


def lookup_key(handlers, template, term):
    """For `features vocab --check`: the old key a request's step is taken to, else the key itself."""
    if template == "WhenRequests" and term in EVENTS:
        return "WhenHappens", EVENTS[term]
    if template == "WhenRequests" and term in contract().operations:
        commands, _, _ = command(term)
        return next((("WhenRuns", c) for c in commands if handlers(("WhenRuns", c))), ("WhenRuns", None))
    if template == "WhenHappens" and term == "start":
        return "WhenRuns", None
    for table in W.RENAMES.values():     # a kind the handlers know by its older word
        if term in table and (template.startswith("Given") or template.endswith("K_A")):
            return template, table[term]
    found = THENS.get(template) or (NEGATED.get(term) if template == "ThenDoesNot" else None)
    return found[0] if found else (template, term)


def _spell(np, operation, absent=()):
    """A parameter named by a Then as its option, over the operation's service's operations (requested_words.spell)."""
    if not operation:
        return np
    service = operation.split(".")[0]
    return W.spell(np, [contract().operations[operation]] + [o for i, o in contract().operations.items()
                                                         if i.split(".")[0] == service and i != operation], absent)


# the operations whose request the handlers took as an event (the person merges the pull request on the host)
EVENTS = {"batches.merge": "merge"}
def legacy(call, context, node, known):
    """`call` re-keyed for the CLI's handlers (in place): `known(key)` says whether a handler or a chain has a key."""
    said = list(call.nps)       # as the step says them, before the handlers' words (a parameter is spelled from these)
    W.renamed(call, origin(node))
    W.reverbed(call, origin(node))
    t = call.template
    if t == "WhenRequests" and call.term in EVENTS:     # what the handlers took as an event, not a command
        context["requested"] = (call.term, "`%s`" % contract().operations[call.term].command)
        call.template = "WhenHappens"
        call.term = call.event = EVENTS[call.term]
        return call
    if t == "WhenRequests" and call.term in contract().operations:     # a driven port's operation has no command
        commands, options, without = command(call.term, call.params + _things(call))
        chosen = next((c for c in commands if known(("WhenRuns", c))), commands[-1])
        chosen = PLAIN.get((origin(node), chosen), chosen)
        if origin(node) in W.RENAMES and not chosen.startswith("`work outcome "):    # a request's command: on it
            W.owner(call, [s.name for s in scenario(node).steps] if scenario(node) else [], "context request")
        context["requested"], context["absent"] = (call.term, chosen), list(call.without)
        call.template, call.term, call.command = "WhenRuns", chosen, chosen
        call.options, call.without = options, without
        call.text = W.runs_text(call, chosen)
        return call
    if t == "WhenHappens" and call.term == "start" and capability(node) in STARTS:
        chosen, flag = STARTS[capability(node)]
        context["requested"] = (None, chosen)
        call.template, call.term, call.command, call.without = "WhenRuns", chosen, chosen, []
        call.options = [(flag, None)] if flag else []
        call.names = []     # a hook is given no instance
        return call
    operation, chosen = context.get("requested", (None, None))
    program = "`%s`" % chosen.strip("`").split()[0] if chosen else None
    if t == "ThenDoesNot" and call.term == "change" and call.nps == ["a file"]:    # the request changed nothing
        call.template, call.term = "ThenChangesNothing", None
        return call
    negated = t == "ThenDoesNot" and call.term in NEGATED
    if t in THENS or negated:
        if t == "ThenNotifies" or negated and call.term == "notify":
            told = call.nps[0] if call.nps else ""
            call.names = [n for n in call.names if n not in told.split()]
            call.nps = call.nps[1:]
        if t == "ThenRefuses":
            call.nps = [chosen] if chosen else []
        if t in ("ThenCompletes", "ThenFails"):     # "fails this check": no thing is named
            call.nps = []
        template, term = _pick(node, THENS[t] if t in THENS else NEGATED[call.term])
        call.text = W.retext(call.text, program, t, term or {"ThenPrints": "print"}.get(template), chosen)
        call.template, call.subject = template, program or call.subject
        call.term = term if term is not None else call.subject
        call.event = term or call.event
        return call
    if t == "ThenDoes" and call.term in VERBS:
        said = call.term
        call.term = call.event = _pick(node, [(t, v) for v in VERBS[call.term]])[1]
        call.text = call.text.replace(" %s " % W.S3.get(said, said), " %s " % W.S3.get(call.term, call.term + "s"), 1)
    if t.startswith("Then") and call.term == "name":
        spelled = [_spell(np, operation, context.get("absent", ())) for np in said]
        call.nps = [s if s != o else n for s, o, n in zip(spelled, said, call.nps)]
    if t.startswith("Then") and call.subject and call.subject.endswith(" service") and program:
        call.subject = program
        call.text = W.retext(call.text, program, t, None, chosen)
    return call


def _pick(node, candidates):
    """The candidate key the step is tried with this time (`trying`), noting whether another is left."""
    alt = getattr(node, "_shop_alt", 0)
    node._shop_more = alt + 1 < len(candidates)
    return candidates[min(alt, len(candidates) - 1)]


def trying(step_function):
    """A step function that takes a step re-keyed to one of several keys (a thing kept: written, committed, posted
    or kept) to each in turn until one passes; the first failure when none does."""
    import pytest

    def run(text, request, docstring=None, datatable=None):
        node, first = request.node, None
        for alt in range(MOST):
            node._shop_alt, node._shop_more = alt, False
            try:
                return step_function(text, request, docstring, datatable)
            except (Exception, pytest.fail.Exception) as err:  # noqa: BLE001  (any failure tries the next key)
                first = first or err
                if not node._shop_more:
                    raise first from None
            finally:
                node._shop_alt = 0
        raise first
    return run
