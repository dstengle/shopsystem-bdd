"""The reason `shop spec logic` gives for a clash of two lines on one trigger that both halt the request (fail it), or
both change nothing, where only one of them also keeps a thing: it names the line that keeps it, in either order of
the two lines, and the command never ends broken (i1794)."""
import shutil

import pytest
import shop_run
import toolchain
from plumbing import layout, plugin_home

FIXTURE = layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model"
HALT = "If the person lists the notes, then the notes service shall fail the request%s."
QUIET = "If the person lists the notes, then the notes service shall change nothing%s."
KEEPS = " and keep a tag"
NOT_KEEPS = " and not keep a tag"


@pytest.fixture(scope="module", autouse=True)
def tools():
    toolchain.require()


def logic(tmp_path, *lines):
    """`spec logic` on the fixture with `lines` (r10, r11) added in one group: (its exit, its output)."""
    root = tmp_path / "ctx"
    shutil.copytree(FIXTURE, root)
    cap = layout.located(root).capability("notebook")
    cap.write_text(cap.read_text() + "\n### [g10] Added\n" + "".join(
        "- [r%d] %s\n" % (n, line) for n, line in enumerate(lines, 10)))
    done = shop_run.run("spec", "--root", root, "logic")
    return done.returncode, done.stdout + done.stderr


@pytest.mark.parametrize("first, second, halts, keeps", [
    (KEEPS, "", "r11", "r10"),
    ("", KEEPS, "r10", "r11"),
    (KEEPS, NOT_KEEPS, "r11", "r10"),
    (NOT_KEEPS, KEEPS, "r10", "r11"),
])
def test_two_failures_only_one_keeping_a_thing_name_the_one_that_keeps_it(tmp_path, first, second, halts, keeps):
    code, out = logic(tmp_path, HALT % first, HALT % second)
    assert "Traceback" not in out and "StopIteration" not in out, out
    assert code == 1 and 'L1 notebook#r10 and #r11 clash: on "the person lists the notes", ' in out, out
    assert "%s fails the request and %s obliges the notes service to keep a tag, which cannot both happen" % (
        halts, keeps) in out, out


@pytest.mark.parametrize("first, second, said", [
    (KEEPS, "", "r10 obliges the notes service to keep a tag and r11 changes nothing"),
    ("", KEEPS, "r10 changes nothing and r11 obliges the notes service to keep a tag"),
])
def test_two_lines_changing_nothing_only_one_keeping_a_thing_name_the_one_that_keeps_it(tmp_path, first, second,
                                                                                        said):
    code, out = logic(tmp_path, QUIET % first, QUIET % second)
    assert "Traceback" not in out and "StopIteration" not in out, out
    assert code == 1 and said in out, out
