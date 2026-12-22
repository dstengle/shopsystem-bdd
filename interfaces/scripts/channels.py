#!/usr/bin/env python3
"""channels: the CLI adapter of the channels service (spec/adapters/cli.toml). `channels check --channel <name> --page
<name> --address <url> --kind <kind>` has the page served at the address drawn by a browser and checks the drawing
against what the surface in each of its places shows and offers in its states of the kind; a surface with none that
applies is a fault. It exits 0 when the page passes, 1 with each fault on stdout when it fails, and 2 with why on stderr
when it is not checked. `channels check rules --channel <name>` runs the standing rules of the channel's registry on each
of its pages, with the same exits (rules_command). `channels check flows --channel <name>` searches the pages and steps
of each flow of the channel, with no browser and the same exits (flows_command)."""
import argparse
import sys
from pathlib import Path

import channel_check
import channel_file
import flows_command
import rules_command
import surface_file
from axe_checker import AxeChecker
from chromium_drawings import ChromiumDrawings
from drawings import NoBrowser, NotLoaded, NotReachable

ROOT = Path(__file__).resolve().parents[1]


def check(root, asked, drawings):
    try:
        channel = channel_file.read(root, asked.channel)
    except channel_file.NoChannel:
        return refuse("the channel `%s` does not exist, nor its page `%s`" % (asked.channel, asked.page))
    except channel_file.Malformed as error:
        return refuse("the channel `%s` is not of the channel form: %s" % (asked.channel, error))
    if asked.page not in channel.pages:
        return refuse("the page `%s` of the channel `%s` does not exist" % (asked.page, asked.channel))
    places = channel.pages[asked.page]
    try:
        surfaces = {place.surface: surface_file.read(root, place.surface) for place in places}
        drawing = drawings.draw(asked.address)
    except surface_file.NoSurface as error:
        return refuse("the surface `%s` of the page `%s` does not exist" % (error, asked.page))
    except surface_file.Malformed as error:
        return refuse("a surface of the page `%s` is not of the surface form: %s" % (asked.page, error))
    except NoBrowser as error:
        return refuse("there is no browser `%s`, which the package `%s` installs (requirements.txt says how): %s"
                      % (error.browser, error.package, error))
    except NotReachable as error:
        return refuse("the address `%s` does not answer: %s" % (asked.address, error))
    except NotLoaded as error:
        return refuse("the address `%s` answers, and its page does not finish loading: %s" % (asked.address, error))
    faults = channel_check.faults(places, surfaces, drawing, asked.kind)
    if not faults:
        print("the page `%s` passes" % asked.page)
        return 0
    print("the page `%s` fails:" % asked.page)
    for fault in faults:
        print("- " + fault)
    return 1


def refuse(why):
    print("channels check: " + why, file=sys.stderr)
    return 2


def main(argv=None, drawings=None, checker=None):
    parser = argparse.ArgumentParser(prog="channels", description=__doc__)
    parser.add_argument("--root", default=ROOT,
                        help="the context folder that keeps the channels, their registries and the surfaces (default: "
                             "this one)")
    sub = parser.add_subparsers(dest="command", required=True)
    checking = sub.add_parser("check", help="check a page as a browser draws it against the surfaces in its places, or, "
                                            "with `rules`, every page against the channel's standing rules, or, with "
                                            "`flows`, the channel's flows")
    # Each of these is needed, and is held below: argparse would ask for them before `rules` and `flows` too.
    needed = [checking.add_argument("--channel", metavar="NAME"),
              checking.add_argument("--page", metavar="NAME"),
              checking.add_argument("--address", metavar="URL", help="where the page is served"),
              checking.add_argument("--kind", choices=surface_file.KINDS,
                                    help="the kind of surface state the page is in")]
    of = checking.add_subparsers(dest="of", metavar="{rules,flows}")
    ruling = of.add_parser("rules", help="check each page of a channel, at the address the channel gives for it, against "
                                         "the standing rules of its registry")
    ruling.add_argument("--channel", required=True, metavar="NAME")
    flowing = of.add_parser("flows", help="check that each page of each flow of a channel is reached, that none is a dead "
                                          "end, and that each step is one its pages have")
    flowing.add_argument("--channel", required=True, metavar="NAME")
    args = parser.parse_args(argv)
    if args.of == "flows":
        return flows_command.check(args.root, args.channel)
    if args.of == "rules":
        return rules_command.check(args.root, args.channel, checker or AxeChecker())
    missing = [action.option_strings[0] for action in needed if getattr(args, action.dest) is None]
    if missing:
        checking.error("the following arguments are required: " + ", ".join(missing))
    return check(args.root, args, drawings or ChromiumDrawings())


if __name__ == "__main__":
    sys.exit(main())
