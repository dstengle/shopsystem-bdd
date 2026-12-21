"""This context's test suite run on its requirement groups upgrade (i1775): whether the scenario handlers still find
each scenario's group once the 0.86.0 step writes every group as its requirement.

Run in shopfloor/:

    python3 release/upgraded_suite.py [--at-most <n>]

It makes a detached git worktree of HEAD in a temporary folder, runs `shop migrate upgrade` and `shop features
generate` in its context folder, writes again the catalogues current only once the spec is upgraded (`shop spec rules
--write`, `shop spec constructs --write`, as the upgrade's commit does, each command it ran named), runs `python3 -m pytest -q -n auto -p no:cacheprovider` there, removes the worktree
and exits with pytest's status (1 when the upgrade or the generation fails, naming it). With `--at-most <n>` it exits
0 when the suite fails in at most n tests, printing each failure, and 1 when more fail. Only committed work is run.
This is the shop's own release tooling, kept outside plugin/ so it is never published."""
import argparse
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parents[1]
# the upgrade, then what its commit writes again: the features, and the rule and construct catalogues, which are
# current only on the upgraded spec (i1776)
STEPS = (("migrate", "upgrade"), ("features", "generate"), ("spec", "rules", "--write"),
         ("spec", "constructs", "--write"))


def git(*args, cwd=HERE):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def step(folder, *args):
    """A `shop` command run in the upgraded context folder; its failure is named and returned."""
    done = subprocess.run([sys.executable, "plugin/scripts/shop", *args], cwd=folder, capture_output=True, text=True)
    print(done.stdout, end="")
    if done.returncode != 0:
        print("upgraded_suite: shop %s failed:\n%s" % (" ".join(args), done.stderr), file=sys.stderr)
    return done.returncode


def suite(folder, at_most):
    """The suite run in the upgraded folder: with `at_most`, 0 when it fails in at most that many tests, each failure
    printed; without it, pytest's own status."""
    done = subprocess.run([sys.executable, "-m", "pytest", "-q", "-n", "auto", "-p", "no:cacheprovider", "-rfE"],
                          cwd=folder, capture_output=True, text=True)
    print(done.stdout, end="")
    print(done.stderr, end="", file=sys.stderr)
    if at_most is None or done.returncode not in (0, 1):
        return done.returncode
    failures = [line for line in done.stdout.splitlines() if line.startswith(("FAILED ", "ERROR "))]
    print("upgraded_suite: %d failed, at most %d allowed" % (len(failures), at_most))
    for line in failures:
        print("  " + line)
    return 0 if len(failures) <= at_most else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="This context's suite run on its requirement groups upgrade.")
    parser.add_argument("--at-most", type=int, default=None,
                        help="exit 0 when the upgraded suite fails in at most this many tests")
    args = parser.parse_args(argv)
    prefix = git("rev-parse", "--show-prefix")
    with tempfile.TemporaryDirectory(prefix="upgraded-suite-") as scratch:
        tree = pathlib.Path(scratch) / "tree"
        git("worktree", "add", "-q", "--detach", str(tree), "HEAD")
        try:
            folder = tree / prefix
            if any(step(folder, *args) for args in STEPS):
                return 1
            print("upgraded_suite: ran %s" % "; ".join("shop " + " ".join(args) for args in STEPS))
            return suite(folder, args.at_most)
        finally:
            git("worktree", "remove", "--force", str(tree))


if __name__ == "__main__":
    sys.exit(main())
