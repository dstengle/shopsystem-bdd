"""feature-file-tools' handlers in the step grammar 4 (b240 phase 21): a Given records an instance or a fact in
feature_file_tools_world, the When writes the files they describe (`build`, or for `features generate` and `features
vocab` feature_file_tools_capability) and runs `features` with the command's options and their
arguments, each argument an instance's value; the Thens read what it printed and how it exited, an instance named by
its value (a scenario by its title, a feature file by its path, a tag as written).

Example data of a capability and of its feature file (g106, g107, g110) is written as the given block holds it, and an
instance the Givens bind to it takes what it holds (`a capability c1`, the scenario of its feature file)."""
import importlib.util
import re
import shlex
import sys
from pathlib import Path

from plumbing import layout


def shared(name, file):
    """A world module loaded once by path, the one the other modules load under the same name."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


W = shared("shop_feature_file_tools_world", "feature_file_tools_world.py")
GEN = shared("shop_feature_file_tools_capability", "feature_file_tools_capability.py")
ORDER = shared("shop_feature_file_tools_order", "feature_file_tools_order.py")
WS = shared("shop_feature_file_tools_workspace", "feature_file_tools_workspace.py")     # i1437
VOC = shared("shop_feature_file_tools_vocabulary", "feature_file_tools_vocabulary.py")     # i1502
RUN = shared("shop_feature_file_tools_run", "feature_file_tools_run.py")     # i1791

INDEX = ("---\nid: bounded-context/ex.com/prod/ctx\nlanguage: codified-2\nimports: [cli]\n---\n# ctx\n\n## Glossary\n\n"
         "- **the person** (proper noun): the human who runs the tools. Kind of: agent.\n"     # what r1 of g111's
         "- **`shelf`** (proper noun): the tool of the shelf. Kind of: tool.\n"                # example data says
         "- **write** (verb, action): a tool keeps a thing. Forms: writes, written. Frame: tool writes thing.\n")
KINDS = ("feature file", "scenario", "scenario title", "tag", "requirement tag", "docstring", "scenario line",
         "scenario outline", "examples row", "rule block", "subdirectory", "replacement", "search text", "binding",
         "scenarios call", "test module", "step", "feature", "requirement", "universal condition",
         "capability", "handler", "act", "referent", "description", "precondition", "count", "restriction",
         "upper bound", "instance", "counter-example", "boundary", "given step", "order", "verb", "workspace", VOC.KIND,
         GEN.DERIVED.KIND) + GEN.REQ.KINDS
FILES = ("`features count`", "`features list`", "`features deprecated`", "`features bindings`")


def write(step, rel, text):
    path = step.repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


# --- the Givens ---------------------------------------------------------------------------------------------------
@W.own("GivenCodeText", "feature file", "capability")
def given_data(step):
    """Example data: the file the given block holds (a capability under spec/capabilities/, with an index)."""
    name = step.names[0].strip("`")
    if step.term == "capability":
        if not (step.repo / "spec" / "index.md").is_file():
            write(step, "spec/index.md", INDEX)
        name = "spec/capabilities/%s.md" % name
    write(step, name, step.docstring + "\n")


@W.own("GivenK", "aggregate", "use case", "element", registry=False)     # i1884
@W.own("GivenK", "test", "earlier test output", registry=False)     # i1791
@W.own("GivenK", *KINDS)
def given_k(step):
    w, name = W.world(step), step.names[0]
    w["kinds"][name] = step.kind
    caps = sorted((step.repo / "spec" / "capabilities").glob("*.md"))
    if step.kind == "capability" and caps:      # the example data's capability
        w["values"][name] = caps[0].stem


@W.own("GivenNo", "has", registry=False)     # `no aggregate has the derived requirement d1` (i1884)
@W.own("GivenDoes", "read", registry=False)     # i1884
@W.own("GivenDoes", "break", "break at", registry=False)     # i1791
@W.own("GivenDoes", "has", "contain", "bind", "use", "conform", "entail", "holds", "bring in", "precede", "allow",
       "assert", "mention", "take", "make", "govern", "introduce", "exist")
def given_does(step):
    W.record(step)
    w = W.world(step)
    a, b = w["facts"][-1][1:3]
    if W.kind(w, a) == "capability" and W.kind(w, b) == "feature":
        w["values"][b] = "features/%s.feature" % W.value(w, a)
    if W.kind(w, a) == "feature" and W.kind(w, b) in ("scenario", "step"):     # what the example's feature holds
        if a in w["values"] or layout.located(step.repo).features.is_dir():
            held(step, w, a, b)
        else:     # a workspace's feature, written by the When (i1437); else unread there
            w.setdefault("later", []).append((a, b))


def held(step, w, a, b):
    w["values"][a] = w["values"].get(a) or GEN.feature(step, w, a)
    text = (step.repo / w["values"][a]).read_text()
    pattern = r"^\s*Scenario: (.*)$" if W.kind(w, b) == "scenario" else r"^\s*(?:Given|When|Then) (.*)$"
    w["values"][b] = re.findall(pattern, text, re.MULTILINE)[0]


@W.own("GivenDoesNot", "has", "introduce")
def given_does_not(step):
    W.record(step, False)


@W.own("GivenK_A", "capability")
def given_attribute(step):
    """`the capability c1 is `codified-2``: the attribute's value written into the example's capability, or kept for
    the capability the When writes."""
    w = W.world(step)
    w.setdefault("attrs", {})[step.attribute] = step.values[0].strip("`")
    name = w["values"].get(step.names[0])
    if name:
        path = step.repo / "spec" / "capabilities" / ("%s.md" % name)
        field = {"group": "group", "language": "language"}[step.attribute]
        path.write_text(re.sub(r"^%s: .*$" % field, "%s: %s" % (field, step.values[0].strip("`")), path.read_text(),
                               count=1, flags=re.MULTILINE))


@W.own("GivenK_A", "test", registry=False)
def given_verdict(step):
    """`the verdict of the test t3 is `passed`` (i1791)."""
    assert step.attribute == "verdict", step.text
    W.world(step).setdefault("verdicts", {})[step.names[0]] = step.values[0]


@W.own("GivenK_A", "term", registry=False)
def given_unlabelled(step):
    """`the term t1 has no part of speech` (b171): the term the capability's context holds, under a label that is no
    part of speech, written when the command runs (feature_file_tools_capability's `unlabelled`)."""
    assert not step.values and step.attribute == "part of speech", step.text
    W.world(step)["unlabelled"] = step.names[0].strip("`")


# --- the When -----------------------------------------------------------------------------------------------------
def argument(w, text):
    return text.strip("`") if text.startswith("`") else W.value(w, W.ref(text))


@W.own("WhenRuns", *FILES, "`features generate`", "`features vocab`")
def runs(step):
    w, before = W.world(step), []
    if WS.mine(w):     # the audit of a workspace's feature (i1437)
        before, names = WS.prepare(step, w, W.facts, INDEX)
    else:
        for a, b in w.get("later", []):
            held(step, w, a, b)
        names = GEN.prepare(step) if step.command not in FILES else W.build(step) or []
    args = before + shlex.split(step.command.strip("`"))[1:]
    for code, text in step.options:
        args += [code.strip("`")] + ([argument(w, text)] if text else [])
    VOC.held(step, w)
    program, env = VOC.installed(step) if VOC.absent(w) else ("features", None)     # no step vocabulary (i1502)
    step.context["result"] = step.run(program, *args, *names, env=env)


@W.own("WhenRuns", "`features test`")
def runs_the_scenarios(step):
    RUN.prepare(step, W.world(step))     # i1791
    step.context["result"] = RUN.run(step)


# --- the Thens ----------------------------------------------------------------------------------------------------
def result(step):
    done = step.context["result"]
    assert "Traceback" not in done.stderr, done.stderr
    return done


def said(step, np):
    """What output shows of a noun phrase: a number as `total <n>`, a code as it is, an instance by its value."""
    w = W.world(step)
    if np == "this bounded context":     # by its id (i1502)
        return VOC.CONTEXT
    if np.startswith("the number of scenarios of "):
        f = W.ref(np)
        return "total %d" % sum(W.owner(w, s) == f for s in W.free(w))
    if np.startswith("the number of examples rows of "):
        o = W.ref(np)
        return "total %d" % len([e for o2, e in W.facts(w, "has", ("scenario outline",)) if o2 == o])
    return argument(w, np)


@W.own("ThenPrints", "`features`")
def prints(step):
    out, w = result(step).stdout, W.world(step)
    if RUN.mine(step):
        return RUN.then(step, w, result(step))
    for np in step.nps:
        if np.startswith("the scenario title ") and W.ref(np) not in w["values"] and not any(
                t == W.ref(np) for _, t in W.facts(w, "has", W.SCENARIOS, ("scenario title",))):
            shown = sorted({W.title(w, s) for s, k in w["kinds"].items() if k in W.SCENARIOS and W.title(w, s) in out})
            assert shown, (np, out)      # first named here: the title of a scenario it printed, or one of several
            if len(shown) > 1:           # each printed; a later Then says which (`waiting`)
                w.setdefault("one_of", {})[W.ref(np)] = shown
                continue
            (w["values"][W.ref(np)],) = shown     # the one printed
        assert said(step, np) in out, (said(step, np), out)


@sys.modules["vocab"].at_end
def waiting(context):
    """A scenario title a Then left to one of several printed and no later Then said which."""
    w = context.get("ff", {})
    return ["%s is one of %s printed and no Then says which" % (name, ", ".join(found))
            for name, found in w.get("one_of", {}).items() if name not in w.get("values", {})]


@W.own("ThenPrintsNot", "`features`")
def prints_not(step):
    done = result(step)
    if RUN.mine(step):
        return RUN.then_not(step, W.world(step), done)
    for np in step.nps:
        assert said(step, np) not in done.stdout, (said(step, np), done.stdout)


@W.own("ThenExitsOk", "`features`")
def exits_ok(step):
    """The request completed: `features` exited 0, and an audit found every step its handler (i1437)."""
    done = result(step)
    assert done.returncode == 0 and "outcome: failed" not in done.stdout, (done.stdout, done.stderr)
    if WS.mine(W.world(step)):
        assert "every step has one handler" in done.stdout, done.stdout


@W.own("ThenExitsErr", "`features`")
def exits_err(step):
    done = result(step)
    if RUN.mine(step):
        return RUN.failed(done)
    assert done.returncode != 0, done.stdout
    for np in step.nps:
        assert said(step, np) in done.stdout + done.stderr, (said(step, np), done.stdout, done.stderr)


@W.own("ThenDoes", "mention", "introduce")     # a request's feature's steps (b418)
@W.own("ThenDoes", "write", "use", registry=False)
@W.own("ThenDoes", "refuse", "name", "has", "follow", "satisfy")
def then_does(step):
    done, w = result(step), W.world(step)
    if RUN.mine(step):     # a run of the scenarios (i1791)
        return RUN.then(step, w, done)
    if GEN.REQ.mine(w):     # a request's feature (b418)
        return GEN.REQ.then(step, w)
    if GEN.TITLED.mine(w):     # its tag and its title (i1759)
        return GEN.TITLED.then(step, w, GEN.NAME)
    if ORDER.mine(w, step):     # the order of a scenario's Thens (r111)
        getattr(ORDER, {"has": "has", "follow": "follows"}.get(step.term, "writes"))(step, w)
    elif step.term == "use" and step.subject.startswith("the step"):     # the step s2 uses `nothing` (b274)
        GEN.USES.uses(step, GEN.NAME)
    elif step.term == "use" and step.subject.startswith("the given step"):     # b716
        GEN.USES.given_code(step, w, GEN.NAME)
    elif step.term == "use" and step.subject.startswith("the counter-example"):     # `has-no-value` (b743)
        GEN.valueless(step, w)
    elif step.term == "use":      # the scenario s1 uses `only` (b272)
        GEN.uses(step, w)
    elif step.term == "refuse":
        assert done.returncode != 0, done.stdout
        assert not VOC.absent(w) or done.gave("refused"), (done.outcome, done.stdout, done.stderr)     # no failed check
    elif step.term == "name":
        assert said(step, step.nps[0]) in done.stdout + done.stderr, (step.nps[0], done.stdout, done.stderr)
    elif step.term == "has":
        GEN.has(step, w)
    elif step.term == "satisfy":
        GEN.collections(step, w, "satisfy")
    else:
        GEN.writes(step, w)


# "does not keep" is tried as each of these (requested.py's NEGATED): every one this feature's, so that another
# feature's handler of one (requests' "does not post") never passes a step this one fails (b416)
@W.own("ThenDoesNot", "write", "commit", "post", "keep", "make", "rewrite", "publish", "name", registry=False)
def then_does_not(step):
    w = W.world(step)
    if RUN.mine(step):     # a run of the scenarios (i1791)
        return RUN.then_not(step, w, result(step))
    if GEN.REQ.mine(w):     # a request's feature (b418)
        return GEN.REQ.then(step, w, False)
    (ORDER.writes_not if ORDER.mine(w, step) else GEN.writes_not)(step, w)


@W.own("ThenDoesNot", "use")
def then_uses_not(step):
    """`the counter-example c3 does not use the code c2` (b732)."""
    result(step)
    GEN.unused(step, W.world(step))


def unoverstated(step):
    """`features does not write the file f1` (requests' handler of ThenDoesNot write, when a capability condition of
    the codified-2 world kept what its feature must hold and must not under `generated`): `features generate` wrote
    the capability's feature, which holds the one and not the other."""
    result(step)
    assert step.context["result"].returncode == 0, step.context["result"].stderr
    kept, entailed = step.context["generated"]
    texts = [p.read_text() for p in sorted((step.repo / "features").glob("*.feature"))]
    assert texts, "features generate wrote no feature file"
    assert any(kept.search(t) for t in texts), (kept.pattern, texts)
    assert not any(entailed.search(t) for t in texts), (entailed.pattern, texts)
