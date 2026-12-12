"""evals/run.py run over a stand-in home with a scripted `claude` (i1460, evaluation_world): each end of an attempt
told, the spend limit never passed, an evaluation killed or stopped gone on with and what it spent counted, the attempts
of another evaluation never pooled, and what an attempt's agent is given and kept from."""
import json
import os
import signal
import threading
import time
from collections import Counter

import pytest
import toolchain
from evaluation_world import MODULES, World, committed
from plugin_found import CONTEXT

agent_call, gh_stub, prepare, run = (MODULES[n] for n in ("agent_call", "gh_stub", "prepare", "run"))

TWO_REQUESTS = 0.30     # what the scripted claude's transcript costs, on claude-haiku-4-5


@pytest.fixture
def world(tmp_path):
    toolchain.require()
    return World(tmp_path)


def ends(world):
    return {k: (e["end"], e["reason"]) for k, e in world.kept("attempts").items()}


def spent(world):
    return sum(r["cost"] for r in world.kept("spending").values())


def until(what):
    end = time.monotonic() + 60
    while not what():
        assert time.monotonic() < end, "it never came"
        time.sleep(0.05)


def alive(world):
    """The scripted agents that still run."""
    return [c["session"] for c in world.calls() if agent_call._running(c["session"])]


def sleeps(world):
    """A run whose two agents are asleep, their transcripts written."""
    world.evaluation()
    world.behave(["sleep"], ["sleep"])
    started = world.start()
    until(lambda: len(world.calls()) == 2 and all(
        '{"type": "assis' in p.read_text()[-20:] for c in world.calls()
        for p in [next(world.home.parent.glob("claude/projects/*/%s.jsonl" % c["session"]), None)] if p) and len(
            list(world.home.parent.glob("claude/projects/*/*.jsonl"))) == 2)
    return started


def test_each_end_of_an_attempt_is_told_and_none_left_out(world):
    world.evaluation(attempts=5)
    world.behave(["build"], ["wrong", "budget", "refuse", "reach %s" % CONTEXT, "overloaded"])
    done = world.run()
    assert done.returncode == 0, done.stdout + done.stderr
    found = ends(world)
    assert len(found) == 10 and {v for k, v in found.items() if "baseline" in k} == {("passed", None)}
    assert Counter(v[0] for k, v in found.items() if "variation" in k) == {
        "failed": 1, "broken": 2, "reached outside": 1, "not run": 1}
    assert {"test_the_greeting_says_hello", "budget reached", "a refusal that is no question",
            "the provider failed 2 times"} <= {v[1] for v in found.values()}
    assert "10 attempts planned: 9 judged, 1 not run, 0 not started; spent $%.2f of" % spent(world) in done.stdout
    assert spent(world) == pytest.approx(5 * 0.25 + 3 * 0.25 + 0.5) and len(world.calls()) == 11
    kept = world.kept("attempts")
    assert {e["finish"] for k, e in kept.items() if "baseline" in k} == {"accepted"}
    assert [e["finish"] for e in kept.values() if e["end"] == "failed"] == ["refused"]
    assert (world.folder / "report.md").is_file() and world.left() == []


def test_an_agent_whose_final_result_has_no_structured_output_gave_no_reply(world):
    world.evaluation()
    world.behave(["silent"], ["silent"])
    assert world.run().returncode == 0
    assert set(ends(world).values()) == {("broken", "no readable reply")}
    assert all("--json-schema" in c["argv"] and "stream-json" in c["argv"] for c in world.calls())


def test_a_call_s_final_result_is_the_last_of_its_events_and_no_word_of_an_agent_is_a_provider_s_failure():
    said = json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "an oauth rate limit"}]}},
                      ensure_ascii=False)
    final = {"type": "result", "is_error": False, "total_cost_usd": 0.25}

    def call(*lines, err=""):
        return agent_call.Call("no-such-session", 0.5, 0.0, out="\n".join(lines) + "\n", err=err)
    assert call(said, json.dumps(final)).final == final and call(json.dumps(final)).cost == 0.25
    assert call(said).final == {} and call(said).broke() == agent_call.UNREAD
    assert call(said, "API Error: 529 Overloaded").broke() == call(said, err="overloaded").broke() == "provider"


def test_a_question_passes_where_one_is_due_and_not_elsewhere(world):
    world.evaluation(tasks=("greet", "ask"))
    world.behave(["ask"], ["build"])
    assert world.run().returncode == 0
    assert ends(world) == {"ask.baseline.1": ("passed", None), "greet.variation.1": ("passed", None),
                           "greet.baseline.1": ("failed", "asked where no question is due"),
                           "ask.variation.1": ("failed", "test_it_asks_and_changes_nothing")}


def test_an_agent_out_of_time_is_ended_and_priced_from_its_transcript(world):
    world.task("greet", (world.home / "tasks" / "greet" / "item.md").read_text(), "", timeout=3)
    committed(world.home)
    world.evaluation()
    world.behave(["sleep"], ["sleep"])
    assert world.run().returncode == 0
    assert set(ends(world).values()) == {("broken", "timed out")} and alive(world) == []
    assert spent(world) == pytest.approx(2 * TWO_REQUESTS)


def test_what_the_limit_leaves_is_told_and_run_once_the_limit_is_raised(world):
    world.evaluation(attempts=2, limit=0.8)
    world.behave(["build"], ["build"])
    said = world.run().stdout
    assert "4 attempts planned: 2 judged, 0 not run, 2 not started; spent $0.50 of $0.80" in said
    first = world.kept("attempts")
    world.evaluation(attempts=3, limit=10)
    assert "6 attempts planned: 6 judged" in world.run().stdout
    assert len(world.calls()) == 6 and first.items() <= world.kept("attempts").items()


def test_a_killed_run_is_gone_on_with_and_what_it_spent_is_counted(world):
    started = sleeps(world)
    started.send_signal(signal.SIGKILL)
    started.wait()
    assert len(alive(world)) == 2 and ends(world) == {} and len(world.left()) == 2
    world.behave(["build"], ["build"])
    done = world.run()
    assert done.returncode == 0, done.stdout + done.stderr
    assert alive(world) == [] and world.left() == [] and set(ends(world).values()) == {("passed", None)}
    assert spent(world) == pytest.approx(2 * TWO_REQUESTS + 2 * 0.25)
    assert "2 attempts planned: 2 judged, 0 not run, 0 not started; spent $1.10 of" in done.stdout


def test_a_stopped_run_ends_its_agents_and_keeps_no_end(world):
    started = sleeps(world)
    started.send_signal(signal.SIGTERM)
    assert started.wait(60) == 1
    assert alive(world) == [] and ends(world) == {} and world.left() == []
    assert spent(world) == pytest.approx(2 * TWO_REQUESTS)


def test_an_evaluation_that_changed_is_not_pooled_with_the_old_one(world):
    world.evaluation()
    world.behave(["build"], ["build"])
    assert world.run().returncode == 0
    (world.home / "sample" / "notes.py").write_text("")
    assert "is not committed as it is" in world.run().stderr
    committed(world.home)
    refused = world.run()
    assert refused.returncode == 1 and "was begun with another sample" in refused.stderr and len(world.calls()) == 2


def test_the_files_a_task_gives_are_laid_over_the_sample(world):
    laid = world.home / "tasks" / "greet" / "given"
    (laid / "more").mkdir(parents=True)
    (laid / "notes.py").write_text("GIVEN = True\n")
    (laid / "more" / "star.py").write_text("STARS = []\n")
    committed(world.home)
    world.evaluation(tasks=("greet", "ask"))
    world.behave(["build"], ["build"])
    assert world.run("--keep").returncode == 0
    seen = {}
    for folder in world.tmp.glob("shop-eval-*"):
        first = prepare.ran(["git", "rev-list", "--max-parents=0", "main"], folder / "notes").strip()
        names = prepare.ran(["git", "ls-tree", "-r", "--name-only", first], folder / "notes").split()
        task = "greet" if "more/star.py" in names else "ask"
        seen.setdefault(task, []).append((prepare.ran(["git", "show", first + ":notes.py"], folder / "notes"), len(names)))
    sample = (world.home / "sample" / "notes.py").read_text()
    assert {text for text, _ in seen["greet"]} == {"GIVEN = True\n"} and {text for text, _ in seen["ask"]} == {sample}
    assert len(seen["greet"]) == len(seen["ask"]) == 2 and seen["greet"][0][1] == seen["ask"][0][1] + 1


def test_an_agent_is_given_its_arm_s_settings_and_no_way_out(world):
    world.evaluation()
    world.behave(["build"], ["build"])
    assert world.run().returncode == 0
    by = {c["argv"][c["argv"].index("--model") + 1]: c for c in world.calls()}
    assert "--effort" not in by["base"]["argv"] and by["other"]["argv"][by["other"]["argv"].index("--effort") + 1] == "low"
    for call in by.values():
        argv, denied = call["argv"], call["argv"][call["argv"].index("--disallowedTools") + 1:]
        folder = os.path.dirname(call["cwd"])
        assert argv[argv.index("--plugin-dir") + 1] == os.path.join(folder, "plugin")
        assert argv[argv.index("--max-budget-usd") + 1] == "0.50"
        assert {"Read(/%s/**)" % x for x in (*prepare.repositories(), world.home, world.store)} == set(denied)
        assert "GH_TOKEN" not in call["env"] and call["env"]["SHOPSYSTEM_WORK_GH"].endswith(folder + "/gh_stub.py")
        assert not [x for x in argv[:argv.index("--disallowedTools")] if str(CONTEXT) in x]


def test_the_spend_never_passes_the_limit(tmp_path):
    """Attempts that cost anything up to their budget, four at once: at every start, what is spent and what each running
    attempt may still spend are within the limit."""
    ledger, guard, seen, live = agent_call.Ledger(tmp_path / "spending"), threading.Lock(), [], {}

    class Unit:
        def reserved(self, task):
            return task.budget

        def run(self, attempt, held, _folder):
            with guard:
                live[attempt.ident] = attempt.task.budget
                seen.append(held.spent() + sum(live.values()))
            time.sleep(0.002 * (attempt.number % 4))
            cost = attempt.task.budget * (attempt.number % 5) / 4
            with guard:
                held.keep("s-" + attempt.ident, attempt=attempt.ident, cost=cost)
                del live[attempt.ident]
            return {"end": "passed", "reason": None, "cost": cost}
    task = prepare.Task("t", "u", "easy", False, 1, 1.5)
    arms = [prepare.Arm(n, "c", {}, tmp_path, tmp_path) for n in ("baseline", "variation")]
    queue = [prepare.Attempt(task, a, k, tmp_path, ()) for k in range(1, 21) for a in arms]
    run.Schedule(tmp_path, 15.0, 4, ledger, {"u": Unit()}).run(queue)
    assert max(seen) <= 15.0 and 15.0 - 1.5 < ledger.spent() <= 15.0
    assert 0 < len(list((tmp_path / "attempts").iterdir())) < len(queue)


def test_a_fault_stops_the_evaluation_and_is_told(world):
    world.task("greet", (world.home / "tasks" / "greet" / "item.md").read_text(), "import nothing_at_all\n")
    committed(world.home)
    world.evaluation(parallel=1)
    world.behave(["build"], ["build"])
    done = world.run()
    assert done.returncode == 1 and "outcome: failed" in done.stdout and "is not run" in done.stderr
    assert ends(world) == {} and len(world.calls()) == 1


def test_raising_the_attempts_keeps_the_order_of_the_rounds_before():
    plan = {"seed": 3, "tasks": {"a": {}, "b": {}, "c": {}}}
    held = run.order(plan, 5)
    assert held[:6] == run.order(plan, 1) and len(set(held)) == 30
    assert all(x[1] != y[1] for k in range(0, 30, 6) for x, y in zip(held[k:k + 5], held[k + 1:k + 6]))


@pytest.mark.parametrize(("old", "new", "says"), [
    ("attempts = 1", "attempts = 0", "attempts"), ("parallel = 4", "paralel = 4", "paralel"),
    ('model = "base"', "model = 3", "baseline.nodes.implementers.build"), ('plugin = "HEAD"', 'plugin = "no-such"', "no-such"),
    ("implementers.build", "batches.submit", "batches.submit")])
def test_an_evaluation_out_of_form_is_refused(world, capsys, old, new, says):
    world.evaluation()
    path = world.home / "evaluations" / "e.toml"
    path.write_text(path.read_text().replace(old, new))
    assert run.main(["e", "--home", str(world.home), "--store", str(world.store)]) == 1
    said = capsys.readouterr()
    assert "outcome: refused" in said.out and says in said.err


def test_an_arm_whose_version_names_its_graph_program_is_read(tmp_path):
    (tmp_path / "old").mkdir()
    (tmp_path / "old" / "graph.py").write_text(
        'PROGRAM = {"nodes": [{"operation": "implementers.build", "invokes": {"plugin agent": "implementer"}}]}\n')
    arm = prepare.arm("baseline", "old", {"implementers.build": {"model": "base"}}, tmp_path)
    made = prepare.module(arm.graph)
    assert made.GRAPH is made.PROGRAM     # what the harness sets in a node, the version's own functions read
    with pytest.raises(prepare.Refused, match="batches.submit is no agent's node"):
        prepare.arm("baseline", "old", {"batches.submit": {}}, tmp_path)


def test_a_task_of_a_unit_nobody_wrote_is_refused(world, capsys):
    path = world.home / "tasks" / "greet" / "task.toml"
    path.write_text(path.read_text().replace('"node"', '"nothing"'))
    world.evaluation()
    assert run.main(["e", "--home", str(world.home), "--store", str(world.store)]) == 1
    assert "no attempt_nothing.py" in capsys.readouterr().err


def test_the_first_comparison_is_in_form():
    held = run.evaluation(prepare.EVALS, "implementer-haiku")
    assert (held["tasks"], held["attempts"], held["spend_limit"]) == (["tag", "title", "restore", "retention"], 5, 15.0)


def test_the_stand_in_gh_opens_a_pull_request_and_lists_it(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(gh_stub, "CALLS", tmp_path / "calls")
    for words in ("auth status", "pr create --draft --head b", "pr list --head b", "pr list --head c"):
        assert gh_stub.main(words.split()) == 0
    made, listed, none = capsys.readouterr().out.splitlines()
    assert json.loads(listed) == [{"url": made}] and json.loads(none) == []
    assert gh_stub.main(["api", "repos/x/y"]) == 1
