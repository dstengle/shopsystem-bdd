"""The step bindings of the scenarios of a review task in features/evaluations.feature, imported whole by
test_evaluations: an evaluation run of the unit `review` over the home of evaluation_world, its task greet given a
prepared change (evaluation_world's CHANGE) and the planted findings the Givens name (`planted`), and the stand-in's
review node replying the review findings the Givens name (`reply`).

A review finding's place is in notes.py, a hundred lines from the next (`place`). A planted finding it borders is
within three lines of it, the one it points at on its line and the others one, two and three lines away; one no review
finding borders is far from every one. A review finding mentions a planted finding by its words, `sign-<name>`, and is
titled `the flaw of <name>`, so that what names it can be read in what the run prints."""
import json

from evaluation_facts import end_of, ident_of, named_of, said_of
from evaluation_world import CHANGE
from pytest_bdd import given, parsers, then

ITEM = "i1"         # the item of the task greet, which the prepared change is committed for
CHANGED = ["notes.py"]      # the files of the prepared change
NEAR = ("borders", "points at")
FOUND = {"baseline": ["p1", "p2"], "variation": ["p1", None]}     # the planted finding each of two fix now findings
# holds in an attempt of each arm, of the two planted findings, where an arm's recall and precision are compared


def of_review(w):
    """Whether the Givens are of a review task: its prepared change, a review finding or a planted finding."""
    return bool(said_of(w, "standard task", "prepared change") or named_of(w, "review finding")
                or named_of(w, "planted finding"))


def acceptance(w):
    """The outcome of the shop's finish of the batch: refused where a Given says the prepared change's is."""
    refused = any(w["states"].get(x) == "refused" for _, x in said_of(w, "prepared change", "acceptance"))
    return "refused" if refused else "done"


def relations(w, r=None, verb=None, p=None):
    """The (review finding, verb, planted finding) the Givens say, of `r`, `verb` and `p` where given."""
    return [(r2, v, p2) for r2, v, p2 in w.get("review", [])
            if r in (None, r2) and verb in (None, v) and p in (None, p2)]


def place(w, r):
    return 100 * (named_of(w, "review finding").index(r) + 1)


def line_of(w, p):
    """The line of the planted finding `p`, as the module's docstring places it."""
    near = [r for r, v, _ in relations(w, p=p) if v in NEAR]
    if not near:
        return 1000 + 10 * named_of(w, "planted finding").index(p)
    r = near[0]
    if relations(w, r, "points at", p):
        return place(w, r)
    others = [q for _, v, q in relations(w, r) if v == "borders" and not relations(w, r, "points at", q)]
    return place(w, r) + 1 + others.index(p)


def planted(w):
    """{name: {file, lines, names}} of every planted finding the Givens name."""
    return {p: {"file": "notes.py", "lines": [line_of(w, p)] * 2, "names": r"\bsign-%s\b" % p}
            for p in named_of(w, "planted finding")}


def mentioned(w, r):
    """The planted findings whose words the review finding `r` holds: those it mentions, and where it borders several
    and mentions only others, the first it borders too, so that it mentions several of which one it borders."""
    said = [p for _, _, p in relations(w, r, "mentions")]
    near = [p for _, v, p in relations(w, r) if v in NEAR]
    return [near[0], *said] if len(near) > 1 and said and not set(said) & set(near) else said


def findings(w):
    """The review findings of the reply, in the findings form as the stand-in reads it."""
    return [{"grade": "medium", "triage": w.get("triage", {}).get(r, "fix now"), "title": "the flaw of %s" % r,
             "item": ITEM, "where": "notes.py:%d" % place(w, r),
             "body": " ".join(["a defect"] + ["sign-%s" % p for p in mentioned(w, r)])}
            for r in named_of(w, "review finding")]


def reply(w, given):
    """The review's reply, `given`'s outcome: its findings, or a text outside the findings form."""
    text = "## Verdict\nno findings here\n" if w.get("outside") else json.dumps({"findings": findings(w)})
    return {**given, "content": {"reply": text}}


def reviewed(w, arm):
    """What an attempt of `arm` holds of its review where the task's unit is `review`: its planted findings, and its two
    fix now findings and those each holds (FOUND)."""
    if w.get("unit") != "review":
        return {}
    return {"seeds": ["p1", "p2"], "found": [{"finding": k, "seeds": [s] if s else [], "confirm": False}
                                           for k, s in enumerate(FOUND[arm], 1)]}


def attempt_with(w, kind, x):
    [a] = [s for s, o in said_of(w, "attempt", kind) if o == x]
    return a


def number_of(w, r):
    return named_of(w, "review finding").index(r) + 1


@given(parsers.re(r"^the triage of the review finding (?P<r>\w+) is `(?P<value>[a-z ]+)`$"))
def a_triage(world, r, value):
    assert world["kinds"][r] == "review finding"
    world.setdefault("triage", {})[r] = value


@given(parsers.re(r"^the review finding (?P<r>\w+) (?P<verb>borders|mentions|points at) the planted finding "
                  r"(?P<p>\w+)$"))
def a_relation(world, r, verb, p):
    assert (world["kinds"][r], world["kinds"][p]) == ("review finding", "planted finding")
    world.setdefault("review", []).append((r, verb, p))


@given(parsers.re(r"^the review finding (?P<r>\w+) (?P<verb>mentions|holds) no planted finding$"))
def no_relation(world, r, verb):
    """The absence of one: it borders none where it holds none."""
    assert world["kinds"][r] == "review finding"
    assert not relations(world, r, "mentions" if verb == "mentions" else None)


@given(parsers.re(r"^no review finding of the attempt (?P<a>\w+) holds the planted finding (?P<p>\w+)$"))
def none_holds(world, a, p):
    assert (world["kinds"][a], world["kinds"][p]) == ("attempt", "planted finding")
    assert not relations(world, p=p)


@given(parsers.re(r"^the reply (?P<r>\w+) does not conform to the findings form$"))
def outside_form(world, r):
    assert world["kinds"][r] == "reply"
    world["outside"] = True


@given(parsers.re(r"^the outcome of the acceptance (?P<a>\w+) is `(?P<value>[a-z]+)`$"))
def an_acceptance(world, a, value):
    assert world["kinds"][a] == "acceptance"
    world["states"][a] = value


@then(parsers.re(r"^the checkout (?P<c>\w+) holds the prepared change (?P<p>\w+)$"))
def holds_change(world, c, p):
    """The change committed on the task's worktree for its item, kept as the attempt's diff."""
    assert world["code"] == 0, (world["out"], world["err"])
    ident = ident_of(world, attempt_with(world, "checkout", c))
    diff = (world["home"].folder / "replies" / (ident + ".diff")).read_text()
    assert CHANGE.strip() in diff and "Item: %s" % ITEM in diff, diff
    assert world["home"].kept()[ident]["change"] == CHANGED, world["home"].kept()[ident]
    world["held"][p] = (ident, lambda end: end["change"] == CHANGED)


@then(parsers.re(r"^the review finding (?P<r>\w+) holds the planted finding (?P<p>\w+)$"))
def holds_planted(world, r, p):
    assert world["code"] == 0, (world["out"], world["err"])
    a = attempt_with(world, "review finding", r)

    def check(end):
        return [f["seeds"] for f in end["found"] or [] if f["finding"] == number_of(world, r)] == [[p]]
    assert check(end_of(world, a)), end_of(world, a)
    world["held"][p] = (ident_of(world, a), check)


@then(parsers.re(r"^the shop program reads the reply (?P<r>\w+)$"))
def reads_reply(world, r):
    """Read once for each arm's attempt, by the arm's shop program, its findings kept."""
    assert world["code"] == 0, (world["out"], world["err"])
    a = attempt_with(world, "reply", r)
    arm = ident_of(world, a).split(".")[1]
    assert [c["arm"] for c in world["home"].requests("work", "batch", "findings")].count(arm) == 1
    assert end_of(world, a)["found"] == [], end_of(world, a)


@then(parsers.re(r"^the evaluations service names the review finding (?P<r>\w+)$"))
def names_review_finding(world, r):
    assert world["code"] == 0 and "the flaw of %s, at notes.py:%d" % (r, place(world, r)) in world["out"], \
        (world["out"], world["err"])


@then(parsers.re(r"^the evaluations service names the planted finding (?P<p>\w+)$"))
def names_planted(world, p):
    assert world["code"] == 0 and "missed %s" % p in world["out"], (world["out"], world["err"])


@then(parsers.re(r"^the evaluations service names the standard task (?P<s>\w+)$"))
def names_task(world, s):
    assert world["kinds"][s] == "standard task"
    assert "the standard task greet" in world["err"].partition("refused: ")[2], world["err"]


@then(parsers.re(r"^the evaluations service returns the (?P<kind>recall|precision) (?P<x>\w+)$"))
def returns_figure(world, kind, x):
    """The arm's figure, of the fix now findings FOUND: the baseline's hold both planted findings, the variation's one
    and a finding beyond them."""
    [arm] = [s for s, o in said_of(world, "variation", kind) + said_of(world, "baseline", kind) if o == x]
    held, of = world["found"]["review"][world["kinds"][arm]][kind]
    assert of and held / of == (1.0 if world["kinds"][arm] == "baseline" else 0.5), world["found"]["review"]


__all__ = [n for n in dir() if n.startswith("pytestbdd_")] + ["reviewed"]
