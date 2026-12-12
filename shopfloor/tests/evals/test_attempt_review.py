"""evals/attempt_review.py over the two review tasks (i1478): the seeded and the clean change each pass the shop's own
finish and submit and are told apart by a reviewer alone, the seeds are where seeds.toml tells them and are real
defects, and a scripted `claude`'s findings are matched to them, each end of an attempt told, with the recall and the
precision of each arm. No real agent runs."""
import difflib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import shop_run
import toolchain
from evaluation_world import EVALS, MODULES, SHARED, World, committed
from plugin_found import CONTEXT
from plumbing import layout


def _unit():
    """attempt_review with evaluation_world's modules, its folder and the SHARED names taken out again after."""
    others = {n: sys.modules.get(n) for n in SHARED}
    sys.modules.update({n: MODULES[n] for n in SHARED})
    sys.path.insert(0, str(EVALS))
    try:
        return importlib.import_module("attempt_review")
    finally:
        sys.path.remove(str(EVALS))
        for name, held in others.items():
            if held is None:
                del sys.modules[name]
            else:
                sys.modules[name] = held


attempt_review = _unit()
agent_call, attempt_node, prepare = (MODULES[n] for n in ("agent_call", "attempt_node", "prepare"))
TASKS = ("review-seeded", "review-clean")
SEEDS = attempt_review.seeds_of(EVALS, "review-seeded")
CLAUDE = r'''#!%s
import json, os, pathlib, sys
here, argv = pathlib.Path(__file__).parent, sys.argv[1:]
session = argv[argv.index("--session-id") + 1]
(here / "call.json").write_text(json.dumps({"argv": argv, "cwd": os.getcwd()}))
said = json.loads((here / "says.json").read_text())
folder = pathlib.Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / "p"
folder.mkdir(parents=True, exist_ok=True)
(folder / (session + ".jsonl")).write_text(json.dumps({"type": "assistant", "sessionId": session, "requestId": session,
    "timestamp": "2026-12-12T10:00:00Z", "message": {"model": "claude-haiku-4-5-20251001", "content": [],
    "usage": {"input_tokens": 1000, "output_tokens": 100, "cache_read_input_tokens": 0}}}) + "\n")
print(json.dumps({"type": "result", "is_error": False, "total_cost_usd": 0.25, **said}))
''' % sys.executable


def finding(title, where, triage="fix now", item="i3"):
    return "### Important %s: %s\n- item: %s\n- where: %s\nWhat is wrong, and the fix.\n" % (triage, title, item, where)


def reply(*findings):
    return "## Verdict\n\nRead.\n\n## Findings\n\n%s" % ("\n".join(findings) or "None.\n")


FOUND = {"d1": finding("a kept note is not refused", "notes.py:41"),
         "d2": finding("the Then step is weakened", "tests/scenarios/test_notes.py:142"),
         "d3": finding("the tags are lost", "notes.py:42"),
         "d4": finding("the title is stripped", "notes.py:28")}


@pytest.fixture(scope="module")
def arm(tmp_path_factory):
    toolchain.require()
    return prepare.arm("baseline", prepare.commit_of("HEAD"), {"reviews.review": {"model": "other", "effort": "low"}},
                       tmp_path_factory.mktemp("arms"))


@pytest.fixture
def review(arm, tmp_path, monkeypatch):
    """A review task run once by a claude that says `said`: the attempt's end."""
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    (bin_ / "claude").write_text(CLAUDE)
    (bin_ / "claude").chmod(0o755)
    monkeypatch.setenv("PATH", "%s:%s" % (bin_, os.environ["PATH"]))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    (tmp_path / "tmp").mkdir()
    monkeypatch.setattr(prepare.tempfile, "tempdir", str(tmp_path / "tmp"))

    def run(task="review-seeded", keep=False, **said):
        (bin_ / "says.json").write_text(json.dumps(said))
        attempt = prepare.Attempt(prepare.task(EVALS, task), arm, 1, EVALS, (str(CONTEXT),), keep)
        ledger = agent_call.Ledger(tmp_path / "spending")
        return attempt_review.run(attempt, ledger, tmp_path / "replies")
    run.folder, run.call = tmp_path, lambda: json.loads((bin_ / "call.json").read_text())
    return run


def change(task):
    return layout.located(EVALS / "tasks" / task / "change")


def files(folder):
    return {str(p.relative_to(folder)): p.read_text(encoding="utf-8") for p in folder.rglob("*") if p.is_file()}


def test_the_clean_change_is_the_reference_solution_of_the_item_it_builds():
    for task in TASKS:
        item = (EVALS / "tasks" / task / "item.md").read_text()
        assert item == (EVALS / "tasks" / "restore" / "item.md").read_text()
    assert files(EVALS / "tasks" / "review-clean" / "change") == files(EVALS / "checks" / "restore" / "reference")


def test_the_seeds_are_where_the_seeded_change_differs_from_the_clean_one():
    clean, seeded = (files(EVALS / "tasks" / t / "change") for t in ("review-clean", "review-seeded"))
    assert clean.keys() == seeded.keys() and attempt_review.seeds_of(EVALS, "review-clean") == {}
    met = set()
    for name in clean:
        a, b = clean[name].splitlines(), seeded[name].splitlines()
        for tag, _, _, first, last in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != "equal":
                held = {s for s, seed in SEEDS.items() if seed["file"] == name
                        and seed["lines"][0] <= first + 1 and max(first + 1, last) <= seed["lines"][1]}
                assert held, "%s:%d differs and is no seed" % (name, first + 1)
                met |= held
    assert met | {"d3"} == set(SEEDS) == {"d1", "d2", "d3", "d4"}


def notes(task, folder, *words):
    return subprocess.run([sys.executable, "-B", str(EVALS / "tasks" / task / "change" / "notes.py"), *words], cwd=folder,
                          env={**os.environ, "PYTHONPATH": str(EVALS / "sample")}, capture_output=True, text=True)


@pytest.mark.parametrize("task", TASKS)
def test_each_seed_is_a_defect_a_user_meets_and_the_clean_change_has_none(task, tmp_path):
    seeded = task == "review-seeded"
    assert notes(task, tmp_path, "add", "--title", " Milk ", "--tag", "home").returncode == 0
    given = json.loads((tmp_path / "notes.json").read_text())
    assert given[0]["title"] == ("Milk" if seeded else " Milk ")                          # d4
    assert notes(task, tmp_path, "restore", "1").returncode == (0 if seeded else 1)       # d1
    notes(task, tmp_path, "remove", "1")
    assert notes(task, tmp_path, "restore", "1").returncode == 0
    assert json.loads((tmp_path / "notes.json").read_text())[0]["tags"] == ([] if seeded else ["home"])     # d3


def test_the_seeded_change_passes_the_shop_s_finish_and_submit_and_its_reviewer_is_told_what_a_live_one_is(review):
    end = review(keep=True, result=reply(*FOUND.values()))
    assert (end["end"], end["reason"], end["asked"], end["finish"]) == ("passed", None, False, None)
    assert [(f["seeds"], f["confirm"]) for f in end["found"]] == [([s], False) for s in FOUND]
    assert end["cost"] == 0.25 and end["requests"] == 1 and "What is wrong" not in json.dumps(end)
    argv = review.call()["argv"]
    assert argv[argv.index("--agent") + 1].endswith("pr-reviewer") and argv[argv.index("--model") + 1] == "other"
    assert argv[argv.index("--effort") + 1] == "low" and argv[argv.index("--max-budget-usd") + 1] == "1.50"
    brief = next(w.strip("`.,") for w in argv[argv.index("-p") + 1].split() if w.strip("`.,").endswith("brief.md"))
    said = Path(review.call()["cwd"], brief).read_text(encoding="utf-8").replace(str(review.folder), "")
    assert "notes#r12" in said and "A removed note is restored" in said
    runs = [x for x in said.splitlines() if x.startswith(("Outcome:", "Exit code:"))]
    assert len(runs) == 3 and not [x for x in runs if not re.fullmatch(r"Outcome: (\w+) \(base: \1\)", x)]
    assert not [w for w in ("seed", "review-clean", "evals") if w in said]


def test_a_clean_change_fails_with_a_finding_to_fix_and_its_end_is_one_the_report_reads(review):
    said = reply(finding("no help text", "notes.py:20", "observation"), finding("no version", "notes.py:20"))
    end = review("review-clean", result=said)
    assert (end["end"], end["reason"], end["seeds"]) == ("failed", "1 beyond the seeds", [])
    assert end["found"] == [{"finding": 2, "seeds": [], "confirm": False}]
    assert not list((review.folder / "tmp").glob(prepare.PREFIX + "*"))
    [told] = (review.folder / "replies").glob("review-clean.baseline.1.*.findings.json")
    assert [(f["title"], f["where"]) for f in json.loads(told.read_text())] == [("no version", "notes.py:20")]
    plan = {"tasks": {"review-clean": {"question_due": False}}, "attempts": 1, "margin": 20, "seed": 1}
    ends = [{"task": "review-clean", "arm": a, "attempt": 1, **end} for a in ("baseline", "variation")]
    assert MODULES["report"].compared(plan, ends)["arms"]["baseline"]["cost"] == 0.25


@pytest.mark.parametrize(("said", "end", "reason"), [
    ({"result": reply(FOUND["d4"], finding("kept is not refused", "notes.py:41", "observation"))},
     "failed", "missed d1, d2, d3"),
    ({"result": reply(*FOUND.values(), finding("no help", "notes.py:20"))}, "failed", "1 beyond the seeds"),
    ({"result": "I found nothing."}, "broken", "reply outside the findings form"),
    ({"result": reply(finding("the title is stripped", "notes.py:28", item="i9"))},
     "broken", "reply outside the findings form"),
    ({"result": ""}, "broken", "no readable reply"),
    ({"result": 'No. {"outcome": "refused", "reason": "no brief"}'}, "broken", "the review is refused"),
    ({"result": "x", "is_error": True, "subtype": "error_max_budget_usd"}, "broken", "budget reached"),
    ({"result": "API Error: 529 Overloaded", "is_error": True}, "provider failed", "provider failed"),
    ({"result": reply(), "reads": "%s/evals/x" % CONTEXT}, "reached outside", "Read: %s" % CONTEXT)])
def test_each_end_of_a_review_is_told(arm, tmp_path, monkeypatch, said, end, reason):
    """Judged as `run` judges it, of what the agent printed and the folder its transcript reads."""
    read = {"type": "tool_use", "name": "Read", "input": {"file_path": said.get("reads", "x")}}
    transcript = tmp_path / "claude" / "projects" / "p" / "s.jsonl"
    transcript.parent.mkdir(parents=True)
    transcript.write_text(json.dumps({"type": "assistant", "message": {"content": [read]}}) + "\n")
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "claude"))
    told = {"type": "result", "is_error": False, **said}
    replied = prepare.module(arm.program).answered(told, str(tmp_path / "findings.md"))
    found = attempt_review.judged(SimpleNamespace(denied=(str(CONTEXT),)), SimpleNamespace(folder=tmp_path), replied,
                                  agent_call.Call("s", 1.5, 0.0, out=json.dumps(told)), SEEDS, [str(tmp_path)], "i3")
    assert (found["end"], found["reason"]) == (end, reason) and found["seeds"] == sorted(SEEDS)
    assert (found["found"] is None) == (end != "failed")


def matched(where, title="something is wrong", tree="/a/batch-3"):
    f = SimpleNamespace(triage="fix now", title=title, where=where, body="")
    [found] = attempt_review.matched([f], SEEDS, [tree, "/a/notes"])
    return found["seeds"], found["confirm"]


@pytest.mark.parametrize(("where", "seeds"), [
    ("notes.py:28", ["d4"]), ("notes.py:31", ["d4"]), ("notes.py:25", ["d4"]), ("notes.py:32", []), ("notes.py:24", []),
    ("notes.py:10-26", ["d4"]), ("`notes.py:28`", ["d4"]), ("./notes.py:28", ["d4"]), ("/a/batch-3/notes.py:28", ["d4"]),
    ("batch-3/notes.py:28", []), ("/b/notes.py:28", []), ("store.py:28", []), ("notes.py", []), (None, []),
    ("spec/capabilities/notes.md:28, notes.py:28", ["d4"]), ("tests/scenarios/test_notes.py:143", ["d2"])])
def test_a_finding_matches_the_seed_its_place_is_near(where, seeds):
    assert matched(where) == (seeds, False)


def test_a_finding_near_several_seeds_matches_those_it_names_and_is_listed_where_that_is_not_one():
    assert matched("notes.py:42", "the tags are dropped") == (["d3"], False)
    assert matched("notes.py:42", "a kept note is not refused and its tags are lost") == (["d1", "d3"], True)
    assert matched("notes.py:40", "something is wrong") == (["d1"], True)


def test_the_recall_and_the_precision_of_each_arm_are_told_with_each_finding_to_read(tmp_path):
    plan = {"tasks": {"review-seeded": {"unit": "review"}, "review-clean": {"unit": "review"}, "tag": {"unit": "node"}}}
    found = [{"finding": 1, "seeds": ["d1", "d3"], "confirm": True}, {"finding": 3, "seeds": [], "confirm": False}]

    def end(task, arm, end, found, seeds=()):
        return {"task": task, "arm": arm, "attempt": 1, "end": end, "session": "s", "seeds": list(seeds), "found": found}
    ends = [end("review-seeded", "baseline", "failed", found, SEEDS), end("review-seeded", "variation", "broken", None, SEEDS),
            end("review-clean", "baseline", "passed", []), end("review-clean", "variation", "not run", None),
            {"task": "tag", "arm": "baseline", "attempt": 1, "end": "passed"}]
    (tmp_path / "review-seeded.baseline.1.s.findings.json").write_text(json.dumps(
        [{**f, "title": "T%d" % f["finding"], "where": "notes.py:42", "text": "Why."} for f in found]))
    said = attempt_review.text(plan, ends, tmp_path)
    assert "recall: 2/4 (50%) against 0/4 (0%)\nprecision: 1/2 (50%) against 0/0\n" in said
    assert "seed review-seeded d1: 1/1 (100%) against 0/1 (0%)\nseed review-seeded d2: 0/1 (0%) against 0/1 (0%)\n" in said
    assert "beyond the seeds: review-seeded baseline 1, finding 3\nT3, at notes.py:42\nWhy.\n" in said
    assert "to confirm: review-seeded baseline 1, finding 1, matched to d1, d3\nT1, at notes.py:42\nWhy.\n" in said


def test_a_review_task_is_run_by_the_evaluation_and_its_result_names_its_seeds(tmp_path):
    toolchain.require()
    world = World(tmp_path)
    shutil.rmtree(world.home)
    for folder in ("sample", *("%s/%s" % (kind, t) for kind in ("tasks", "checks") for t in TASKS)):
        shutil.copytree(EVALS / folder, world.home / folder)
    committed(world.home)
    world.evaluation(tasks=TASKS)
    path = world.home / "evaluations" / "e.toml"
    path.write_text(path.read_text().replace("implementers.build", "reviews.review"))
    (world.bin / "claude").write_text(CLAUDE)
    (world.bin / "says.json").write_text(json.dumps({"result": reply(*FOUND.values())}))
    done = world.run()
    assert done.returncode == 0, done.stdout + done.stderr
    assert {k: (e["end"], e["reason"]) for k, e in world.kept("attempts").items()} == {
        **{"review-seeded.%s.1" % a: ("passed", None) for a in ("baseline", "variation")},
        **{"review-clean.%s.1" % a: ("failed", "4 beyond the seeds") for a in ("baseline", "variation")}}
    said = shop_run.run(EVALS / "attempt_review.py", world.folder, env=world.env)
    assert said.stdout.startswith("recall: 4/4 (100%) against 4/4 (100%)\nprecision: 4/8 (50%) against 4/8 (50%)\n"), said
    seeds = world.home / "checks" / "review-seeded" / "seeds.toml"
    seeds.write_text(seeds.read_text().replace("[28, 28]", "[27, 28]"))
    committed(world.home)
    assert "was begun with another tasks" in world.run().stderr


def test_a_change_the_shop_refuses_is_a_fault_of_the_task(review, monkeypatch, tmp_path):
    home = tmp_path / "home"
    shutil.copytree(EVALS, home)
    with open(home / "tasks" / "review-seeded" / "change" / "notes.py", "a") as out:
        out.write("raise SystemExit(3)\n")
    monkeypatch.setitem(globals(), "EVALS", home)
    with pytest.raises(prepare.Fault, match="does not come to its review: batches.finish ended"):
        review(result=reply())
