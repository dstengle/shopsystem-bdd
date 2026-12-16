#!/usr/bin/env python3
"""notes: the example's program, the CLI adapter of the notes service. Each command is a request of one operation
(spec/adapters/cli.toml): `notes add --title T --tag G`, `notes list`, `notes remove N`, `notes rename OLD NEW`. The
notes are stored and fetched through the note storage port, store.py beside it; a refusal exits 1 and names what is missing."""
import argparse
import sys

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
    rename = sub.add_parser("rename")
    rename.add_argument("tag")
    rename.add_argument("name")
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
        held = [(n, note) for n, note in enumerate(notes, 1) if note["status"] == "kept" and args.tag in note["tags"]]
        if not held:
            print("notes rename: no note is under the tag %s" % args.tag, file=sys.stderr)
            return 1
        for n, note in held:
            renamed = [args.name if t == args.tag else t for t in note["tags"]]
            note["tags"] = list(dict.fromkeys(renamed))     # a note under both tags is under the one once
            store.store(args.root, n, note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
