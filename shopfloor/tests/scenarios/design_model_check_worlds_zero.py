"""design-model-check's worlds of a count of zero and of one (consistency r53-r55, b192), rows design_model_check_worlds'
TABLE takes first: r1 obliges printing a stage and r2, on the same trigger, prints fewer than one stage (a zero count:
an L1); r1 may print at most two stages, a count with no zero count, and r2 forbids printing a stage (an L7); r1
prints one stage, read as exactly one, and r2 at least two, a count that contradicts it (an L1). Each world is
codified2_world's, its r1 and r2 the lines here."""
import sys

H = sys.modules["shop_design_model_check_handlers"]     # loaded by design_model_check_worlds before this module
C2 = sys.modules["shop_codified2_world"]


def line(*texts):
    return lambda step: C2.context(step.repo, H.PATH, list(texts))


RUN = "When the person runs `work start`, `work` "
ROWS = [
    (("requirement has trigger", "requirement oblige act", "requirement has zero count"),
     line(RUN + "shall print a stage.", RUN + "shall print fewer than one stage."), {}),
    (("requirement permit act", "requirement use `count`", "requirement has no zero count", "requirement forbid act"),
     line(RUN + "may print at most two stages.", RUN + "shall not print a stage."), {}),
    (("capability has requirement", "requirement use `one`", "count contradict count", "capability holds count"),
     line(RUN + "shall print one stage.", RUN + "shall print at least two stages."), {}),
]
