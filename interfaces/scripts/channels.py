#!/usr/bin/env python3
"""channels: the CLI adapter of the channels service (spec/adapters/cli.toml). `channels check rules --channel <name>` runs
the standing rules of the channel's registry on each of its pages as a browser draws them (rules_command). `channels
check flows --channel <name>` searches the pages and steps of each flow of the channel, with no browser (flows_command).
Each exits 0 when the check passes, 1 with each fault on stdout when it fails, and 2 with why on stderr when nothing is
checked."""
import argparse
import sys
from pathlib import Path

import flows_command
import rules_command
from axe_checker import AxeChecker

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None, checker=None):
    parser = argparse.ArgumentParser(prog="channels", description=__doc__)
    parser.add_argument("--root", default=ROOT,
                        help="the context folder that keeps the channels, their registries and the surfaces (default: "
                             "this one)")
    sub = parser.add_subparsers(dest="command", required=True)
    checking = sub.add_parser("check", help="check every page of a channel against its standing rules, with `rules`, or "
                                            "the channel's flows, with `flows`")
    of = checking.add_subparsers(dest="of", required=True)
    ruling = of.add_parser("rules", help="check each page of a channel, at the address the channel gives for it, against "
                                         "the standing rules of its registry")
    ruling.add_argument("--channel", required=True, metavar="NAME")
    flowing = of.add_parser("flows", help="check that each page of each flow of a channel is reached, that none is a dead "
                                          "end, and that each step is one its pages have")
    flowing.add_argument("--channel", required=True, metavar="NAME")
    args = parser.parse_args(argv)
    if args.of == "flows":
        return flows_command.check(args.root, args.channel)
    return rules_command.check(args.root, args.channel, checker or AxeChecker())


if __name__ == "__main__":
    sys.exit(main())
