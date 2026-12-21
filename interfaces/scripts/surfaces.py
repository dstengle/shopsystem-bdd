#!/usr/bin/env python3
"""surfaces: the CLI adapter of the surfaces service (spec/adapters/cli.toml). `surfaces check --surface <name>` checks
the surface kept as `surfaces/<name>.toml` against the domain model of its bounded context. It exits 0 when the surface
passes, 1 with each fault on stdout when it fails, and 2 with why on stderr when it is not checked."""
import argparse
import sys
from pathlib import Path

import surface_check
import surface_file
from domain_models import Unreadable
from shop_models import ShopModels

ROOT = Path(__file__).resolve().parents[1]


def check(root, name, models):
    try:
        surface = surface_file.read(root, name)
        faults = surface_check.faults(surface, models.read(surface.context))
    except surface_file.NoSurface:
        return refuse("the surface `%s` does not exist" % name)
    except surface_file.Malformed as error:
        return refuse("the surface `%s` is not of the surface form: %s" % (name, error))
    except Unreadable as error:
        return refuse("the domain model of the bounded context `%s` cannot be read: %s" % (surface.context, error))
    if not faults:
        print("the surface `%s` passes" % name)
        return 0
    print("the surface `%s` fails:" % name)
    for fault in faults:
        print("- " + fault)
    return 1


def refuse(why):
    print("surfaces check: " + why, file=sys.stderr)
    return 2


def main(argv=None):
    parser = argparse.ArgumentParser(prog="surfaces", description=__doc__)
    parser.add_argument("--root", default=ROOT, help="the context folder that keeps the surfaces (default: this one)")
    sub = parser.add_subparsers(dest="command", required=True)
    checking = sub.add_parser("check", help="check a surface against the domain model of its bounded context")
    checking.add_argument("--surface", required=True, metavar="NAME")
    args = parser.parse_args(argv)
    return check(args.root, args.surface, ShopModels(args.root))


if __name__ == "__main__":
    sys.exit(main())
