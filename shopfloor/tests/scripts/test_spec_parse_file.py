"""`spec parse --file` (b620): a relative path is read under --root, with `--item` too, an absolute one as given; a
file that does not exist, a folder and a file that is no text are refused, naming the file."""
import json
import pathlib
import shutil
import sys

import pytest
import shop_run

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import toolchain

REPO = pathlib.Path(__file__).resolve().parents[2]
FIXTURE = REPO / "tests" / "scripts" / "fixtures" / "codified-2"
LINE = "When sessions write a file, `work` shall print the file."
SHELF = "When a session ends a stage, `work` shall print a shelf."
ITEM = """---
id: item/bounded-context/example.org/fixture/b1
kind: item
status: ready
provenance: own
value: high-value
urgency: medium-urgency
size: small
depends_on: []
---

# Shelves

## Notes

Shelves.

## Requirements

### thing

- **shelf** (noun): a place a stage's files are kept until it is ended. Plural: shelves.
"""


@pytest.fixture
def root(tmp_path):
    """A codified-2 context with the item b1, in a folder that is not the working directory."""
    toolchain.require()
    ctx = tmp_path / "ctx"
    shutil.copytree(FIXTURE, ctx)
    (ctx / ".shop" / "backlog").mkdir(parents=True, exist_ok=True)
    (ctx / ".shop" / "backlog" / "b1.md").write_text(ITEM)
    thing = ctx / "spec" / "capabilities" / "thing.md"
    thing.parent.mkdir(exist_ok=True)
    thing.write_text("---\nid: capability/x/thing\nlanguage: codified-2\nretired: []\n---\n\n# thing\n\n## Behaviour\n\n"
                     "### [g1] one\n- [r1] %s\n" % LINE)
    (ctx / "lines.txt").write_text(LINE + "\n")
    return ctx


def parse(root, *args, cwd=None):
    return shop_run.run("spec", "--root", root, "parse", *args, cwd=cwd or root.parent, timeout=300)


ITEMS = ([], ["--item", "b1"])


@pytest.mark.parametrize("item", ITEMS)
def test_a_relative_file_is_read_under_the_root(root, item):
    done = parse(root, "--file", "spec/capabilities/thing.md", *item)
    assert done.returncode == 0 and ": When NoPre" in done.stdout, done.stdout + done.stderr


@pytest.mark.parametrize("item", ITEMS)
def test_a_root_that_is_relative_too_and_a_file_outside_spec_are_read(root, item):
    done = shop_run.run("spec", "--root", "ctx", "parse", "--file", "lines.txt", *item, cwd=root.parent, timeout=300)
    assert done.returncode == 0 and done.stdout.startswith("1: When NoPre"), done.stdout + done.stderr


@pytest.mark.parametrize("item", ITEMS)
def test_an_absolute_file_is_read_as_given(root, item):
    outside = root.parent / "outside.txt"
    outside.write_text(LINE + "\n")
    for path in (outside, root / "spec" / "capabilities" / "thing.md"):
        done = parse(root, "--file", str(path), *item)
        assert done.returncode == 0 and "When NoPre" in done.stdout, done.stdout + done.stderr


def test_a_relative_file_under_the_root_is_read_with_the_items_lay(root):
    thing = root / "spec" / "capabilities" / "thing.md"
    thing.write_text(thing.read_text().replace(LINE, SHELF))
    done = parse(root, "--file", "spec/capabilities/thing.md")
    assert done.returncode == 1 and "does not parse at shelf" in done.stdout, done.stdout + done.stderr
    done = parse(root, "--file", "spec/capabilities/thing.md", "--item", "b1")
    assert done.returncode == 0 and "When NoPre" in done.stdout, done.stdout + done.stderr


def refused(done, why):
    assert done.outcome == "refused" and not done.stdout, done.stdout + done.stderr
    assert done.stderr == "spec: --file: %s\n" % why


@pytest.mark.parametrize("item", ITEMS)
@pytest.mark.parametrize("name", ["no-such-file.md", "spec/capabilities/none.md", "lines.txt/none.md"])
def test_a_missing_file_is_refused_naming_it(root, name, item):
    refused(parse(root, "--file", name, *item), "no file %s" % name)


@pytest.mark.parametrize("item", ITEMS)
def test_a_missing_absolute_file_is_refused_naming_it(root, item):
    path = root.parent / "none.md"
    refused(parse(root, "--file", str(path), *item), "no file %s" % path)


def test_a_file_of_the_working_directory_is_not_read_for_one_the_root_has_not(root):
    (root.parent / "near.txt").write_text(LINE + "\n")
    refused(parse(root, "--file", "near.txt"), "no file near.txt")


@pytest.mark.parametrize("item", ITEMS)
def test_a_folder_is_refused_naming_it(root, item):
    refused(parse(root, "--file", "spec/capabilities", *item), "spec/capabilities is a folder, not a file")


@pytest.mark.parametrize("item", ITEMS)
def test_a_file_that_is_no_text_is_refused_naming_it(root, item):
    (root / "spec" / "capabilities" / "picture.md").write_bytes(b"\x89PNG\xff\xfe\x00")
    refused(parse(root, "--file", "spec/capabilities/picture.md", *item), "spec/capabilities/picture.md is no text")


def test_the_refusal_is_the_envelopes_and_names_the_file(root):
    done = parse(root, "--file", "none.md", "--json")
    envelope = json.loads(done.stdout)
    assert envelope["outcome"] == "refused"
    assert envelope["errors"] == [{"reason": "no such file", "names": ["parameter:file"]}]
