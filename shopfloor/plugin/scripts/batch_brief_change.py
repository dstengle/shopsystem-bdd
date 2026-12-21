"""The change a review reads, less what a reviewer does not read (i1781): `change.diff`, each commit's patch and each
base merge's resolution, as git writes them but for two kinds of file (`text`). A generated file is one line, its path
with its added and removed line counts: a feature, the work structure page, and a file of the spec corpus in a context
that keeps the test of it. A changed Markdown file whose lines are long, as a code map's rows are, shows its changed
words, `[-removed-]` and `{+added+}`, with the start of their line and no neighbouring line. `checks` gives the check
that says each changed kind of generated file is up to date, which the brief runs. Every path is the layout's or
plugin_home's."""
import re
from collections import namedtuple
from pathlib import Path

from batch_git import git
from plumbing import layout, plugin_home

LONG = 400      # a Markdown file is shown by words when a line of its plain diff is longer
NEAR = 60       # the characters of unchanged text kept beside a changed word, and at the start of its line
GENERATED = "generated:"
SPACING = "(only spacing changed)"
CORPUS_TEST = "test_corpus_spec.py"
MARKS = {"+": "{+%s+}", "-": "[-%s-]"}

# `holds(path)` of a path in the context folder; `known` finds its check among a brief's commands; `check` is that check
Kind = namedtuple("Kind", "holds known check")


def _shop(tree):
    """The `shop` that checks the context folder `tree`: its own, as a path from it, where it keeps the plugin, so a
    generator the batch changes judges what it generates; else the one of the scripts running."""
    own = plugin_home.in_tree(tree, plugin_home.script("shop"))
    if plugin_home.plugin_folder(tree) is not None and own.is_file():
        return own.relative_to(Path(tree)).as_posix()
    return str(plugin_home.script("shop"))


def kinds(tree):
    """The kinds of generated file the context folder `tree` keeps, each with its check."""
    lay, shop = layout.located(tree), _shop(tree)
    corpus, page = (plugin_home.in_tree(tree, p) for p in (
        plugin_home.SPEC_CORPUS, plugin_home.DOCS / "work-structure.md"))
    found = [Kind(lambda p: p.parent == lay.features and p.suffix == ".feature",
                  re.compile(r"\bfeatures(\.py)? generate --check(?!\S)"),
                  "python3 %s features generate --check" % shop)]
    test = lay.script_tests / CORPUS_TEST
    if test.is_file():
        found.append(Kind(lambda p: p.parent == corpus and p.suffix == ".md" and p.name != "README.md",
                          re.compile(re.escape(CORPUS_TEST)),
                          "python3 -m pytest -q -n 0 %s" % lay.relative(test)))
    found.append(Kind(lambda p: p == page, re.compile(r"\bspec(\.py)? show work --check(?!\S)"),
                      "python3 %s spec show work --check" % shop))
    return found


def _places(tree):
    """The pathspecs of the context folder less its shop folder."""
    lay = layout.located(tree)
    shop = lay.relative(lay.shop)
    return [".", *([] if shop.startswith("..") else [":(exclude)%s" % shop])]


def _changed(tree, of):
    """[(path from the git top, path in the context folder, added, removed)] of each file the change `of` touches."""
    prefix = git(tree, "rev-parse", "--show-prefix").stdout.strip()
    rows = git(tree, *of, "--numstat", "-z", "--no-renames", "--", *_places(tree)).stdout.split("\0")
    found = []
    for row in filter(str.strip, rows):
        added, removed, path = row.strip("\n").split("\t", 2)
        found.append((path, Path(tree) / path[len(prefix):], added, removed))
    return found


def _near(text, first, last):
    """An unchanged run of a line cut to what stands beside its changes; the start of the line is always kept."""
    if len(text) <= 2 * NEAR:
        return text
    head, tail = text[:NEAR].rsplit(" ", 1)[0], text[-NEAR:].split(" ", 1)[-1]
    return head + " …" + ("" if last else " " + tail)


def _line(runs):
    return "".join(MARKS[mark] % text if mark in MARKS else _near(text, at == 0, at == len(runs) - 1)
                   for at, (mark, text) in enumerate(runs))


def words(diff):
    """A file's `--word-diff=porcelain` as lines holding their changed words, each hunk's `@@` line kept."""
    out, runs, hunk, marked = [], [], False, True
    for line in diff.split("\n"):
        if line.startswith("@@ "):
            out += [] if marked else [SPACING]
            hunk, marked = True, False
            out.append(line)
        elif not hunk:
            out.append(line)
        elif line == "~":
            out.append(_line(runs))
            runs = []
        elif line[:1] in (" ", "+", "-"):
            runs.append((line[0], line[1:]))
            marked = marked or line[0] in MARKS
        elif line:
            out.append(line)        # `\ No newline at end of file`
    out += [_line(runs)] if runs else []
    out += [] if marked else [SPACING]
    return "\n".join(out).rstrip("\n") + "\n"


def text(tree, *of):
    """The change `of`, a git command that writes a diff (`diff <range>`, `show --format= <commit>`), in the context
    folder `tree`: its generated files' lines, then its Markdown files of long lines by words, then the rest as git
    writes it."""
    held, listed, by_words, apart = kinds(tree), [], [], []
    modified = set(git(tree, *of, "--name-only", "-z", "--no-renames", "--diff-filter=M", "--",
                       *_places(tree)).stdout.strip("\n").split("\0"))
    for path, place, added, removed in _changed(tree, of):
        if any(kind.holds(place) for kind in held):
            listed.append("%s %s +%s -%s\n" % (GENERATED, path, added, removed))
        elif place.suffix == ".md" and path in modified:
            only = ["--", ":(top,literal)%s" % path]
            if max(map(len, git(tree, *of, *only).stdout.splitlines()), default=0) <= LONG:
                continue
            by_words.append(words(git(tree, *of, "--no-color", "--no-ext-diff", "-U0", "--word-diff=porcelain",
                                      *only).stdout))
        else:
            continue
        apart.append(":(top,exclude,literal)%s" % path)
    rest = git(tree, *of, "--", *_places(tree), *apart).stdout
    return "".join(listed + by_words) + rest


def checks(tree, forked_from, given):
    """The check of each kind of generated file changed since `forked_from` that is not among the commands `given`;
    none for a folder outside a git repository, which has no change."""
    if not Path(tree).is_dir() or layout.top_level(tree) is None:
        return []
    paths = [place for _, place, _, _ in _changed(tree, ("diff", "%s..HEAD" % forked_from))]
    return [kind.check for kind in kinds(tree)
            if any(map(kind.holds, paths)) and not any(kind.known.search(c) for c in given)]
