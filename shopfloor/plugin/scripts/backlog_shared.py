"""An item's terms of the shared vocabulary (b398, drafting r131, r132, applying r70, items r109): vocabulary entries
for `spec/vocabulary/shared.md`, the layer every module reads (spec_vocabulary's `SHARED`), kept on the item and laid
by its batch, so that `spec/` is never written by hand between an item's steps.

The item keeps them in the `### shared model` block of its `## Requirements`, a model block (backlog_model) of
vocabulary entries alone, which backlog_section reads and writes, the term edits (backlog_model_edit) reword and take
out, and backlog_model's `lay` appends at the end of shared.md's `## Terms`. `work line <item> --shared --term
"<entry>"` (once or more) keeps each entry in the block, refused naming the term when shared.md or the block has an
entry of its word already, and when the entry breaks a lexicon rule (backlog_term_rules)."""
import spec_vocabulary
from backlog_items import Refused, commit, find, label
from plumbing import layout

FLAGS = ("shared",)


def add_arguments(p):
    """`work line`'s option of the shared vocabulary."""
    p.add_argument("--shared", action="store_true", default=None, help="with --term: the vocabulary entry goes into "
                   "spec/vocabulary/shared.md, the words every module reads, once the item is laid")


def given(args):
    """True when the run is this module's."""
    return bool(getattr(args, "shared", None))


def _words(text):
    found = (spec_vocabulary.ENTRY.match(line.strip()) for line in text.split("\n"))
    return {m.group("term").strip() for m in found if m}


def write(root, name, terms):
    """`work line <item> --shared --term <entry>...`: each entry kept in the item's `### shared model` block and
    committed; (the item, what was written)."""
    import backlog_model
    from backlog_section import SECTION, read, render, takes
    bullets = backlog_model._entries(terms)
    item = find(root, name)
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    at = backlog_model.block_of(blocks, spec_vocabulary.SHARED)
    block = blocks.models[at]
    path = layout.located(root).vocabulary / ("%s.md" % spec_vocabulary.SHARED)
    held = (_words(path.read_text(encoding="utf-8")) if path.is_file() else set()) | _words("\n".join(block.terms))
    for bullet in bullets:
        word = spec_vocabulary.ENTRY.match(bullet).group("term").strip()
        if word in held:
            raise Refused("work line: the shared vocabulary has the term %s already" % word,
                          reason="term in the shared vocabulary", names=["term:%s" % word])
        held.add(word)
    blocks.models[at] = block._replace(terms=block.terms + bullets)
    item.sections[SECTION] = render(blocks)
    __import__("backlog_term_rules").refuse(root, item, bullets)
    said = "%s of the shared vocabulary" % ("a vocabulary entry" if len(bullets) == 1 else "%d vocabulary entries"
                                            % len(bullets))
    commit(root, item, "work line: %s %s" % (label(item), said))
    return item, said


def cmd(args):
    """`work line --shared`: with --term, and no --into, line, pack or other piece."""
    from backlog_cli import PIECES
    others = [k for k in PIECES + ("retires", "reword", "remove", "group", "in_group", "into", "pack")
              if k != "term" and getattr(args, k, None) is not None]
    if not args.term or others:
        raise Refused("work line: --shared takes --term, with no --into, line, pack or other piece")
    item, said = write(args.root, args.name, args.term)
    print("%s: %s" % (label(item), said))
    return 0
