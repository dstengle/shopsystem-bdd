"""design-model-check's worlds of a line that relates a thing to itself or compares a value with itself (consistency r70,
r71, i1810), rows design_model_check_worlds' TABLE takes first, each codified2_world's with its capability c1's r1 the
line here and the verbs of TERMS in its glossary. Each line says three such clauses (s1, s2, s3), which `spec logic`
names by their words, and one of two things (s4), which it does not name."""
import sys

from plumbing import layout

C2 = sys.modules["shop_codified2_world"]
H = sys.modules["shop_design_model_check_handlers"]     # loaded by design_model_check_worlds before this module

TERMS = ("- **precede** (verb, state): a stage comes before a stage. Frame: stage precedes stage.\n"
         "- **block** (verb, state): a stage holds a stage back. Frame: stage blocks stage.\n"
         "- **mirror** (verb, state): a stage has the work of a stage. Frame: stage mirrors stage.\n")
RELATIONS = {"s1": "a stage precedes the stage", "s2": "the stage blocks the stage",
             "s3": "the stage does not mirror the stage", "s4": "a session follows the stage"}
COMPARISONS = {"s1": "the status of a stage is the same as the status of the stage",
               "s2": "the priority of the stage is not after the priority of the stage",
               "s3": "the tier of the stage is the same as the tier of the stage",
               "s4": "the version of a file is after the version of another file"}


def line(clauses):
    """A builder: the smallest codified-2 world, the r1 of its capability c1 the `clauses` in its While part."""
    def build(step):
        C2.context(step.repo, H.PATH, ["While %s, when the person runs `work start`, `work` shall print the stage."
                                       % " and ".join(clauses.values())], name="c1")
        index = layout.located(step.repo).index
        index.write_text(index.read_text() + TERMS)
    return build


ROWS = [(("capability has requirement", "requirement has %s" % kind), line(clauses), {"r1": "c1#r1", **clauses},
         ("requirement not has %s" % kind,))
        for kind, clauses in (("self-relation", RELATIONS), ("self-comparison", COMPARISONS))]
