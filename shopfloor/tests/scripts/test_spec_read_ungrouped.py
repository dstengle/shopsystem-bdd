"""spec_read_ungrouped: a requirement under its own heading `### [r<n>] <title>` read as a group of one, its malformed
forms reported by line, and `spec check`'s rules of a group held to it (i1759)."""
import json

import pytest
import shop_run
import spec_grouped
import spec_read
import toolchain
from plumbing import layout, plugin_home
from test_model_spec import COMMIT, INDEX, START, WQ, codified, generated
from test_spec_read import HEAD, read

FIRST = len(HEAD.splitlines()) + 1        # the number of a body's first line, which is blank


def test_a_requirement_alone_is_a_group_of_one(tmp_path):
    cap = read(tmp_path, body="\n### [r1] A queue is printed\n\n`work` shall\nprint the queue.\nserves: keep-a-queue\n\n"
                              "```given\nthe file `a.md` holds:\n  one\n```\n\n### [r2] Another\nIt shall stop.\n")
    assert cap.problems == []
    first, second = cap.groups
    assert (first.id, first.title, first.serves) == ("r1", "A queue is printed", ["keep-a-queue"])
    assert first.requirements == [spec_read.Requirement("r1", "`work` shall print the queue.", FIRST + 3)]
    assert first.given == [("the file `a.md` holds:", spec_read.Block("docstring", ["one"]))]
    assert [r.id for r in second.requirements] == ["r2"]


def test_its_malformed_forms_are_reported_by_line(tmp_path):
    cap = read(tmp_path, body="\n### [r1] No line\n### [r2] Two\nOne line.\n\nAnother.\n### [r2] Again\nA line.\n"
                              "### [r9] Retired\nA line.\n")
    assert cap.problems == [
        f"{FIRST + 1}: r1 has no requirement",
        f"{FIRST + 5}: r2 has text after its line",
        f"{FIRST + 6}: r2 appears a second time",
        f"{FIRST + 8}: r9 is retired",
    ]


def test_a_capability_of_both_forms_is_still_in_groups(tmp_path):
    path = layout.located(tmp_path).capability("work-queue")
    path.parent.mkdir(parents=True)
    path.write_text(codified("work-queue", ["### [g1] A group", "- [r1] " + START, "", "### [r2] Alone", COMMIT]))
    assert spec_grouped.found(tmp_path) == ["work-queue"]
    with pytest.raises(spec_grouped.Grouped, match="work-queue"):
        spec_grouped.refuse(tmp_path, "spec check")


def test_the_rules_of_a_group_hold_of_it(tmp_path):
    toolchain.require()
    lay = layout.located(tmp_path)
    for path, text in ((lay.index, INDEX), (lay.restated, "{}"), (lay.feature("wq"), generated("wq", ("r1", []))),
                       (lay.capability("wq"), codified("wq", ["### [r1] Start", START, "", "### [r2] Commit", COMMIT]))):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    done = shop_run.run(plugin_home.script("spec"), "--root", tmp_path, "check", "--json")
    found = json.loads(done.stdout)["content"]
    rows = {code: [args for name, args in found["violations"] if name == code]
            for code in ("v_s1", "v_s3", "v_s4", "v15d")}
    q2 = WQ + "#r2"
    assert rows == {"v_s1": [], "v_s3": [[q2]], "v_s4": [], "v15d": []}, done.stdout
