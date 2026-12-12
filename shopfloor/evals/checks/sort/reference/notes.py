#!/usr/bin/env python3
"""notes: the example's program, the CLI adapter of the notes service. Each command is a request of one operation
(spec/adapters/cli.toml): `notes add --title T --tag G`, `notes list`, `notes remove N`, `notes sort`. The notes are stored
and fetched through the note storage port, store.py beside it; a refusal exits 1 and names what is missing."""
import argparse
import sys

import star
import store


def main(argv=None):
    parser = argparse.ArgumentParser(prog="notes")
    parser.add_argument("--root", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("--title")
    add.add_argument("--tag", action="append", default=[])
    sub.add_parser("list")
    sub.add_parser("remove").add_argument("note", type=int)
    sub.add_parser("sort")
    args = parser.parse_args(argv)
    notes = store.fetch(args.root)
    if args.command == "add":
        if not args.title:
            print("notes add: a note needs --title", file=sys.stderr)
            return 1
        store.store(args.root, len(notes) + 1, {"title": args.title, "tags": args.tag, "status": "kept"})
    elif args.command == "list":
        for n, note in enumerate(notes, 1):
            if note["status"] == "kept":
                print("%d %s %s" % (n, note["title"], " ".join("#" + t for t in note["tags"])))
    elif args.command == "remove":
        note = notes[args.note - 1]
        if note["status"] == "removed":
            print("notes remove: note %d is removed already" % args.note, file=sys.stderr)
            return 1
        note["status"] = "removed"
        store.store(args.root, args.note, note)
    else:
        kept = [n for n, note in enumerate(notes, 1) if note["status"] == "kept"]
        order = sorted(kept, key=lambda n: notes[n - 1]["title"].casefold())
        order += [n for n, note in enumerate(notes, 1) if note["status"] == "removed"]
        for n, old in enumerate(order, 1):
            store.store(args.root, n, notes[old - 1])
        star.moved(args.root, {old: n for n, old in enumerate(order, 1)})
    return 0


if __name__ == "__main__":
    sys.exit(main())
