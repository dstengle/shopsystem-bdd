"""`shop spec read capability`, `module`, `terms`, `adapter-contract`, `product`, `settings` and `index` (capability
specification-reading, i1866), each writing nothing: a file of the specification whole as it is written, or the part of
it asked for, as it is written too. A capability by a section or by the words of a search phrase, which give each
requirement that holds them all, matched as the search of the pages matches them (spec_page_search_words); a module by
a section or by an element (spec_reading_model), and its terms, the entries of its vocabulary; an adapter contract by
one of its tables, those under it with it. What does not exist, or is not in the file, is refused by its name.
decision_read gives `shop spec read` these forms beside its own."""
import re
import tomllib
from pathlib import Path

import spec_modules
import spec_page_search_words
import spec_reading_model
from plumbing import layout, shop_files
from plumbing.domain_envelope import Response
from plumbing.frontmatter import frontmatter, module_of
from plumbing.shop_refused import Refused

HEADING = re.compile(r"### \[(\w+)\] (.*)")


def refused(kind, name, why):
    """The refusal that names the thing `name` of `kind`; `why` holds `{names}` where its name goes."""
    return Refused(why, reason="no such %s" % kind, names=["%s:%s" % (kind, name)])


def named(root, kind, paths, name):
    """The text of the file of `paths` whose name is `name`, its extension left out."""
    path = {path.stem: path for path in paths}.get(name)
    if path is None:
        raise refused(kind, name, "the %s {names} does not exist" % kind)
    return shop_files.read(path, root)


def whole(root, kind, path):
    """The text of the one file of its kind a context has, refused naming its path."""
    if not path.is_file():
        raise refused(kind, layout.located(root).relative(path), "the %s {names} does not exist" % kind)
    return shop_files.read(path, root)


def capability(root, name):
    return named(root, "capability", layout.located(root).capabilities.glob("*.md"), name)


def module(root, name):
    return named(root, "module", spec_modules.files(root), name)


def unfenced(text):
    """(line, whether it is in a fenced block, its fences with it) of each line."""
    fenced = False
    for line in text.splitlines():
        fence = line.startswith("```")
        yield line, fenced or fence
        fenced ^= fence


def section(text, name):
    """The part of a file's text under the `## ` heading `name`, its heading with it, or None. The heading is found in
    capitals or not, and by what it says before a comma (`Implementation` of `Implementation, may change`). A module's
    model block is in no section: what it holds is read by element."""
    out, inside, model = [], False, False
    sought = name.removeprefix("## ").strip().casefold()
    for line, fenced in unfenced(text):
        if line.startswith("## ") and not fenced:
            said = line[3:].strip().casefold()
            inside = sought in (said, said.split(",")[0])
        if line.strip() == spec_reading_model.FENCE:
            model = True
        if inside and not model:
            out.append(line)
        if model and line.strip() == "```":
            model = False
    return "\n".join(out).rstrip() + "\n" if out else None


def one_section(text, kind, name, asked):
    found = section(text, asked)
    if found is None:
        raise refused("section", asked, "the %s %s has no section {names}" % (kind, name))
    return found


def requirements(text, phrase):
    """[{id, title, text}] of each requirement of a capability's text that holds every word of `phrase`, in its id, its
    title, its line or its given block; none of a phrase with no word."""
    words, blocks = spec_page_search_words.words_of(phrase), []
    for line, fenced in unfenced(section(text, "Behaviour") or ""):
        if line.startswith("### ") and not fenced:
            blocks.append([line])
        elif blocks:
            blocks[-1].append(line)
    holds, out = spec_page_search_words.holding(words), []
    for block in blocks:
        head, said = HEADING.match(block[0]), "\n".join(block).rstrip() + "\n"
        if head and words and holds(said):
            out.append({"id": head.group(1), "title": head.group(2).strip(), "text": said})
    return out


def terms(root, name):
    """[{term, text}] of each entry of the vocabulary of the module `name`, whole."""
    module(root, name)
    out = []
    for path in sorted(layout.located(root).vocabulary.glob("*.md")):
        head, body = frontmatter(shop_files.read(path, root))
        if (module_of(head) or path.stem) != name:
            continue
        entry = None
        for line in body.splitlines():
            found = re.match(r"- \*\*(.+?)\*\*", line)
            if found:
                entry = {"term": found.group(1), "text": line + "\n"}
                out.append(entry)
            elif entry and line[:1].isspace() and line.strip():
                entry["text"] += line + "\n"
            else:
                entry = None
    return out


def table_path(line):
    """The keys of the table a line of TOML opens (`[operations."notes.add"]`), or None of another line."""
    if not line.lstrip().startswith("["):
        return None
    try:
        data = tomllib.loads(line)
    except tomllib.TOMLDecodeError:
        return None
    keys = []
    while data:
        [(key, data)] = data.items()     # a line opens one table
        data = data[0] if isinstance(data, list) else data      # `[[...]]` opens one of an array of tables
        keys.append(key)
    return tuple(keys)


def table(text, name):
    """The part of an adapter contract's text that is its table `name`, its keys joined by dots, quoted or not
    (`operations.notes.add`), with the tables under it; None when it has none."""
    try:
        held = tomllib.loads(text)
    except tomllib.TOMLDecodeError as why:
        raise Refused("the adapter contract is not TOML, so no table of it is read: %s" % why) from None

    def opens(line):        # a row of an array, a list of its own, reads as a table's line too: no table has its name
        found = held
        for key in table_path(line) or (None,):
            found = found[0] if isinstance(found, list) and found else found
            found = found.get(key) if isinstance(found, dict) else None
        return found is not None
    sought = ".".join(table_path("[%s]" % name) or (name,))
    out, inside = [], False
    for head, lines in spec_reading_model.parts(text.splitlines(), opens):
        path = table_path(head) if head else ()
        inside = any(".".join(path[:n]) == sought for n in range(1, len(path) + 1))
        out += lines if inside else []
    return "\n".join(out).strip("\n") + "\n" if out else None


def cmd_capability(root, args):
    text = capability(root, args.capability)
    if args.words is not None:
        found = requirements(text, args.words)
        said = "\n".join(one["text"] for one in found)
        return said or "no requirement matches\n", {"requirements": found}
    if args.section is not None:
        text = one_section(text, "capability", args.capability, args.section)
    return text, {"text": text}


def cmd_module(root, args):
    text = module(root, args.module)
    if args.section is not None:
        text = one_section(text, "module", args.module, args.section)
    elif args.element is not None:
        text = spec_reading_model.element(text, args.module, args.element)
        if text is None:
            raise refused("element", args.element, "the module %s holds no element {names}" % args.module)
    return text, {"text": text}


def cmd_terms(root, args):
    found = terms(root, args.module)
    return "".join(one["text"] for one in found), {"terms": found}


def cmd_adapter_contract(root, args):
    name = args.adapter_contract
    text = named(root, "adapter contract", layout.located(root).adapter_contracts.glob("*.toml"), name)
    if args.table is not None:
        text = table(text, args.table)
        if text is None:
            raise refused("contract table", args.table, "the adapter contract %s holds no table {names}" % name)
    return text, {"text": text}


def cmd_product(root, _args):
    import product_store
    text = whole(root, "product", Path(root) / product_store.rel(root))
    return text, {"text": text}


def cmd_settings(root, _args):
    text = whole(root, "settings file", layout.located(root).delivery)
    return text, {"text": text}


def cmd_index(root, _args):
    text = whole(root, "index file", layout.located(root).index)
    return text, {"text": text}


COMMANDS = {"capability": cmd_capability, "module": cmd_module, "terms": cmd_terms,
            "adapter-contract": cmd_adapter_contract, "product": cmd_product, "settings": cmd_settings,
            "index": cmd_index}


def cmd(args):
    """The form of `shop spec read` that `args.what` names: its text printed, or its content under `--json`."""
    text, content = COMMANDS[args.what](Path(args.root), args)
    if not args.json:
        print(text, end="")
    return Response("returned", content)


def add_parsers(things):
    """The forms, each a subcommand of `shop spec read`."""
    one = things.add_parser("capability", help="print a capability whole, or a section or some requirements of it")
    one.add_argument("capability", help="the capability's name, as the name of its file")
    part = one.add_mutually_exclusive_group()
    part.add_argument("--section", help="print the section under this heading alone, as Purpose")
    part.add_argument("--words", metavar="SEARCH PHRASE",
                      help="print each requirement that holds all these words, in any of their forms, and no other")
    one = things.add_parser("module", help="print a module whole, or a section or an element of it")
    one.add_argument("module", help="the module's name, as the name of its file")
    part = one.add_mutually_exclusive_group()
    part.add_argument("--section", help="print the section under this heading alone, as Purpose, the model block left out")
    part.add_argument("--element", help="print the object, the service, the relation or another element of this name "
                      "alone, as item, or item.holds for the relation holds of the object item")
    one = things.add_parser("terms", help="print the vocabulary entry of each term of a module")
    one.add_argument("module", help="the module's name, as the name of its file")
    one = things.add_parser("adapter-contract", help="print an adapter contract whole, or a table of it")
    one.add_argument("adapter_contract", metavar="adapter contract", help="its name, as the name of its file: cli")
    one.add_argument("--table", metavar="CONTRACT TABLE",
                     help="print this table alone, with those under it, as operations.decisions.read")
    things.add_parser("product", help="print the product file whole")
    things.add_parser("settings", help="print the settings file whole")
    things.add_parser("index", help="print the index file whole")
