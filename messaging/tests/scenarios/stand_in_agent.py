"""A stand-in for the agent in the scenarios: no model, it answers the conversation given on stdin with a text that
names the last message written in it and how many lines it was given, so a test sees which message it answered.
When `$STAND_IN_GATE` names a file, it answers only once that file is there, so a test chooses when the answer
lands (as while the person reads another conversation). When `$STAND_IN_FAIL` is set, it fails: it exits 3 with no
answer. When `$STAND_IN_WHERE` names a file, it writes there the folder it was run in."""
import os
import pathlib
import sys
import time


def main():
    lines = [line for line in sys.stdin.read().splitlines() if line.strip()]
    if os.environ.get("STAND_IN_FAIL"):
        print("the stand-in agent fails as asked", file=sys.stderr)
        return 3
    if os.environ.get("STAND_IN_WHERE"):
        pathlib.Path(os.environ["STAND_IN_WHERE"]).write_text(str(pathlib.Path.cwd().resolve()) + "\n")
    gate = os.environ.get("STAND_IN_GATE")
    waited = 0.0
    while gate and not pathlib.Path(gate).exists() and waited < 30:
        time.sleep(0.02)
        waited += 0.02
    print("Stand-in answer to: %s (%d lines read)" % (lines[-1] if lines else "", len(lines)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
