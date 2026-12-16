"""A stand-in for the agent in the scenarios: no model, it answers the conversation given on stdin with a text that
names the last message written in it and how many lines it was given, so a test sees which message it answered."""
import sys


def main():
    lines = [line for line in sys.stdin.read().splitlines() if line.strip()]
    print("Stand-in answer to: %s (%d lines read)" % (lines[-1] if lines else "", len(lines)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
