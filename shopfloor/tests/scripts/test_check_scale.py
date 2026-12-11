"""grammar/check.lp at scale (b119): this repository's facts copied four times over, each copy with its own ids, codes
and command strings (every quoted constant and requested operation renamed; events, kinds and the domain shared, as a growing spec shares
them), ground and solved within a time limit, and grounding near-linear in the lines. A join on a vocabulary word that
thousands of lines share (check.lp's header rule) passes at today's size and grows with the square of the lines: at
four copies the old encoding grounded 12 times the rules of one copy, the rewrite 5 times."""
import pathlib
import re
import sys
import time

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
import toolchain

COPIES = 4
QUOTED = re.compile(r'"((?:[^"\\]|\\.)*)"')
REQUESTED = re.compile(r"\breq\((e_\w+)")     # a request's operation: the command string of a run before 0.38.0


@pytest.fixture(scope="module")
def context():
    toolchain.require()
    import spec_context
    ctx = spec_context.load(ROOT)
    return ctx.domain, [f for s in ctx.statements for f in ctx.facts[s.id]]


def copies(facts, k):
    """k copies of the facts, the i-th with every quoted constant (an id, a code) and every requested operation (the
    domain contract's command, 0.38.0) given the suffix ~i (_c<i> on an operation, an atom)."""
    def one(f, i):
        f = QUOTED.sub(lambda m: '"%s~%d"' % (m.group(1), i), f)
        return REQUESTED.sub(lambda m: "req(%s_c%d" % (m.group(1), i), f)
    return [one(f, i) if i else f for i in range(k) for f in facts]


def ground(domain, facts):
    """(the rules grounded, the seconds to ground and solve) of check.lp over the facts, as `model logic` solves."""
    import clingo
    import spec_solve
    began = time.process_time()     # this process grounds and solves: CPU time, so a loaded machine does not count
    ctl = clingo.Control(["--warn=none", "--stats"])
    ctl.add("base", [], "\n".join(domain + facts + [spec_solve.CHECK.read_text()]))
    ctl.ground([("base", [])])
    _, done, sat = spec_solve._solve(ctl, spec_solve.LIMIT)
    assert done and sat
    return ctl.statistics["problem"]["lp"]["rules"], time.process_time() - began


@pytest.mark.live_logic
def test_a_four_times_scaled_spec_grounds_near_linear_and_in_time(context, record_property):
    domain, facts = context
    one, before = ground(domain, facts)     # one copy, timed on both sides of the four copies
    four, took = ground(domain, copies(facts, COPIES))
    _, after = ground(domain, facts)
    # the solve times are reported, never asserted: on a loaded machine their ratio is noise (i1265 runs 3 and 4), and
    # the limit spec_solve solves within (done above) already bounds them; CPU seconds grow faster than the rules
    # (solving): 5.8 times the rules took 10 to 12 times one copy (0.49.0), b1054 keeps the question why
    record_property("seconds", {"one before": before, "four": took, "one after": after})
    print("check.lp CPU seconds: one copy %.2f / %.2f, %d copies %.2f" % (before, after, COPIES, took))
    assert four < 2 * COPIES * one, (one, four)     # a square would be 16 times
