"""What names what in the shop, for the links back of a page (capability pages, i1539): `Names(root, noted).back(artifact)`
gives every other artifact whose text names `artifact` or, an item, holds it. `noted(artifact)` gives the mentions its
page would link (spec_page_html), so that a link back is there exactly where the other page has a link. It is held in
memory: each text is read once, and again only when its file changed; what each mention identifies is settled again
whenever any file did, for a new file may be what an old mention names. The mentions of a text, slow to find in a large
shop, are kept on disk too, by what the text is (spec_page_kept, i1890), so the next server finds those of a new text
alone."""
import hashlib
import json
import re
import threading

import spec_page_kept
from spec_code_files import FILE
from spec_pages import Shop, identified, stamp

# the modules whose code finds the mentions of a text (spec_page_html's `noted`)
BY = ("backlog_section.py", "spec_mention_lists.py", "spec_page_html.py", "spec_page_names.py", "spec_page_notes.py",
      "spec_page_shell.py", "spec_pages.py", "spec_renumbering.py", "spec_requirement_history.py")
KINDS = ("item", "requirement", "capability", "design-decision", "epic", "directive", "quote", "batch", "review",
         "handoff", FILE)       # the order a page gives them in: the item first, which leads to the person's words
PLURALS = {"batch": "batches", "capability": "capabilities"}        # the kinds whose plural is not the kind and an s


def plural(kind):
    """The plural of a kind, as a heading says it."""
    return PLURALS.get(kind, kind + "s")


def order(artifact, kinds=KINDS):
    """An artifact's place among links back, or with the `kinds` of a search among what it found: by its kind, then by its
    name, a number in it as a number."""
    return kinds.index(artifact.kind), [int(part) if part.isdigit() else part
                                        for part in re.split(r"(\d+)", artifact.name)]


def text_key(artifact):
    """What the mentions of an artifact's text are kept by: all that finding them reads of it."""
    said = json.dumps([artifact.name, artifact.kind, artifact.title, artifact.status, artifact.text])
    return hashlib.sha256(said.encode()).hexdigest()


class Names:
    def __init__(self, root, noted):
        self.root, self.noted = root, noted
        self.memory, self.lock = {}, threading.Lock()       # the server asks from a thread for each read
        self.stamps, self.read, self.named = None, {}, {}

    def shop(self):
        """The shop as its files stand, what did not change not read again."""
        return Shop(self.root, self.memory)

    def back(self, artifact):
        """Every other artifact that names `artifact`, in the order of `order`."""
        with self.lock:
            self.refresh()
            return self.named.get(artifact.name, [])

    def refresh(self):
        """`named` as the files stand, {an artifact's name: the others that name it}."""
        shop = self.shop()
        stamps = {path: stamp(path) for path in [shop.layout.index, *(p for p, _ in shop.files())]}
        stamps["Python files"] = set(shop.code.files())     # what a path names; their own text names nothing
        stamps["last commit"] = shop.history.commit()       # git holds the words of the retired requirements
        if stamps == self.stamps:
            return
        read, named, kept, new = {}, {}, None, False
        for artifact in shop.every():
            held = self.read.get(artifact.name)
            if held is None or held[0] != artifact:
                kept = spec_page_kept.read(self.root, "mentions", BY) or {} if kept is None else kept
                key = text_key(artifact)
                new = new or key not in kept
                held = (artifact, kept[key] if key in kept else self.noted(artifact), key)
            read[artifact.name] = held
        if new:
            spec_page_kept.write(self.root, "mentions", BY, {key: mentions for _, mentions, key in read.values()})
        for artifact, mentions, _ in sorted(read.values(), key=lambda r: order(r[0])):
            names = {found.name for spans in mentions for _, _, found in identified(spans, shop.readable)}
            for name in names - {artifact.name}:
                named.setdefault(name, []).append(artifact)
        self.stamps, self.read, self.named = stamps, read, named
