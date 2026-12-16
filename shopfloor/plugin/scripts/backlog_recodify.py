"""`work line --recodify` (CNL 4's I19, call 15): an item switches a codified capability to the new language. The
item's block for the capability is given the line `language: codified-2` (backlog_section), so its lines, and the
capability's own, are read in grammar 4 once the item is laid.

Laid over a spec (`lay`), the capability file's frontmatter says `language: codified-2`."""
import re

import spec_read
from backlog_items import Refused, label
from backlog_section import SECTION, Block, capability_file, read, render, takes

MARKER, OLD = spec_read.MARKER4, spec_read.MARKER


def check(root, item, capability):
    """Refused unless the item takes lines, `capability` is a codified capability still in the old language or one
    with no language (i1665), and the item does not switch it already."""
    takes(item)
    path = capability_file(root, capability, bare=True)
    if spec_read.codified(path, (MARKER,)):
        raise Refused("work line: %s says `language: %s` already" % (capability, MARKER))
    if any(b.capability == capability and b.language for b in read(item, "the item %s" % item.name)):
        raise Refused("work line: %s recodifies %s already" % (label(item), capability))


def with_language(item, capability):
    """The item's block for `capability` (made when it has none) given the marker; nothing is committed."""
    blocks = read(item, "the item %s" % item.name)
    at = next((k for k, b in enumerate(blocks) if b.capability == capability), None)
    if at is None:
        blocks.append(Block(capability, [], []))
        at = len(blocks) - 1
    blocks[at] = blocks[at]._replace(language=MARKER)
    item.sections[SECTION] = render(blocks)


def _marked(text, old, new):
    """A capability file's text with its frontmatter's `language: <old>` written `language: <new>`."""
    head_end = text.find("\n---", 4)
    found = re.search(r"(?m)^language:[ \t]*%s[ \t]*$" % re.escape(old), text[:head_end])
    return text if found is None else text[:found.start()] + "language: %s" % new + text[found.end():]


def lay(text):
    """The text marked `language: codified-2`: its `codified-1` switched, or, when its frontmatter has no `language:`
    (i1665), the line added at the end of the frontmatter."""
    head_end = text.find("\n---", 4)
    if text.startswith("---\n") and head_end > 0 and not re.search(r"(?m)^language:", text[:head_end]):
        return text[:head_end] + "\nlanguage: %s" % MARKER + text[head_end:]
    return _marked(text, OLD, MARKER)
