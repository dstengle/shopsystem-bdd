"""tools code-map: the rows of the context's code map that contain any text of a lookup, each whole and in the map's
order, and each Python file a text identifies that no row describes (code-analysis r29-r33, i1783)."""
import fnmatch
import os
import re
import subprocess

from plumbing import layout
from plumbing.shop_refused import Refused
from tools_size import is_python

NO_ROW = "no row"
RULE = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")     # the line between a table's head and its rows


def rows(text):
    """The rows of the tables of a code map, in its order: each line of a table below its head."""
    found, within = [], False
    for line in text.splitlines():
        if not line.startswith("|"):
            within = False
        elif RULE.match(line):
            within = True
        elif within:
            found.append(line)
    return found


def patterns(row):
    """The paths the file cell of a row names, a `<placeholder>` read as `*`."""
    cell = re.split(r"(?<!\\)\|", row)[1]
    return [re.sub(r"<[^>]+>", "*", path.rstrip("/")) for path in re.findall(r"`([^`]+)`", cell)]


def described(path, named):
    """Whether one of the paths `named` is the Python file `path`, a pattern of it or a folder it is in. A map may
    name a file from a folder below the context folder (`scripts/x.py` of `plugin/scripts/x.py`), so each tail of the
    path is tried."""
    parts = path.split("/")
    tails = ["/".join(parts[n:]) for n in range(len(parts))]
    return any(fnmatch.fnmatchcase(tail, name) or fnmatch.fnmatchcase(tail, name + "/*")
               for tail in tails for name in named)


def identified(folder, lookup):
    """The Python files of the context folder, one not yet committed included, whose path or file name is a text of
    the lookup."""
    done = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=folder,
                          capture_output=True, text=True)
    paths = sorted({path for path in done.stdout.split("\0") if path})
    return [path for path in paths if any(("/" + path).endswith("/" + text) for text in lookup if text)
            and os.path.isfile(os.path.join(folder, path)) and is_python(os.path.join(folder, path))]


def cmd_code_map(args):
    place = layout.located(args.root)
    if not place.code_map.is_file():
        raise Refused("this context keeps no code map {names}", reason="code map missing",
                      names=["code map:%s" % place.relative(place.code_map)])
    held = rows(place.code_map.read_text(encoding="utf-8"))
    said = [row for row in held if any(text in row for text in args.lookup)]
    named = [name for row in held for name in patterns(row)]
    said += ["%s: %s" % (path, NO_ROW) for path in identified(place.folder, args.lookup) if not described(path, named)]
    print("\n".join(said or [NO_ROW]))
    return 0
