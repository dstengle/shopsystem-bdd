"""An item's model lines and vocabulary entries (the domain contract design, §10 "work line and the readiness bar lay
lines into spec/modules/ and spec/vocabulary/"), in a context with a domain model (`spec/modules/`).

The item keeps them in a `### <module> model` block of its `## Requirements` (backlog_section reads and writes it): a
` ```model ` fence of model lines in the module's own syntax (domain_model_parse), then vocabulary entries `- **w**
(...) → <element>. ...`. `work line --into <capability>` with `--model <lines>`, `--relation "<object>: <phrase> →
<object> (<cardinality>)"` or a `--term` bullet writes into the block of the capability's `module:`, or of the
own name of a capability the item makes (backlog_model_module, b387) (`add`), merged:
an element the block names already gets the new member lines. `lay` puts them into `spec/modules/<module>.md` (an element
the module declares gets the member lines at its end, a new one is appended to the fence) and the entries at the end of
`## Terms` of `spec/vocabulary/<module>.md` (made when missing)."""
import re
from collections import namedtuple

import backlog_model_elements
import backlog_model_module
import backlog_model_ops
import backlog_model_values
import model_forms
import spec_modules
from backlog_items import Refused, commit, find, label, one_line
from plumbing import layout, shop_files

HEAD = re.compile(r"^### ([a-z0-9]+(?:-[a-z0-9]+)*) model$")
FENCE, CLOSE = "```model", "```"
SHARED = "shared"     # spec_vocabulary's layer every module reads, laid from an item's `### shared model` block
ModelBlock = namedtuple("ModelBlock", "module lines terms", defaults=((), ()))
ELEMENT = re.compile(r"^(object|service) (.+?)(?: kind of .*)?$")
RELATION = re.compile(r"^([\w -]+?):\s*(\S.*→.*\(.*\))$")


def chunks(lines):
    """[(header, [member lines])] of model lines: a header at no indent, its members indented under it."""
    out = []
    for line in lines:
        if not line.strip():
            continue
        if not line.startswith(" "):
            out.append((line.rstrip(), []))
        elif out:
            out[-1][1].append(line.rstrip())
        else:
            raise Refused("work line: the model line %r is under no element" % line.strip())
    return out


def _end(body, at):
    """The index after the last member line of the element whose header is at `at`."""
    end = at + 1
    while end < len(body) and (body[end].startswith(" ") or not body[end].strip()):
        end += 1
    while end > at + 1 and not body[end - 1].strip():
        end -= 1
    return end


def _at(body, header):
    """The index of the element `header` declares in `body`: its line, or an object's declared with its kind
    (`object item` is `object item kind of file`); None when the body declares none."""
    if header in body:
        return body.index(header)
    if backlog_model_elements.lone(header):
        return backlog_model_elements.lone_at(body, header)
    named = ELEMENT.match(header)
    return next((n for n, line in enumerate(body) if named and ELEMENT.match(line)
                 and ELEMENT.match(line).groups() == named.groups()), None)


def merged(body, lines):
    """`body` (model lines) with `lines` merged in: an object that restates its element, and an event's or an actor's
    line that restates one of its phrase or name, in place of it (backlog_model_elements), each other element's members after the element's own, a value added to an attribute the element declares merged into its line (backlog_model_values), else the element appended after a blank line (before any blank lines the body ends with)."""
    body = list(body)
    for header, members in chunks(lines):
        at = _at(body, header)
        if at is not None and backlog_model_elements.lone(header):
            body[at] = header
        elif at is not None and backlog_model_elements.restates(header, members, body, at, _end(body, at)):
            backlog_model_elements.restate(body, at, _end(body, at), header, members)
        elif at is not None:
            body[at] = backlog_model_elements.formed(body[at], header)
            members = backlog_model_values.merge(body, at, _end(body, at), members)
            members, end = backlog_model_ops.restate(body, at, _end(body, at), members)
            body[end:end] = members
        else:
            at = len(body)
            while at and not body[at - 1].strip():
                at -= 1
            body[at:at] = ([""] if at else []) + [header] + members
    return body


def capability_module(root, capability, blocks=()):
    """The module of a capability's model lines (backlog_model_module): a new capability's own name, else its `module:`."""
    return backlog_model_module.capability_module(root, capability, blocks)


model_path = backlog_model_module.model_path


def vocabulary_path(root, module):
    return layout.located(root).vocabulary / ("%s.md" % module)


def _fence(text, rel):
    """(start, end) of the lines inside the first ```model fence of `text`'s lines."""
    lines = text.split("\n")
    if FENCE not in lines:
        raise Refused("%s has no ```model block" % rel)
    start = lines.index(FENCE) + 1
    end = next((i for i in range(start, len(lines)) if lines[i] == CLOSE), None)
    if end is None:
        raise Refused("%s: its ```model block is not closed" % rel)
    return lines, start, end


def _checked(root, module, lines, blocks=()):
    """The model lines, refused unless they read as a model block (domain_model_parse); a module with no model file
    is refused unless it is a capability's the item makes (b387), whose file the lay makes."""
    import domain_model_parse
    if not model_path(root, module).is_file() and backlog_model_module.module_block(blocks, module) is None:
        raise Refused("work line: there is no %s: the module %s has no model to add to"
                      % (spec_modules.rel(root, module), module))
    domain_model_parse.Reader("the item's model lines", module).read(lines, 1)
    return tuple(lines)


def block_of(blocks, module):
    found = next((i for i, b in enumerate(blocks.models) if b.module == module), None)
    if found is None:
        blocks.models.append(ModelBlock(module))
        found = len(blocks.models) - 1
    return found


def _entries(terms):
    """The vocabulary entries `--term` gave (once or more, b453), each checked; one that does not read refuses all."""
    import spec_vocabulary
    bullets = tuple(one_line(t, "vocabulary entry") for t in terms)
    for bullet in bullets:
        found = spec_vocabulary.ENTRY.match(bullet)
        if not found or not found.group("arrow") or not spec_vocabulary.REF.match(found.group("text")):
            raise Refused("work line: the vocabulary entry %s is not `- **<word>** (<part of speech>) → <element>. "
                          "...`" % bullet)
    return bullets


def add(root, name, capability, model=None, relation=None, term=None):
    """`work line --into <capability>` with `--model`, `--relation` or `--term` (once or more) in a context with a
    domain model: the piece written into the item's model block of the capability's module and committed. What was
    written, said."""
    from backlog_section import SECTION, read, render, takes
    item = find(root, name)
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    module = capability_module(root, capability, blocks)
    at = block_of(blocks, module)
    block = blocks.models[at]
    if term is not None:
        bullets = _entries([term] if isinstance(term, str) else term)
        blocks.models[at] = block._replace(terms=block.terms + bullets)
        said = "%s of %s" % ("a vocabulary entry" if len(bullets) == 1 else "%d vocabulary entries" % len(bullets),
                             module)
    else:
        if relation is not None:
            found = RELATION.match(one_line(relation, "relation"))
            if not found:
                raise Refused("work line: the relation %s is not `<object>: <phrase> → <object> (<cardinality>)`"
                              % relation)
            lines = ["object %s" % found.group(1).strip(), "  relations: %s" % found.group(2).strip()]
        else:
            lines = [x.rstrip() for x in model.replace("\r\n", "\n").split("\n") if x.strip()]
        _checked(root, module, lines, blocks)
        blocks.models[at] = block._replace(lines=tuple(merged(block.lines, lines)))
        said = "model lines of %s" % module + _left_out(root, module, block.lines, lines)
    item.sections[SECTION] = render(blocks)
    if term is not None:    # a term that breaks a lexicon rule (b810, b826, drafting r101)
        __import__("backlog_term_rules").refuse(root, item, bullets)
    commit(root, item, "work line: %s %s" % (label(item), said))
    return item, said


def _left_out(root, module, held, lines):
    """What `add` says of the member lines an object the lines restate leaves out (drafting r70, b647): each named,
    the module's model as the item's block lays it the body; nothing when none is left out."""
    path = model_path(root, module)
    if not path.is_file():
        return ""
    text, start, end = _fence(path.read_text(), spec_modules.rel(root, module))
    cut = backlog_model_elements.left_out(merged(text[start:end], held), chunks(lines))
    return "".join("; the restatement leaves out the member line `%s`" % line for line in cut)


def _terms(lines):
    """(heading index, index after the section's last line that is not blank) of `## Terms` in `lines`, or None."""
    if "## Terms" not in lines:
        return None
    h = lines.index("## Terms")
    end = next((i for i in range(h + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    while end > h + 1 and not lines[end - 1].strip():
        end -= 1
    return h, end


def with_terms(text, bullets):
    """`text` with `bullets` after the last line of its `## Terms` (the section made at the end when missing)."""
    lines = text.split("\n")
    found = _terms(lines)
    if found is None:
        return text.rstrip("\n") + "\n\n## Terms\n\n" + "\n".join(bullets) + "\n"
    h, end = found
    lines[end:end] = ([""] if end == h + 1 else []) + list(bullets)
    return "\n".join(lines)


def _skeleton(into, module):
    """A new vocabulary file of `module`; the shared vocabulary's (`shared`, b398) of no module, the words of all."""
    field, title = ("", "Shared words") if module == SHARED else ("module: %s\n" % module, "The words of %s" % module)
    return ("---\nid: vocabulary/%s/%s\nkind: %s\n%s---\n\n# %s\n\n## Terms\n"
            % (shop_files.context_path(into), module, model_forms.kind_of("vocabulary term"), field, title))


def lay(into, blocks, files):
    """The item's moves (backlog_module_move_lay), imports and retirements (backlog_retire_lay), then its model blocks,
    laid into `into/spec`, each path changed added to `files`."""
    for module in ("backlog_module_move_lay", "backlog_retire_lay"):
        __import__(module).lay(into, blocks, files)
    for block in getattr(blocks, "models", ()):
        if block.lines:
            path, rel = model_path(into, block.module), spec_modules.rel(into, block.module)
            backlog_model_module.made(into, block.module, blocks)
            lines, start, end = _fence(path.read_text(), rel)
            path.write_text("\n".join(lines[:start] + merged(lines[start:end], block.lines) + lines[end:]))
            files.append(rel)
        if block.terms:
            path = vocabulary_path(into, block.module)
            if not path.is_file():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(_skeleton(into, block.module))
            path.write_text(with_terms(path.read_text(), block.terms))
            files.append(layout.located(into).relative(path))
