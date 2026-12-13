"""design-model-check's worlds of a line that says what always or never holds (consistency r61-r66, b542), rows
design_model_check_worlds' TABLE takes first, each codified2_world's with the lines here. One such line alone, a
requirement's or a universal condition's, has a translation. PRINT obliges printing a done stage on a session's ending
it, and FOLLOWED forbids printing the stage ended where the session follows it, so the two apply together to a done
stage the session follows: no clash where an invariant says a session never follows a done stage, an L1 where the only
invariant is of an open stage, and an L1 where the first line by itself says the state the invariant rules out. Of
five invariants the second contradicts the first, the third and the fourth, and the fifth is of another relation."""
import sys

H = sys.modules["shop_design_model_check_handlers"]     # loaded by design_model_check_worlds before this module
C2 = sys.modules["shop_codified2_world"]


def lines(*texts, name="thing", universal=()):
    """A builder: the smallest codified-2 world, the r1, r2 ... of its capability `name` (the one the When names, where
    it names one) `texts`, and its U1, U2 ... `universal`."""
    return lambda step: C2.context(step.repo, H.PATH, list(texts), name=name, universal=universal)


FOLLOWS = C2.LINES["invariant"][0]
PRINT = "While a stage is `done`, when a session ends the stage, `work` shall print the stage."
BOTH = ("While a session follows a stage and the stage is `done`, when the session ends the stage, `work` shall print "
        "the stage.")
FOLLOWED = "While a session follows a stage, when the session ends the stage, `work` shall not print the stage."
NEVER = "While a stage is `%s`, a session never follows the stage."
PAIR = ("requirement has trigger", "requirement has joint precondition", "requirement oblige act",
        "requirement forbid act")
CONTRADICTED = ["A session never follows a stage.", FOLLOWS,
                "While a session has a worktree, the session never follows a stage.",
                "While a session has no worktree, the session never follows a stage.",
                "A stage never covers a line."]
ROWS = [
    (("capability has requirement", "requirement use `always-never`"), lines(FOLLOWS, name="c1"), {"r1": "c1#r1"},
     ("requirement has translation",)),
    (("universal condition use `always-never`",), lines(PRINT, universal=[FOLLOWS]), {"u1": "U1"},
     ("universal condition has translation",)),
    (PAIR + ("requirement has precondition", "invariant rule out precondition",
             "no invariant rule out joint precondition"), lines(BOTH, FOLLOWED, NEVER % "done"), {}),
    (PAIR + ("this specification holds invariant", "no invariant rule out joint precondition"),
     lines(PRINT, FOLLOWED, NEVER % "open"), {}),
    (PAIR + ("invariant rule out joint precondition",), lines(PRINT, FOLLOWED, NEVER % "done"), {}),
    (("invariant contradict invariant", "invariant not contradict invariant"), lines(*CONTRADICTED),
     {"i%d" % n: "#r%d" % n for n in range(1, 6)}),
]
