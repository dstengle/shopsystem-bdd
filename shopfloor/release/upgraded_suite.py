"""This context's test suite run on its requirement groups upgrade (i1775): whether the scenario handlers still find
each scenario's group once the 0.86.0 step writes every group as its requirement.

Run in shopfloor/:

    python3 release/upgraded_suite.py

It makes a detached git worktree of HEAD in a temporary folder, runs `shop migrate upgrade` and `shop features
generate` in its context folder, runs `python3 -m pytest -q -n auto -p no:cacheprovider` there, removes the worktree
and exits with pytest's status (1 when the upgrade or the generation fails, naming it). Only committed work is run.
This is the shop's own release tooling, kept outside plugin/ so it is never published."""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parents[1]


def git(*args, cwd=HERE):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def step(folder, *args):
    """A `shop` command run in the upgraded context folder; its failure is named and returned."""
    done = subprocess.run([sys.executable, "plugin/scripts/shop", *args], cwd=folder, capture_output=True, text=True)
    print(done.stdout, end="")
    if done.returncode != 0:
        print("upgraded_suite: shop %s failed:\n%s" % (" ".join(args), done.stderr), file=sys.stderr)
    return done.returncode


def main():
    prefix = git("rev-parse", "--show-prefix")
    with tempfile.TemporaryDirectory(prefix="upgraded-suite-") as scratch:
        tree = pathlib.Path(scratch) / "tree"
        git("worktree", "add", "-q", "--detach", str(tree), "HEAD")
        try:
            folder = tree / prefix
            if step(folder, "migrate", "upgrade") or step(folder, "features", "generate"):
                return 1
            return subprocess.run([sys.executable, "-m", "pytest", "-q", "-n", "auto", "-p", "no:cacheprovider"],
                                  cwd=folder).returncode
        finally:
            git("worktree", "remove", "--force", str(tree))


if __name__ == "__main__":
    sys.exit(main())
