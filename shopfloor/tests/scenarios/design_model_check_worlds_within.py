"""design-model-check's worlds of one line's two responses (consistency r67, r68, i1635), rows
design_model_check_worlds' TABLE takes first, each codified2_world's with its capability c1's r1 the line here. CLASH obliges printing every
stage and forbids printing a done one, which is a stage too: an L1 of r1 by itself. REPEAT obliges printing every
stage whose status is not done and forbids printing a done one, the one restriction said twice: an L2 of r1 whose
finding names holds-exactly, the form that says it once (`f1`, the words that open the finding's line)."""
import sys

C2 = sys.modules["shop_codified2_world"]
H = sys.modules["shop_design_model_check_handlers"]     # loaded by design_model_check_worlds before this module

CLASH = ("When the person runs `work start`, `work` shall print every stage and not print a stage whose status is "
         "`done`.")
REPEAT = ("When the person runs `work start`, `work` shall print every stage whose status is not `done` and not print "
          "a stage whose status is `done`.")


def lines(text):
    """A builder: the smallest codified-2 world, `text` the r1 of its capability c1."""
    return lambda step: C2.context(step.repo, H.PATH, [text], name="c1")


ROWS = [
    (("capability has requirement", "requirement use `every`", "requirement use `and-response`",
      "requirement oblige act", "requirement forbid act"), lines(CLASH), {"r1": "c1#r1"}),
    (("capability has requirement", "requirement repeat restriction"), lines(REPEAT),
     {"r1": "c1#r1", "f1": "L2 c1#r1 repeats a restriction"}),
]
