"""Where the requirements of the shop came from and what became of them (capability pages, i1557): `History(shop)` gives
the items that brought a requirement (`brought`), the merged batches that delivered an item (`delivered`), what a
requirement replaced and what replaced it, as the `retires:` pairs of the items say (`replaced`, `replacing`), and the
group title and the last words of each retired requirement of a capability (`words`): those of the item that wrote it
or, where no item did, those the capability's file last held in git. A requirement is named `<capability>#r<n>`. It
reads the files through `shop` (spec_pages) and git, and writes nothing in the shop; what is kept is in the shop's memory
and, of what git's log says, on disk too (`logged` of spec_code_files, i1890)."""
import re
import subprocess

import batch_plan
from backlog_retires import ident_of
from backlog_section import GROUP, RETIRES
from plumbing.shop_refused import Refused
from spec_code_files import git, logged, moved_on
from spec_read_ungrouped import WRITES

BY = ("spec_requirement_history.py", "spec_code_files.py")      # the modules whose code makes what is kept on disk here
# the states of an item whose lines are the specification's: the id of a line only proposed may since be another's
APPLIED = ("in-batch", "delivered")
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
HELD = re.compile(r"- \[(r[1-9]\d*)\] ")
TAKEN = re.compile(r"^-(?:- |### )\[(r[1-9]\d*)\] ", re.MULTILINE)      # a requirement a commit took out of a file
# one form whatever the settings of the person's git are; a merge's own diff is not among them
LOG = ("-c", "core.quotepath=false", "log", "--topo-order", "-p", "-U0", "-M", "--full-index", "--no-color",
       "--no-ext-diff", "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/", "--format=%x1e")


def lines_of(body):
    """(the index of a line, the line, its capability) of each line under an item's `## Requirements`, outside a fence;
    the capability that of the `### <capability>` block the line is in, or None."""
    inside, capability, fence = False, None, None
    for at, line in enumerate(body):
        if fence:
            fence = None if line.startswith(fence) and not line.strip("` ") else fence
        elif line.startswith("```"):
            fence = re.match("`+", line).group()
        elif re.match("##? ", line):
            inside, capability = line.strip() == "## Requirements", None
        elif line.startswith("### "):
            capability = line[4:].strip() if re.fullmatch(SLUG, line[4:].strip()) else None
        elif inside:
            yield at, line, capability


def own(body):
    """(the index of the line that gives it its id, the requirement, the title, its line) of each requirement the
    `### <capability>` blocks of an item's body write: a `- [r<n>]` bullet, its title the group's, or the line below a
    `#### [r<n>] <title>` heading of its own (backlog_ungrouped)."""
    title, alone = "", None     # alone: (the index of its heading, the requirement) whose line is not read yet
    for at, line, capability in lines_of(body):
        if group := GROUP.match(line):
            ident, title = group.group(1), group.group(2).strip()
            alone = (at, "%s#%s" % (capability, ident)) if capability and ident.startswith("r") else None
        elif alone and line.strip():
            yield (*alone, title, line.strip() + "\n")
            alone = None
        elif capability and (found := HELD.match(line)):
            yield at, "%s#%s" % (capability, found.group(1)), title, line.strip() + "\n"


def held(body):
    """{the index of a line: the requirement it gives its id} of the lines of an item's body."""
    return {at: requirement for at, requirement, _, _ in own(body)}


def written(body):
    """({a requirement the lines of an item's body write: (its title or its group's, its line)}, [(a requirement, the
    one it retires)])."""
    pairs = []
    for _, line, capability in lines_of(body):
        if capability and (found := RETIRES.match(line)):
            pairs += [(ident_of(capability, new), "%s#%s" % (capability, old))
                      for new, old in (pair.split(" ") for pair in found.group(1).split(", "))]
    return {requirement: (title, line) for _, requirement, title, line in own(body)}, pairs


def requirement_lines(text, at):
    """The lines of a requirement in the text of its capability file, from line `at` to the next one or a heading."""
    lines = text.splitlines()[at - 1:]
    end = next((n for n, line in enumerate(lines) if n and line.startswith(("- ", "#"))), len(lines))
    return "\n".join(lines[:end]).strip() + "\n"


def blobs(root, names):
    """{the name of a blob: its text} of each of `names` git holds."""
    out = subprocess.run(["git", "cat-file", "--batch"], cwd=root, capture_output=True,
                         input="".join(name + "\n" for name in names).encode()).stdout if names else b""
    found, at = {}, 0
    while at < len(out):
        end = out.index(b"\n", at)
        name, *rest = out[at:end].decode().split(" ")
        size = int(rest[1]) if len(rest) == 2 else -1       # `<name> missing`: a history that is not all there
        if size >= 0:
            found[name] = out[end + 1:end + 1 + size].decode("utf-8", "replace")
        at = end + 1 + size + 1
    return found


def joined(new, old):
    """What `taken` reads of the commits of `new` and the older ones of `old` together."""
    (found, moved), (before, renamed) = new, old
    for path, blob_of in before.items():
        now = moved.get(path, path)
        found[now] = {**blob_of, **found.get(now, {})}
    return [found, moved_on(moved, renamed)]


def taken(root, folder, commits):
    """[{a capability file's path from the top of the repository, as it is named now: {the id of a requirement taken out
    of it: the last blob that held it}}, {a path: the one it was moved to}], of the files that were ever in a folder
    `folder`, in the commits `commits`, read from the newest to the oldest."""
    found, moved = {}, {}
    for entry in git(root, *LOG, commits, "--", ":(top,glob)**/%s/*.md" % folder).split("\x1e"):
        became = {}
        for part in re.split(r"^diff --git ", entry, flags=re.MULTILINE)[1:]:
            head, _, body = part.partition("\n@@ ")
            said = dict(re.findall(r"^(rename from|rename to|index|---) (.*?)\t?$", head, re.MULTILINE))
            path = said.get("rename from") or said.get("---", "").removeprefix("a/")
            named = said.get("rename to", path)
            now = became[path] = moved.get(named, named)
            for ident in TAKEN.findall(body):
                found.setdefault(now, {}).setdefault(ident, said["index"].split("..")[0])
        moved.update(became)
    return [found, moved]


class History:
    def __init__(self, shop):
        self.shop, self.read = shop, {}

    def _once(self, what, read):
        """`read()`, asked for once for each shop read."""
        if what not in self.read:
            self.read[what] = read()
        return self.read[what]

    def _items(self):
        """({a requirement: [(the item that writes it, the title, the line)]}, {a requirement: [the one it retires]},
        {a requirement: [the one that retires it]}) of the items applied, in the order of their numbers."""
        def read():
            lines, replaced, replacing = {}, {}, {}
            numbered = [path for path in self.shop.layout.backlog.glob("*.md") if path.stem[1:].isdigit()]
            for path in sorted(numbered, key=lambda path: int(path.stem[1:])):
                item = self.shop.readable(path.stem)
                if item is None or item.status not in APPLIED:
                    continue
                own, pairs = self.shop.kept("written", path, lambda item=item: written(item.text.splitlines())) or ({}, [])
                for name, said in own.items():
                    lines.setdefault(name, []).append((item, *said))
                for new, old in pairs:
                    replaced.setdefault(new, []).append(old)
                    replacing.setdefault(old, []).append(new)
            return lines, replaced, replacing
        return self._once("items", read)

    def brought(self, requirement):
        """The items that brought `requirement`: those whose own lines write it."""
        return [item for item, *_ in self._items()[0].get(requirement, [])]

    def replaced(self, requirement):
        """The names of the requirements `requirement` was written in place of."""
        return self._items()[1].get(requirement, [])

    def replacing(self, requirement):
        """The names of the requirements written in place of `requirement`."""
        return self._items()[2].get(requirement, [])

    def delivered(self, item):
        """The merged batches whose task of the item `item` was done, not one the item was put back from."""
        def read():
            found = {}
            plans = [path for path in self.shop.layout.batches.glob("*/plan.md") if path.parent.name.isdigit()]
            for path in sorted(plans, key=lambda path: int(path.parent.name)):
                batch = self.shop.readable("batch-" + path.parent.name)
                if batch is not None and batch.status == "merged":
                    for name in self.shop.kept("done", path, lambda batch=batch: done(batch)) or ():
                        found.setdefault(name, []).append(batch)
            return found
        return self._once("batches", read).get(item, [])

    def words(self, capability, retired):
        """{an id of `retired`: (its group's title, its lines)} of the retired requirements of `capability` whose words
        an item or git holds."""
        own = self._items()[0]
        found = {ident: own[name][-1][1:] for ident in retired if (name := "%s#%s" % (capability, ident)) in own}
        lost = set(retired) - set(found)
        if lost:
            last = self._last(capability)
            found.update((ident, last[ident]) for ident in lost if ident in last)
        return found

    def commit(self):
        """(the last commit, the path of the context folder from the top of the repository), empty where there is none."""
        said = self._once("git", lambda: git(self.shop.layout.folder, "rev-parse", "HEAD", "--show-prefix"))
        return tuple(said.split("\n")[:2]) if said else ("", "")

    def _last(self, capability):
        """{the id of a requirement: (its group's title, its lines)} of those taken out of the file of `capability`, as
        it last held each in git."""
        lay, root, (here, prefix) = self.shop.layout, self.shop.layout.folder, self.commit()
        memory = self.shop.memory.get("taken")
        if memory is None or memory[0] != here:
            folder = lay.relative(lay.capabilities)
            found = logged(root, "taken", BY, lambda commits: taken(root, folder, commits), joined)[0] if here else {}
            memory = self.shop.memory["taken"] = (here, found, {})
        _, found, read = memory
        if capability not in read:
            at = found.get(prefix + lay.relative(lay.capability(capability)), {})
            texts, read[capability] = blobs(root, sorted(set(at.values()))), {}
            for blob, text in texts.items():
                title = ""
                for number, line in enumerate(text.splitlines(), 1):
                    if line.startswith("### "):
                        title = re.sub(r"^\[[gr]\d+\] ", "", line[4:].strip())
                    if (one := WRITES.match(line)) and at.get(one.group(1)) == blob:
                        # of one with a heading of its own, the line starts below it
                        read[capability][one.group(1)] = (title, requirement_lines(text, number + line.startswith("#")))
        return read[capability]


def done(batch):
    """The names of the items whose task is done in the plan of `batch`; none of a plan that does not read."""
    try:
        return [task.item for task in batch_plan.parse(batch.text, batch.name).tasks if task.status == "done"]
    except Refused:
        return []
