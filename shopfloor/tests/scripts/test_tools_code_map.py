"""shop tools code-map (code-analysis r29-r33, i1783): what a row of the map is, which Python file a row describes, by a
pattern, a folder or a path from a folder below the context folder, and which a lookup text identifies."""
import subprocess

import pytest
import shop_run
from plumbing import layout, plugin_home

import tools_code_map

SCRIPT = plugin_home.script("tools")
MAP = """# Code map

| not a table |

| File | Concern |
|---|---|
| `scripts/zebra.py`, `scripts/yak.py` | the `File` cell names two |
| `helpers/<animal>_world.py` | a world each |
| `kept/` | a folder |
"""


@pytest.fixture
def context(tmp_path):
    """A context folder with the code map MAP and Python files of it, none committed."""
    place = layout.default(tmp_path.resolve())
    place.code_map.parent.mkdir(parents=True)
    place.code_map.write_text(MAP)
    for path in ("plugin/scripts/zebra.py", "helpers/cat_world.py", "kept/in/deep.py", "bare.py", "notes.txt"):
        (place.folder / path).parent.mkdir(parents=True, exist_ok=True)
        (place.folder / path).write_text("x = 1\n")
    subprocess.run(["git", "init", "-q"], cwd=place.folder, check=True)
    return place.folder


def searched(context, *texts):
    done = shop_run.run(SCRIPT, "code-map", *texts, "--root", str(context), cwd=context.parent)
    assert done.gave("done"), done.stdout + done.stderr
    return done.stdout.splitlines()


def test_the_rows_are_the_lines_of_a_table_below_its_head():
    assert tools_code_map.rows(MAP) == MAP.splitlines()[6:]


def test_a_row_found_by_two_texts_is_printed_once_in_the_order_of_the_map(context):
    assert searched(context, "world", "yak", "zebra") == MAP.splitlines()[6:8]


def test_the_head_of_the_table_is_no_row(context):
    assert searched(context, "Concern") == ["no row"]


@pytest.mark.parametrize("text", ["cat_world.py", "deep.py", "kept/in/deep.py", "plugin/scripts/zebra.py"])
def test_a_file_a_pattern_a_folder_or_a_shorter_path_describes_is_not_named_as_without_a_row(context, text):
    assert searched(context, text) == ["no row"]


@pytest.mark.parametrize("text", ["bare.py", "notes.txt", "are.py"])
def test_only_the_whole_name_of_a_python_file_identifies_it(context, text):
    assert searched(context, text) == ["bare.py: no row" if text == "bare.py" else "no row"]


def test_a_file_without_a_row_is_named_after_the_rows_found(context):
    assert searched(context, "bare.py", "yak") == [MAP.splitlines()[6], "bare.py: no row"]
