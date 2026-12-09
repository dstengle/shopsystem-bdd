"""features/graphs.feature's transitions that pass a thing on (graphs r52, r53, i1286): graphs_handlers_wrapped_program's
compile of a member line whose logical form holds a fan-out, or whose trigger and response name one referent, and the
Thens of the program's transition holding the fan-out or forwarding the forwarded referent.

A logical form that holds a fan-out is the line's (`FAN`): the person adds a note and the notes service labels every
note with the tag of the note, `every [x: note] ... scope request(e, notes.label, object: x)` as `spec parse --form`
prints it. A forwarded referent is the note graphs_handlers' line names in its trigger ("the person adds a note") and
in its response's request ("file the note"). Each is bound to {ref, kind} as the form names it. Loaded after
graphs_handlers_wrapped_program, so tried first; every other step passed on to it."""
import json
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
P = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped_program.py"))]
G, R = P.G, P.R
FAN = "When the person adds a note, the notes service shall label every note with the tag of the note."
EVERY = re.compile(r"^(\s*)every \[(x\d+): ([^,\]]+)")


def fanned(step):
    return P.mine(step) and any(" holds the fan-out " in s.name and s.name.startswith("the logical form")
                                for s in R.steps(step))


@W.local("WhenRuns")
def compiles(step):
    """graphs_handlers_wrapped_program's compile, the member line the fan-out's (`FAN`)."""
    if not fanned(step):
        return False
    build = G.build

    def fan_line(s):
        build(s)
        w, path = G.world(s), layout.located(s.repo).capability(G.CAPABILITY)
        path.write_text(path.read_text().replace(w["line"], FAN))
        w["line"] = FAN
    G.build = fan_line
    try:
        return P.compiles(step)
    finally:
        G.build = build


def form(step, w):
    return json.loads(step.run("spec", "parse", "--form", "--json", w["line"]).stdout)["content"].splitlines()


def block(lines, start):
    pad = len(lines[start]) - len(lines[start].lstrip())
    out = []
    for x in lines[start + 1:]:
        if len(x) - len(x.lstrip()) <= pad:
            break
        out.append(x)
    return out


def fans(step, w, operation):
    """(ref, kind) of each `every` box of the printed form whose scope requests `operation` of its referent."""
    lines, out = form(step, w), []
    for k, x in enumerate(lines):
        found = EVERY.match(x)
        if found and re.search(r"request\(e\d+, %s, .*object: %s\)" % (re.escape(operation), found.group(2)),
                               "\n".join(block(lines, k))):
            out.append((found.group(2), found.group(3)))
    return out


def forwarded(step, w, operation):
    """(ref, kind) of each referent the printed form's trigger names, not a constant, that its response's request of
    `operation` names too."""
    lines = form(step, w)
    head = next(x for x in lines if x.strip().startswith("shall"))
    start = next(k for k, x in enumerate(lines) if x.strip().startswith(("when", "if")))
    trigger = re.findall(r"\b(x\d+)\b", "\n".join([lines[start]] + block(lines, start)))
    response = next(k for k, x in enumerate(lines) if x.strip().startswith("response"))
    asked = [x for x in block(lines, response) if re.search(r"request\(e\d+, %s," % re.escape(operation), x)]
    named = set(re.findall(r"\b(x\d+)\b", "\n".join(asked)))
    constants = {n for n, _ in re.findall(r"(x\d+): ([^,\]]+)", head)}
    kinds = dict(re.findall(r"(x\d+): ([^,\]]+)", "\n".join(lines)))
    return [(n, kinds[n]) for n in dict.fromkeys(trigger) if n in named and n not in constants]


@W.local("ThenDoes")
def passes(step):
    """The graph transition g2 holds the fan-out f1 / forwards the forwarded referent f1."""
    if not P.mine(step):
        return False
    w = G.world(step)
    subject, obj = (step.names + [None, None])[:2]
    if step.term == "holds" and P.kind_of(w, obj) == "fan-out":
        found = G.transition(step, subject)
        expected = fans(step, w, found["reaches"])
        assert expected and [(f["ref"], f["kind"]) for f in found.get("fan-outs") or []] == expected, (found, expected)
        assert all(f["logic"]["op"] == "every" for f in found["fan-outs"]), found
    elif step.term in ("forward", "forwards"):
        found = G.transition(step, subject)
        expected = forwarded(step, w, found["reaches"])
        assert expected and [(f["ref"], f["kind"]) for f in found.get("forwards") or []] == expected, (found, expected)
    else:
        return False
    w["bound"][obj] = expected[0]
    return None


sys.modules["vocab"].handler("ThenDoes", "forward")(P.untaken)       # `features vocab --check`
