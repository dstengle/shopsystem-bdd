"""The tutorial skill's steps (b869, quote-116): docs/tutorial-steps.json names each section of docs/tutorial.md that
holds a step, every numbered one among them, in order, with the page's You type; walked section by section in a folder
of its own (docs_tutorial), each step's check, run by scripts/tutorial_hook as /tutorial runs it, fails before its
section is walked and passes after, advancing .tutorial/state.json, so the sections' blocks run in order, the steps'
solutions, are the tutorial's end-to-end test again. The hook's `status`, the SessionStart line, names the step a
state.json has reached, and prints nothing in a folder without one; whatever goes wrong, it exits 0 silently."""
import json
import re
import subprocess
import sys

import docs_tutorial
import toolchain
from docs_testing import HOME
from plumbing import plugin_home

PAGE = "docs/tutorial.md"
MANIFEST = json.loads((plugin_home.DOCS / "tutorial-steps.json").read_text(encoding="utf-8"))
HOOK = plugin_home.script("tutorial_hook")
NUMBERED = re.compile(r"^\d+\. ")


def hook(folder, *args, env=None):
    done = subprocess.run([sys.executable, "-S", str(HOOK), *args], cwd=folder, env=env, capture_output=True,
                          text=True, timeout=900)
    return done.returncode, done.stdout, done.stderr


def state(folder):
    return json.loads((folder / ".tutorial" / "state.json").read_text())["step"]


def test_the_manifest_names_each_section_of_the_page_with_a_step_in_order_with_its_you_type():
    page = docs_tutorial.sections((HOME / PAGE).read_text(encoding="utf-8"))
    walked = [(heading, say) for heading, say, steps in page if steps]
    assert MANIFEST["page"] == PAGE
    assert [(s["heading"], s["say"]) for s in MANIFEST["steps"]] == walked
    numbered = [heading for heading, _, _ in page if NUMBERED.match(heading)]
    assert numbered and [h for h, _ in walked if NUMBERED.match(h)] == numbered
    for step in MANIFEST["steps"]:
        assert step["check"]["run"].split()[0] in docs_tutorial.TOOLS and step["check"]["expect"], step


def test_each_step_s_check_fails_before_its_section_is_walked_and_passes_after(tmp_path):
    toolchain.require()
    env = docs_tutorial.environment(tmp_path)
    folder = tmp_path / "notes"
    folder.mkdir()
    assert hook(folder, "start", env=env)[0] == 0 and state(folder) == 0
    walked = {heading: steps for heading, _, steps in docs_tutorial.sections((HOME / PAGE).read_text("utf-8"))}
    pull = None
    for k, step in enumerate(MANIFEST["steps"]):
        code, out, _ = hook(folder, "check", env=env)
        assert code == 0 and "is not done yet" in out and state(folder) == k, "%s passed before it was walked:\n%s" % (
            step["heading"], out)
        pull = docs_tutorial.walk_steps(PAGE, walked[step["heading"]], folder, env, pull)
        code, out, _ = hook(folder, "check", env=env)
        assert code == 0 and "is done" in out and state(folder) == k + 1, "%s failed after it was walked:\n%s" % (step["heading"], out)
    assert docs_tutorial.run(folder, "git status --porcelain", env) == (0, [])
    assert "all %d steps done" % len(MANIFEST["steps"]) in hook(folder, "status")[1]


def test_the_status_names_the_step_reached_and_how_to_go_on(tmp_path):
    (tmp_path / ".tutorial").mkdir()
    (tmp_path / ".tutorial" / "state.json").write_text(json.dumps({"step": 2}))
    code, out, err = hook(tmp_path, "status")
    assert (code, err) == (0, "")
    assert MANIFEST["steps"][2]["heading"] in out and "step 3 of %d" % len(MANIFEST["steps"]) in out
    assert "/tutorial" in out


def test_the_status_prints_nothing_without_a_state(tmp_path):
    assert hook(tmp_path, "status") == (0, "", "")


def test_the_hook_exits_0_silently_on_a_broken_state(tmp_path):
    (tmp_path / ".tutorial").mkdir()
    (tmp_path / ".tutorial" / "state.json").write_text("{not json")
    assert hook(tmp_path, "status") == (0, "", "")
    assert hook(tmp_path, "check") == (0, "", "")


def test_the_start_keeps_the_state_out_of_git(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    assert hook(tmp_path, "start")[0] == 0 and state(tmp_path) == 0
    assert subprocess.run(["git", "status", "--porcelain"], cwd=tmp_path, capture_output=True,
                          text=True).stdout == ""
