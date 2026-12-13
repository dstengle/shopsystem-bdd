"""Prepare a release of the plugin: the mechanical part of the skill releasing-the-plugin (i1392, quote-258).

Run in shopfloor/, before the release is committed and tagged:

    python3 release/prepare.py <version> --title "<title>" [--upgrade "<text>"] [--note "<paragraph>" ...]

It writes, changing nothing when it refuses:

- plugin/CHANGELOG.md: the content under `## Unreleased` put under `## <version>: <title>`, the Unreleased heading
  left empty above it, and the release's link in the Line/Releases index (a new row for a new line, else first in
  its line's row), its anchor as GitHub writes it;
- plugin/docs/upgrading.md: for a new line, a `## From <previous line> to <line>` section, newest first, opened with
  `--upgrade`'s text or "No upgrade step of its own", then each `--note`; for a patch, each `--note` at the end of its
  line's section;
- the version moved from plugin.json's in each file of MOVED.

It refuses a graph the plugin ships (`plugin/graphs/`) that its audit, `shop spec shipped graph <operation> --check`,
fails, an empty `## Unreleased`, a version not above plugin.json's, and a file of MOVED where the old version is
missing. One `outcome:` line; it exits 1 on a refusal, else 0. This is the shop's own release tooling, kept outside
plugin/ so it is never published (as release/publish.py is)."""
import argparse
import json
import pathlib
import re
import subprocess
import sys

MANIFEST = "plugin/.claude-plugin/plugin.json"
CHANGELOG = "plugin/CHANGELOG.md"
UPGRADING = "plugin/docs/upgrading.md"
GRAPHS = "plugin/graphs"
SHOP_CI = "plugin/scripts/shop-ci"     # which exits by the outcome the command said
MOVED = (MANIFEST, "plugin/docs/recipes.md", "plugin/docs/reference/commands.md",
         "plugin/docs/examples/notes-cli/.shop/plugin-version")
NO_STEP = ('**No upgrade step of its own.** Update the plugin (`/plugin`), restart the session and type "Upgrade this '
           'repository\nto the new plugin." The upgrade records the release; your repository is read as it is.')
INDEX_RULE = "|---|---|"


class Refused(Exception):
    """Why a release is not prepared; nothing has changed."""


def parsed(version):
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise Refused("version %s is not <major>.<minor>.<patch>" % version)
    return tuple(int(part) for part in version.split("."))


def line_of(version):
    return ".".join(version.split(".")[:2])


def anchor(heading):
    """The anchor GitHub writes for a heading's text: lower case, punctuation dropped, spaces as hyphens."""
    kept = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return kept.replace(" ", "-")


def released(text, version, title):
    """CHANGELOG.md with ## Unreleased's content under the release's heading and its index link."""
    lines = text.split("\n")
    if "## Unreleased" not in lines:
        raise Refused("%s has no ## Unreleased heading" % CHANGELOG)
    start = lines.index("## Unreleased")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    if not any(line.strip() for line in lines[start + 1:end]):
        raise Refused("%s's ## Unreleased is empty" % CHANGELOG)
    heading = "## %s: %s" % (version, title)
    lines[start + 1:start + 1] = ["", heading]
    link = "[%s](#%s)" % (version, anchor(heading[3:]))
    if INDEX_RULE not in lines:
        raise Refused("%s has no Line/Releases index" % CHANGELOG)
    rule = lines.index(INDEX_RULE)
    row = "| %s | " % line_of(version)
    if lines[rule + 1].startswith(row):
        lines[rule + 1] = row + link + " · " + lines[rule + 1][len(row):]
    else:
        lines.insert(rule + 1, row + link + " |")
    return "\n".join(lines)


def upgraded(text, previous, version, upgrade, notes):
    """upgrading.md with the release's section, or its notes at the end of its line's section for a patch."""
    lines = text.split("\n")
    paragraphs = [p for note in notes for p in ("", note)]
    first = next((i for i, line in enumerate(lines) if line.startswith("## From ")), None)
    if first is None:
        raise Refused("%s has no ## From section" % UPGRADING)
    if line_of(previous) != line_of(version):
        section = ["## From %s to %s" % (line_of(previous), line_of(version)), "", upgrade or NO_STEP] + paragraphs
        lines[first:first] = section + [""]
        return "\n".join(lines)
    if upgrade:
        raise Refused("--upgrade opens a new line's section; %s is a patch of %s" % (version, line_of(version)))
    if not paragraphs:
        return text
    if not lines[first].endswith(" to %s" % line_of(version)):
        raise Refused("%s's newest section is not of line %s" % (UPGRADING, line_of(version)))
    end = next((i for i in range(first + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    while end > first + 1 and not lines[end - 1].strip():
        end -= 1
    lines[end:end] = paragraphs
    return "\n".join(lines)


def moved(text, old, new, path):
    pattern = r"(?<![\d.])%s(?![\d])" % re.escape(old)
    if not re.search(pattern, text):
        raise Refused("%s does not name the old version %s" % (path, old))
    return re.sub(pattern, new, text)


def audited(context):
    """Refused unless each graph the plugin ships is the one its specification declares now (graphs r82)."""
    for path in sorted((context / GRAPHS).glob("*.json")):
        done = subprocess.run([sys.executable, SHOP_CI, "spec", "shipped", "graph", path.stem, "--check"], cwd=context,
                              capture_output=True, text=True)
        if done.returncode:
            said = (done.stderr or done.stdout).strip().splitlines() or ["exit %d" % done.returncode]
            raise Refused("the audit of %s/%s: %s" % (GRAPHS, path.name, said[0]))


def prepare(context, version, title, upgrade=None, notes=()):
    """Every file of the release written in `context`, or Refused with nothing written; the files written."""
    context = pathlib.Path(context)
    audited(context)
    previous = json.loads((context / MANIFEST).read_text())["version"]
    if parsed(version) <= parsed(previous):
        raise Refused("version %s is not above plugin.json's %s" % (version, previous))
    if not title.strip():
        raise Refused("the release's title is empty")
    texts = {path: (context / path).read_text() for path in {*MOVED, CHANGELOG, UPGRADING}}
    written = {CHANGELOG: released(texts[CHANGELOG], version, title.strip()),
               UPGRADING: upgraded(texts[UPGRADING], previous, version, upgrade, notes)}
    for path in MOVED:
        written[path] = moved(texts[path], previous, version, path)
    changed = [path for path in sorted(written) if written[path] != texts[path]]
    for path in changed:
        (context / path).write_text(written[path])
    return previous, changed


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prepare a release of the plugin.")
    parser.add_argument("version")
    parser.add_argument("--title", required=True, help="the release's title, after '<version>: '")
    parser.add_argument("--upgrade", help="the text opening a new line's upgrading section")
    parser.add_argument("--note", action="append", default=[], help="a paragraph of the upgrading section")
    args = parser.parse_args(argv)
    try:
        previous, changed = prepare(pathlib.Path.cwd(), args.version, args.title, args.upgrade, args.note)
    except Refused as why:
        print("outcome: refused: %s" % why)
        return 1
    print("outcome: prepared %s from %s: %s" % (args.version, previous, ", ".join(changed)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
