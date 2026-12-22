"""`shop work show <artifact name>` and `shop work listing <quotes|handoffs|records|shop>` (capability pages, i1865), which
print in the terminal what the pages open in the browser, by the same names (`Shop.find`, spec_pages). `show` gives the
whole text of an artifact, or what `view` prints of one that has a view of its own (an item, a request, a quote, a
directive); `listing` a line for each artifact of its kind, the newest first: its name, its date and its first words, or
with `--search` for those alone that the search phrase matches; `listing shop` one for each artifact of the shop, of
whatever kind (spec_page_shop_listing, i1867). Either is given in parts when it is too long for one
answer (spec_text_parts), `--part` naming one; with `--json` the part is the content, but for a view, whose fields
are given when no part is asked for, the long ones cut and a notice saying so where they pass the limit (i1892)."""
import argparse
import contextlib
import io
import json
import re
import shlex
import sys

import spec_text_parts
from plumbing import shop_files
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused

LISTINGS = ("quotes", "handoffs", "records", "shop")


def given(args, text, *words):
    """The response that gives the part asked for of `text`, what `shop work <words>` answers. A part named is the same
    one with `--json` and without, as the command that gives the next names it alone."""
    command = shlex.join(["shop", "work", *words])
    part = spec_text_parts.answer(text, command, args.part, in_json=args.json or args.part is not None)
    if not args.json:
        sys.stdout.write(part.shown())
    return Response("returned", part.as_dict())


def fields(args, view):
    """The fields `view(args)` prints as JSON, within the answer limit; its exit when it is refused."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = view(args)
    if code:
        sys.stdout.write(out.getvalue())
        return code
    command = shlex.join(["shop", "work", "show", *([args.target] if args.target else [])])
    return spec_text_parts.shortened(json.loads(out.getvalue()), command)


def show(args, view=None):
    """The text of the artifact `args.target` names, or what `view(args)` prints; its exit when it is refused."""
    if view and args.json and args.part is None:
        return fields(args, view)
    if view:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = view(argparse.Namespace(**{**vars(args), "json": False}))
        if code:
            return code
        text = out.getvalue()
    else:
        import spec_pages
        found = spec_pages.Shop(args.root).find(args.target)
        if found is None:
            raise Refused("{names} is the name of nothing that work show shows", reason="no artifact of that name",
                          names=["text:%s" % args.target])
        text = found.text
    return given(args, text, "show", *([args.target] if args.target else []))


def names(shop, listing):
    """The artifact name of each artifact of the listing."""
    if listing == "records":
        import spec_record_files
        return list(spec_record_files.files(shop))
    folder = getattr(shop.layout, listing)
    return ["%s-%s" % (listing[:-1], path.stem) for path in folder.glob("*.md") if re.fullmatch(r"[1-9]\d*", path.stem)]


def opening(artifact):
    """The first words of an artifact: its title, or of one whose title is its name those its text begins with."""
    from spec_pages import WORDS
    if artifact.title != artifact.name:
        return artifact.title
    body = shop_files.frontmatter(artifact.text)[1]
    said = " ".join(" ".join(line for line in body.splitlines() if not line.startswith("#")).split())
    return said if len(said) <= WORDS else said[:WORDS].rstrip() + "…"


def entries(shop, listing, phrase=None):
    """The line of each artifact of the listing, the newest first, of those that `phrase` matches when it is given."""
    from spec_page_names import order
    from spec_page_search_words import holding, words_of
    holds, found = holding(words_of(phrase or "")), []
    for name in names(shop, listing):
        artifact = shop.readable(name)
        if artifact is None:        # said, as a listing that left it out would hide it
            found.append(("", [name], "%s  -  (its file cannot be read)" % name))
        elif holds(f"{artifact.name}\n{artifact.title}\n{artifact.text}"):
            date = str(artifact.fields.get("date") or (name[:10] if listing == "records" else "-"))
            found.append((date, order(artifact, (artifact.kind,))[1],
                          "%s  %s  %s" % (name, date, opening(artifact))))
    return [line for _, _, line in sorted(found, key=lambda entry: entry[:2], reverse=True)]


def cmd_listing(args):
    if args.listing not in LISTINGS:
        raise Refused("there is no listing {names}: give one of %s" % ", ".join(LISTINGS), reason="no such listing",
                      names=["artifact listing:%s" % args.listing])
    import spec_pages
    shop = spec_pages.Shop(args.root)
    if args.listing == "shop":
        import spec_page_shop_listing
        lines = spec_page_shop_listing.entries(shop, args.search)
    else:
        lines = entries(shop, args.listing, args.search)
    searched = [] if args.search is None else ["--search", args.search]
    return given(args, "".join(line + "\n" for line in lines), "listing", args.listing, *searched)


def add_part(parser):
    parser.add_argument("--part", type=int, metavar="N",
                        help="the part to give of an answer of more than %d characters, which is given in parts "
                             "(default: the first, with the command that gives the next)" % spec_text_parts.LIMIT)


def add_parser(sub):
    p = sub.add_parser("listing", help="the quotes, the handoffs or the records of the shop, the newest first, each with "
                                       "its name, its date and its first words; or the whole shop, each artifact with "
                                       "its name, its kind and its title, searched with --search, the best match first")
    p.add_argument("listing", help="what to list: %s" % ", ".join(LISTINGS))
    p.add_argument("--search", metavar="PHRASE", help="list only those whose name, title and text hold these words")
    add_part(p)


COMMANDS = {"listing": cmd_listing}
