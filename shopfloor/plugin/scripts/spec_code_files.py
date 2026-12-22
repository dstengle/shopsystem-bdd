"""What git says of the Python files of the repository, for their pages (capability pages, i1538): `Code(root, memory)`
gives the tracked Python files by their artifact names (`files`), the items the last commit of each line
of one cites (`citing`), and the Python files the commits of an item changed, where they are now (`changed`). It reads
git and writes nothing in the shop; what is kept is in `memory` and, of what git's log says and of which files of another
ending are Python files, on disk too (spec_page_kept, i1890), `logged` reading the new commits alone and adding them to
what it kept. A folder that is no git repository has no Python file.

A Python file is named by its path from the context folder, one outside that folder by its path from the top of the
repository, which names any of them (`named`); where the two would be one name it is the context's file's."""
import re
import subprocess
from pathlib import Path

import spec_page_kept
from tools_size import is_python

FILE = "Python file"
BY = ("spec_code_files.py", "tools_size.py")        # the modules whose code makes what is kept on disk here
ITEM = re.compile(r"[ib][1-9]\d*")
CITED = "%(trailers:key=Item,valueonly,unfold,separator=%x2c)"
BLAMED = re.compile(r"^([0-9a-f]{40,}) \d+ (\d+) (\d+)$", re.MULTILINE)


def git(root, *args):
    """What git prints, run in `root`; nothing when it fails, as in a folder that is no repository or has no commit."""
    done = subprocess.run(["git", *args], cwd=root, capture_output=True)
    return done.stdout.decode("utf-8", "surrogateescape") if done.returncode == 0 else ""


def cited(trailers):
    """The items the `Item:` lines of a commit name, in order, each once."""
    return tuple(dict.fromkeys(name for name in (t.strip() for t in trailers.split(",")) if ITEM.fullmatch(name)))


def logged(root, what, by, read, joined):
    """`read(commits)`, what is read of git's log up to the last commit, kept on disk as `what`: when that commit follows
    the one it was kept at, the commits since are read alone and `joined(new, kept)` is the whole. What is read of a
    history that is not all there is not kept."""
    here, shallow = (git(root, "rev-parse", "HEAD", "--is-shallow-repository").split() + ["", ""])[:2]
    if shallow != "false":
        return read(here)
    at, kept = spec_page_kept.read(root, what, by) or (None, None)
    if at == here:
        return kept
    follows = at and git(root, "rev-list", "--count", "%s..%s" % (here, at)).strip() == "0"
    found = joined(read("%s..%s" % (at, here)), kept) if follows else read(here)
    spec_page_kept.write(root, what, by, [here, found])
    return found


def moved_on(new, old):
    """{a path: what became of it, None when it was deleted} of a history, `new` that of its newer commits."""
    return {**new, **{path: now and new.get(now, now) for path, now in old.items()}}


class Code:
    """The Python files as they stand, listed once for each Code."""

    def __init__(self, root, memory):
        self.root, self.memory = Path(root), memory
        self.names = None       # {the path from the top of the repository: the artifact name}

    def files(self):
        """{the artifact name: the file} of each tracked Python file that is there, a link to another file not one."""
        if self.names is None:
            self.names, self.found = {}, {}
            if "python" not in self.memory:
                self.memory["python"] = spec_page_kept.read(self.root, "python", BY) or {}
            before, self.kept = self.memory["python"], {}
            prefix = git(self.root, "rev-parse", "--show-prefix").strip("\n")
            top = self.root.resolve().parents[prefix.count("/") - 1] if prefix else self.root.resolve()
            listed = [entry.split("\t", 1) for entry in
                      git(self.root, "ls-files", "-s", "-z", "--full-name", ":/").split("\0") if entry]
            for said, path in sorted(listed, key=lambda e: not e[1].startswith(prefix)):     # the context's own first
                name, file = path.removeprefix(prefix), top / path
                if said.startswith("100") and name not in self.found and self._python(said, file) and file.is_file():
                    self.names[path], self.found[name] = name, file
            if self.kept != before:     # those of the files git lists now alone, so that what is kept does not grow
                self.memory["python"] = self.kept
                spec_page_kept.write(self.root, "python", BY, self.kept)
        return self.found

    def _python(self, said, file):
        """Whether the file is a Python file; one of another ending is read again only when git says another of it."""
        if file.suffix == ".py":
            return True
        before, what = self.memory["python"], "%s\t%s" % (said, file)
        if what in before or file.is_file():
            self.kept[what] = before[what] if what in before else is_python(str(file))
        return self.kept.get(what, False)

    def named(self, name):
        """The artifact name of the Python file `name` identifies, or None."""
        return name if name in self.files() else self.names.get(name)

    def citing(self, name):
        """{a line of the Python file `name`: the items its last commit cites}, a line of no commit yet left out."""
        found = git(self.root, "blame", "--incremental", "-w", "-M", "--", str(self.files()[name]))
        spans = [(int(at), int(count), commit) for commit, at, count in BLAMED.findall(found)]
        commits = sorted({commit for _, _, commit in spans if commit.strip("0")})
        said = git(self.root, "log", "--no-walk", "--format=%H%x00" + CITED, *commits, "--") if commits else ""
        items = {row[:row.index("\0")]: cited(row[row.index("\0") + 1:]) for row in said.split("\n") if row}
        return {at + n: items[commit] for at, count, commit in spans if commit in items for n in range(count)}

    def changed(self, item):
        """The artifact name of each Python file there is now that a commit citing `item` changed, in order."""
        self.files()
        head, kept = git(self.root, "rev-parse", "HEAD").strip(), self.memory.get("changed")
        if kept is None or kept[0] != head:
            kept = self.memory["changed"] = (head, *logged(self.root, "changed", BY, self._log, self._joined))
        _, touched, moved = kept
        present = set()
        for path in touched.get(item, ()):
            seen = set()        # a commit of a branch made beside the move, read before it
            while path not in self.names and path not in seen and moved.get(path):
                seen.add(path)
                path = moved[path]
            present.add(self.names.get(path))
        return sorted(present - {None})

    @staticmethod
    def _joined(new, old):
        """What `_log` reads of the commits of `new` and the older ones of `old` together."""
        (touched, moved), (before, renamed) = new, old
        for item, paths in before.items():
            touched[item] = sorted({*touched.get(item, ()), *(moved.get(path, path) for path in paths)} - {None})
        return [touched, moved_on(moved, renamed)]

    def _log(self, commits):
        """[{an item: the paths its commits changed, each as it was last named, no deleted one}, {a path: the one it was
        moved to, None when it was deleted}] of the commits `commits`, read from the newest to the oldest, so that what
        became of a path is known before the commits that changed it."""
        touched, moved = {}, {}
        out = git(self.root, "log", "--topo-order", "-M", "-l0", "--name-status", "-z", "--format=%x1e" + CITED,
                  commits, "--") if commits else ""
        for entry in out.split("\x1e")[1:]:
            trailers, _, rest = entry.partition("\0")
            items, words, became = cited(trailers), iter(rest.lstrip("\n").split("\0")), {}
            for status in filter(None, words):
                path = next(words)
                if status[0] in "RC":
                    old, path = path, next(words)
                    if status[0] == "R":
                        became[old] = moved.get(path, path)
                elif status == "D":
                    became[path] = None
                for item in items:
                    touched.setdefault(item, set()).add(moved.get(path, path))
            moved.update(became)
        return [{item: sorted(paths - {None}) for item, paths in touched.items()}, moved]
