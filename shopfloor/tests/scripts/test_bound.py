"""The suite fails when a scenario of a script capability bound by pytest-bdd has no test, or two
(design-decision/plugin-scenarios-run-as-pytest-bdd)."""

import pathlib
import sys
import unittest

import pytest
import shop_run
from plumbing import layout, plugin_home

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = plugin_home.script("features")

# The feature files whose scenarios tests/scenarios/ binds.
BOUND_BY_PYTEST_BDD = [
    "features/batches.feature",
    "features/checking.feature",
    "features/code-analysis.feature",
    "features/consistency.feature",
    "features/context-requests.feature",
    "features/decisions.feature",
    "features/directives.feature",
    "features/drafting.feature",
    "features/feature-reading.feature",
    "features/items.feature",
    "features/measurement.feature",
    "features/quotes.feature",
    "features/records.feature",
    "features/request-watch.feature",
    "features/reviews.feature",
    "features/scenarios.feature",
    "features/toolchain.feature",
    "features/upgrades.feature",
]


LAID = layout.located(ROOT)
# Every feature file the folder holds, in shares of about the same number of steps, each audited by a test of its own,
# so that xdist spreads the one long audit over its workers (i1735). A file added later falls in a share by itself.
SHARES = 6


def shares(files, count):
    """`files` in `count` lists, the longest file first, each into the list that is the shortest so far."""
    out = [[0, []] for _ in range(count)]
    for path in sorted(files, key=lambda p: (-p.stat().st_size, p.name)):
        least = min(out, key=lambda share: share[0])
        least[0] += path.stat().st_size
        least[1].append(path)
    return [names for _, names in out]


def features():
    return sorted(LAID.features.glob("*.feature"))


@pytest.mark.parametrize("share", range(SHARES))
def test_every_step_of_a_generated_feature_has_one_handler(share):
    """A generated feature's steps are bound by the vocabulary (design §14.3): `features vocab --check` replaces the
    file list above as each capability is converted."""
    sys.path.insert(0, str(LAID.tests))
    import toolchain
    toolchain.require()
    names = [LAID.relative(path) for path in shares(features(), SHARES)[share]]
    assert names, "a share of no feature file would audit every one of them"
    done = shop_run.run(SCRIPT, "vocab", "--check", "--tests", LAID.relative(LAID.scenarios), *names,
                        cwd=ROOT)
    assert done.returncode == 0, done.stdout + done.stderr


def test_the_shares_hold_every_feature_file_once():
    assert sorted(path for share in shares(features(), SHARES) for path in share) == features()


class BoundTest(unittest.TestCase):
    def test_every_scenario_has_exactly_one_test(self):
        done = shop_run.run(SCRIPT, "--dir", "features", "bindings", "--tests", "tests", "--unbound",
                            *BOUND_BY_PYTEST_BDD, cwd=ROOT)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


if __name__ == "__main__":
    unittest.main()
