"""An item's requirement lines (capability readiness; workflow simplification plan 3, D2-D5): the item file's
`## Requirements` section read and written, `work line` giving a new line the next ids of its capability, and the
section laid over a copy of `spec/`, where the bar checks it.

The section holds one `### <capability>` block for each capability the lines go into, in the capability file's own
syntax one heading level down (backlog_section reads and writes it; the pieces beside the lines, relation rows, given
blocks, universal conditions and upstream entries, are backlog_forms'). The lines stay on the item until its batch
merges; `spec/` itself is never written here."""
import re
import shutil
import sys
import tempfile
from pathlib import Path

import backlog_adapter_ops
import backlog_capability
import backlog_forms
import backlog_graph
import backlog_port
import backlog_recodify
import backlog_renumber
import backlog_restating
import backlog_retires
import backlog_section
import backlog_serves
import backlog_ungrouped
import backlog_universal
import spec_held
import spec_lexicon
import spec_read
from backlog_items import Refused, commit, find, label, one_line
from backlog_section import (
    SECTION,
    UNIVERSAL,
    Block,
    Group,
    capability_file,
    laid_group,
    read,
    render,
    takes,
)
from plumbing import layout

ids = backlog_section.ids  # backlog_lines.ids, as its callers read it
renumber = backlog_renumber.renumber    # backlog_lines.renumber, as its callers read it


def _number(ident):
    return int(ident[1:])


def next_ids(root, capability, blocks):
    """The next `g<n>` and `r<n>` free in the capability: one above the highest over its file's groups, requirements
    and retired ids, and the item's own block for it (D3)."""
    cap = _spec_of(root, capability, blocks)
    groups = [g.id for g in cap.groups] + [g.id for b in blocks if b.capability == capability for g in b.groups]
    groups = [g for g in groups if g.startswith("g")]       # not a requirement's that no group has (i1760)
    reqs = [r.id for g in cap.groups for r in g.requirements] + [r for r in cap.retired if re.fullmatch(r"r\d+", r)]
    reqs += [r for b in blocks if b.capability == capability for g in b.groups for r, _ in g.requirements]
    return "g%d" % (max(map(_number, groups), default=0) + 1), "r%d" % (max(map(_number, reqs), default=0) + 1)


def _spec_of(root, capability, blocks):
    """The capability as spec/ holds it, or, for a capability a block of the item makes (b317), one of no groups and
    no retired ids."""
    if any(b.capability == capability and b.new for b in blocks):
        return spec_read.Capability(None, capability, {}, [], [], [], [])
    return backlog_restating.read(root, capability, blocks)     # one with no language the item recodifies (i1665)


def _text(text, what, item, command="work line"):
    text = one_line(text, what)
    if text.startswith("#"):
        raise Refused("%s: %s: the %s starts with #, which would read as a heading" % (command, label(item), what))
    return text


def block_of(blocks, capability):
    found = next((b for b in blocks if b.capability == capability), None)
    if found is None:
        found = Block(capability, [], [])
        blocks.append(found)
    return found


def add_line_to(root, item, capability, text, group=None, in_group=None, command="work line", retires=None):
    """Write one requirement into the item's block for `capability`, in the group `in_group`, else its group titled
    `group` (else the item's title), opened when it has none (r65), or, when no group has a requirement of the
    capability, as a requirement with its own title (backlog_ungrouped, i1760), which keeps what the requirement
    `retires` (`<capability>#r<n>`) had; nothing committed. Its `<capability>#r<n>`."""
    takes(item, command)
    blocks = read(item, "the item %s" % item.name)
    cap = _spec_of(root, capability, blocks)
    text = _text(text, "line", item, command)
    g_next, r_next = next_ids(root, capability, blocks)
    block = block_of(blocks, capability)
    if in_group is not None:
        target = next((g for g in block.groups if g.id == in_group and in_group.startswith("g")), None)
        if target is None:
            raise Refused("work line: %s has no group %s in %s" % (label(item), in_group, capability))
    elif backlog_ungrouped.stands(cap, block):
        title = _text(group, "requirement title", item, command) if group is not None else None
        target = backlog_ungrouped.open_for(root, blocks, block, r_next, title, item.title, retires)
    else:   # the item's group of that title joined, never a second one of it (drafting#r65, b583)
        title = _text(group, "group title", item, command) if group is not None else item.title
        target = next((g for g in block.groups if g.title == title), None) or Group(g_next, title, [])
        block.groups.extend([] if any(g is target for g in block.groups) else [target])
    target.requirements.append((r_next, text))
    item.sections[SECTION] = render(blocks)
    return "%s#%s" % (capability, r_next)


def add_line(root, name, capability, text, group=None, in_group=None):
    """`work line`: one requirement written into the item `name` and committed (D5); it parses nothing."""
    item = find(root, name)
    ident = add_line_to(root, item, capability, text, group, in_group)
    commit(root, item, "work line: %s %s" % (label(item), ident))
    return item, ident


def added(item, ident, text, retires=None):
    """What `work line` prints of a requirement line it added (drafting r98, b815): `<label>: <cap>#r<n> <line>`, and
    of one that retires a live requirement a second line `<label>: <cap>#r<n> retires <old id>`."""
    said = "%s: %s %s" % (label(item), ident, text)
    return said if retires is None else "%s\n%s: %s retires %s" % (said, label(item), ident, retires)


def retire(root, name, ident, text, into=None, group=None, in_group=None):
    """`work line --retires <cap>#r<n> <line>`: the line written into the item `name` as `work line` writes it, and the
    old id under its block's `retired:` (backlog_retires), committed; refused, changing nothing, when the capability
    holds no live requirement of that id. The item, the new line's `<cap>#r<n>` and the id retired; with no `text`
    (`--no-line`, b271) the old id alone, the block made when the item has none, and None for the new line. A 0.29 id
    that a group with no requirement restates takes the line into that group, retiring nothing: the id retired is
    None (backlog_restating, i1665)."""
    item = find(root, name)
    blocks = read(item, "the item %s" % item.name)
    restated = None if text is None else backlog_restating.restating(root, ident, blocks)
    if restated is not None and into in (None, restated[0]):
        takes(item)
        capability, group = restated
        block = block_of(blocks, capability)
        block.groups.extend([] if any(g.id == group.id for g in block.groups) else [Group(group.id, group.title, [])])
        item.sections[SECTION] = render(blocks)
        new = add_line_to(root, item, capability, text, in_group=group.id)
        commit(root, item, "work line: %s into %s, restating %s" % (label(item), new, ident))
        return item, new, None
    capability, rid = backlog_retires.check(root, item, ident, into, text is not None)
    new = None if text is None else add_line_to(root, item, into or capability, text, group, in_group,
                                                retires=ident)
    blocks = read(item, "the item %s" % item.name)
    block_of(blocks, capability)        # the retired id's block, which a line of another capability opens (b882)
    item.sections[SECTION] = render(blocks)
    backlog_retires.with_retired(item, capability, rid, new and (
        new.split("#")[1] if new.startswith(capability + "#") else new))
    commit(root, item, "work line: %s %s %s" % (label(item), "%s retires" % new if new else "retires", ident))
    return item, new, ident


def recodify(root, name, capability):
    """`work line --recodify <capability>`: the item's block for it given `language: codified-2` (backlog_recodify),
    or for `universal` its universal block (backlog_universal), committed; refused, changing nothing, when the
    capability is in the new language already."""
    item = find(root, name)
    if capability == UNIVERSAL:
        backlog_universal.check_recodify(root, item)
        backlog_universal.with_language(item)
    else:
        backlog_recodify.check(root, item, capability)
        backlog_recodify.with_language(item, capability)
    commit(root, item, "work line: %s recodifies %s" % (label(item), capability))
    return item


def add_term(root, name, capability, bullets):
    """`work line --term`, given once or more (b453): each term bullet, in the order given, written into the item's
    block for `capability` and committed once; one that is no term entry refuses them all, writing none."""
    item = find(root, name)
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    _spec_of(root, capability, blocks)
    bullets = [one_line(b, "term bullet") for b in ([bullets] if isinstance(bullets, str) else bullets)]
    for bullet in bullets:
        if spec_lexicon.entry(bullet, capability) is None:
            raise Refused("work line: the term bullet %s is not a term entry `- **<term>** (<part of speech>): "
                          "<text>`" % bullet)
    block_of(blocks, capability).terms.extend(bullets)
    item.sections[SECTION] = render(blocks)
    import backlog_term_rules
    backlog_term_rules.refuse(root, item, bullets)      # a term that breaks a lexicon rule (b810, b826, drafting r101)
    said = "a term" if len(bullets) == 1 else "%d terms" % len(bullets)
    commit(root, item, "work line: %s %s of %s" % (label(item), said, capability))
    return item


def _append(text, heading, body, before="Behaviour"):
    """`text` with `body` added at the end of its `## <heading>` section, the section made before `## <before>` (or at
    the end) when it has none."""
    found = re.search(r"(?ms)^## %s[ \t]*\n(.*?)(?=^## |\Z)" % re.escape(heading), text)
    if found is None:
        made = "## %s\n%s\n\n" % (heading, body)
        at = re.search(r"(?m)^## %s[ \t]*$" % re.escape(before), text)
        return text[:at.start()] + made + text[at.start():] if at else text.rstrip("\n") + "\n\n" + made
    inside = found.group(1).rstrip("\n")
    joined = (inside + "\n\n" if inside.strip() else "") + body + "\n\n"
    return text[:found.start(1)] + joined + text[found.end(1):]


@spec_held.writes
def lay_onto(into, item, files=None):
    """The item's blocks laid over `into/spec`: term bullets at the end of the capability file's `## Terms`, relation
    rows at the end of its `## Relations` table (made when it has none), the lines it retires out of its `## Behaviour`
    and into its `retired:` (backlog_retires), groups (headings raised to `### `, each with its given block) at the end
    of its `## Behaviour`, its marker switched when the block says `language:` (backlog_recodify); a capability the
    block makes written first, with its Composition row (backlog_capability, b317), its `specifies:` again after the model lines (b850); its universal conditions and upstream entries by `backlog_forms.lay_spec`, the paths they
    change added to `files`. The names of the capabilities laid."""
    blocks = read(item, "the item %s" % item.name)
    files = [] if files is None else files
    for block in blocks:
        if block.new:
            backlog_capability.lay(into, block, files)
        path = capability_file(into, block.capability, bare=bool(block.language))     # i1665
        text = path.read_text()
        if block.language:
            text = backlog_recodify.lay(text)
        if block.retired:
            text = backlog_retires.lay(text, block.capability, block.retired, item.name)
        if block.terms:
            text = _append(text, "Terms", "\n".join(block.terms))
        if block.relations:
            text = backlog_forms.with_lines(text, "Relations", block.relations, backlog_forms.HEADER, "Behaviour")
        text, groups = backlog_restating.fill(text, block.groups)     # a scaffold group's lines in place (i1665)
        if groups:
            text = _append(text, "Behaviour", "\n\n".join(laid_group(g) for g in groups))
        text = backlog_serves.lay(text, block.serves)       # the jobs its groups serve (b641)
        text = backlog_graph.lay(text, block.graphs)        # the operations whose graphs they join (i1260)
        path.write_text(text)
    backlog_forms.lay_spec(into, blocks, files)
    backlog_universal.lay(into, blocks, files)
    backlog_adapter_ops.lay(into, blocks, files)        # the model lines, the adapter blocks, a new operation's table
    backlog_port.lay(into, blocks, files)               # a driven port the item makes, its imports (b701)
    for block in (b for b in blocks if b.new):          # the service its model lines declare (b850)
        backlog_capability.respecify(into, block)
    return [b.capability for b in blocks]


def lay(root, item, into, others=()):
    """`spec/` of `root` copied to `into/spec`, each of `others` laid over the copy, then the item (`lay_onto`). The
    names of the item's capabilities laid."""
    layout.located(root).copy_spec(into, dirs_exist_ok=True)
    for other in others:
        lay_onto(into, other)
    return lay_onto(into, item)


def _v_t6(root):
    import spec_rgl_vocab
    return {p for p in spec_lexicon.problems(spec_lexicon.read(root), spec_rgl_vocab.outer(root)) if p[0] == "v_t6"}


def warn_terms(root, item, bullets):
    """`work line --term`'s warning (b801, drafting r94): each v_t6 problem the item's lay onto a temporary copy of
    `spec/` brings that names a word of `bullets`, printed on stderr as `work line: warning: v_t6: <message>`; the
    term kept and the write completed, a lay or a read of the copy that is refused or fails on a file no warning
    (any other error raised). 0, the write's exit."""
    words = {m.group(1).strip() for m in (re.match(r"\s*-\s*\*\*(.+?)\*\*", b) for b in bullets or ()) if m}
    copy, found = Path(tempfile.mkdtemp(prefix="term-warn-")), set()
    try:
        layout.located(root).copy_spec(copy)
        with spec_held.held(copy):
            before = _v_t6(copy)
            lay_onto(copy, item)
            found = _v_t6(copy) - before
    except (Refused, OSError):  # a lay or a read that fails warns of nothing: the readiness bar checks it whole
        found = set()
    finally:
        shutil.rmtree(copy, ignore_errors=True)
    for code, _, message in sorted(f for f in found if f[1] in words):
        print("work line: warning: %s: %s" % (code, message), file=sys.stderr)
    return 0
