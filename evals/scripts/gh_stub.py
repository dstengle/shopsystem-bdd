"""A stand-in for GitHub's `gh` in an attempt of an evaluation, which the shop runs as `$SHOPSYSTEM_WORK_GH`
(prepare.py copies it into the attempt's folder), so that no attempt reaches GitHub.

Each call is kept as a line of `gh-calls.jsonl` beside this file. `pr create` prints a pull request's URL, `pr list
--head <branch>` the open ones of that branch, `pr view` an open one; every other call prints nothing and exits 0, but
`api` and `issue`, which an attempt has no use for: they exit 1. Standard library only."""
import json
import sys
from pathlib import Path

CALLS = Path(__file__).resolve().with_name("gh-calls.jsonl")
URL = "https://github.com/example/notes-cli/pull/%d"


def head(argv):
    return argv[argv.index("--head") + 1] if "--head" in argv[:-1] else None


def main(argv):
    before = [json.loads(x) for x in CALLS.read_text().splitlines()] if CALLS.is_file() else []
    with CALLS.open("a") as out:
        out.write(json.dumps(argv) + "\n")
    made = [head(a) for a in before if a[:2] == ["pr", "create"]]
    if argv[:2] == ["pr", "create"]:
        print(URL % (len(made) + 1))
    elif argv[:2] == ["pr", "list"]:
        print(json.dumps([{"url": URL % k} for k, branch in enumerate(made, 1) if branch == head(argv)]))
    elif argv[:2] == ["pr", "view"]:
        print(json.dumps({"state": "OPEN", "mergeCommit": None}))
    elif argv[:1] in (["api"], ["issue"]):
        print("stand-in gh: not in an evaluation", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
