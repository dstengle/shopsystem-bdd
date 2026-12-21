"""Handlers of the check results a commit keeps (b1198): the audit of a feature (scenarios r101-r104) and of the decisions
index (decisions r39-r41), each taking only a step of a scenario of its own, ahead of the handlers of its feature (this
file is loaded after them): feature_file_tools_world's `OWN` and work_queue_world's `LOCAL`.

The Givens are kept as facts (`given`) and written by the When. The repository is committed, and a check result a Given
names is made there first: a feature's by the audit itself, a test's as a submit's test run keeps it. Where the request
must not take a result, one is kept all the same, for the change that is then left uncommitted, or for the commit before
the head, and is shown to answer the same request before that change (`answered`), so the scenario fails where the
result would be taken in spite of it. The decision and its test are decision_tiers_handlers' (`enforced_by`, a test
that marks each run outside the repository)."""
import re
import sys

from plumbing import layout

W, FOUR = (sys.modules[n] for n in ("shop_work_queue_world", "shop_world_four"))
H, G = (sys.modules[n] for n in ("shop_design_model_check_handlers", "shop_feature_file_tools_capability"))
OWN = sys.modules["shop_feature_file_tools_world"].OWN
vocab = sys.modules["vocab"]
requested = vocab.vocab4.requested
GROUPS = {"scenarios": {"r101", "r102", "r103", "r104"}, "decisions": {"r39", "r40", "r41"}}
AGAIN = "when audited before"
NAME = "c1"      # feature_file_tools_capability's


def mine(step):
    found, cap = requested.scenario(step.request.node), requested.capability(step.request.node)
    return found is not None and bool(GROUPS.get(cap, set()) & set(found.tags))


def _owned(key, fn):
    before = OWN.get(key)

    def run(step):
        if mine(step):
            return fn(step)
        found = before or vocab.lookup(*key)
        assert found is not None, "no handler of %s %s takes the step: %s" % (key + (step.text,))
        return found(step)
    return run


def first(template, *terms, registry=False):
    """fn handles the keys' steps in these scenarios, before any other handler; with `registry`, keys no other handler
    has, claimed for `features vocab --check` too."""
    def mark(fn):
        W.local(template)(lambda step: fn(step) if step.term in terms and mine(step) else False)
        for term in terms:
            OWN[(template, term)] = _owned((template, term), fn)
            if registry:
                FOUR.four(template, term, *GROUPS)(lambda step: fn(step) if mine(step) else False)
        return fn
    return mark


def facts(step):
    return step.context.setdefault("check results", set())


# --- the Givens ---------------------------------------------------------------------------------------------------
@first("GivenK", "head", "check result", registry=True)
@first("GivenK", "uncommitted change", "test run", "feature", "capability")
def given_k(step):
    """An instance, made by what the Givens say of it."""


@first("GivenDoes", "for", registry=True)
@first("GivenDoes", "has", "holds", "select")
def given_does(step):
    """`the feature f1 has the check result c2`, `no check result of the test t1 is for a head of this repository`,
    `this repository holds the uncommitted change u1`, ...: what the When writes."""
    said = re.sub(r"\b(?:the|a|an) | [a-z]\d+\b", "", step.text)
    assert said in ("capability has feature", "repository has head", "this repository has head", "check result is for head",
                    "feature has check result", "test has check result", "this repository holds no uncommitted change",
                    "this repository holds uncommitted change", "no check result of feature is for head of this repository",
                    "no check result of test is for head of this repository", "this repository has decisions index",
                    "test run selects test"), (step.text, said)
    facts(step).add(said)


# --- the When -----------------------------------------------------------------------------------------------------
def _taken_before(step, result, answered):
    """The repository committed, and the check result a Given names, or one the request must not take, kept by
    `result(commit)`; then what the request must see before it: the change uncommitted, or another commit the head."""
    said, commit = facts(step), W.init(step.repo)
    none = [f for f in said if f.startswith("no check result ")]
    changed = "this repository holds uncommitted change" in said
    if none or changed or any(f.endswith(" has check result") for f in said):
        result(commit)
    if none or changed:
        answered()
        (step.repo / "u1.md").write_text("a change\n")
    if none:
        commit = W.init(step.repo)
    step.context["commit"] = commit


@first("WhenRuns", "`features generate`", "`features generate --check`")
def generates(step):
    """`features generate --check` of the one capability, its feature generated and committed."""
    code, line = G.examples()[0]
    G.capability(step.repo, "### [r1] %s\n%s\n" % (code, line))
    assert step.run("features", "generate", NAME).returncode == 0, step.text

    def audit(*_):
        done = step.run("features", "generate", "--check", NAME)
        assert done.returncode == 0, (step.text, done.stdout, done.stderr)
        return done

    def answered():
        assert AGAIN in audit().stdout, "the check result kept does not answer before the change"
    _taken_before(step, audit, answered)
    if "this repository holds no uncommitted change" in facts(step) and "feature has check result" not in facts(step):
        assert not _held(step), "a check result kept before the audit"
    step.context["result"] = audit()


def _ran(step):
    """The tests that ran, by the marks each leaves (decision_tiers_handlers' `source`)."""
    marks = step.context["outside"] / "ran"
    return marks.read_text().split() if marks.is_file() else []


@first("WhenRuns", "`spec decisions`", "`spec decisions --check`")
def rebuilds(step):
    """`spec decisions --check`, the decisions index rebuilt and committed before it."""
    import check_results      # when a step runs, so an audit by an earlier plugin loads this file
    H.base(step.repo, step.context)
    assert step.run("spec", "decisions").returncode == 0, step.text

    def result(commit):
        check_results.keep_tests(step.repo, commit, [step.context["says"]["t1"]], [])

    def answered():
        step.run("spec", "decisions", "--check")
        assert _ran(step) == [], "the check result kept does not answer before the change"
    _taken_before(step, result, answered)
    step.context["result"] = step.run("spec", "decisions", "--check")


# --- the Thens ----------------------------------------------------------------------------------------------------
def _held(step):
    """The capabilities whose feature has a check result for the head of the repository."""
    import check_results
    return check_results.Audit(step.repo, {NAME: layout.located(step.repo).feature(NAME)}).held


def _answer(step):
    done = step.context["result"]
    assert done.returncode == 0 and "Traceback" not in done.stderr, (done.stdout, done.stderr)
    return done.stdout


@first("ThenPrints", "`features`", "`spec`", None)
def returns(step):
    """`returns the check result c2`: the audit kept for the head, naming the commit and the capability; `returns the
    verdict of the test t1`: the decision holds by its test."""
    out = _answer(step)
    if "check result" in step.text:
        assert "held at commit %s %s: %s\n" % (step.context["commit"][:12], AGAIN, NAME) in out, out
    else:
        assert "verdict of the test t1" in step.text, step.text
        assert re.search(r"^holds .*: %s( \(passed at commit \w+\))?$" % re.escape(step.context["says"]["t1"]), out,
                         re.MULTILINE), out


@first("ThenPrintsNot", "`features`", None)
def returns_not(step):
    assert "check result" in step.text and AGAIN not in _answer(step), step.context["result"].stdout


@first("ThenDoes", *requested.KEEPS)
def keeps(step):
    """`keeps the check result c2`: the feature has it at the head; `keeps the test run t2`: the test ran, once."""
    if "check result" in step.text:
        _answer(step)
        assert _held(step) == [NAME], step.text
    else:
        assert "test run" in step.text and _ran(step) == ["t1"], (step.text, _ran(step))


@first("ThenDoes", "for", "select", registry=True)
@first("ThenDoes", "has")
def then_does(step):
    """`the test run t2 selects the test t1`; `this repository has the head h1`, `the check result c2 is for the head
    h1`, `the feature f1 has the check result c2`: the head is the commit audited, and the feature's result is its."""
    if step.term == "select":
        assert _ran(step) == ["t1"], (step.text, _ran(step))
        return
    assert W.head(step.repo) == step.context["commit"] and _held(step) == [NAME], step.text


@first("ThenDoesNot", *requested.KEEPS)
def keeps_not(step):
    """`does not keep the test run t2`: the test did not run."""
    assert "test run" in step.text and _ran(step) == [], (step.text, _ran(step))
