"""scripts/agent_call.py: evals' wrapper named claude, run as the attempt's folder holds it, before a stand-in agent
program that keeps how it was started and sleeps as its prompt says."""
import json
import os
import signal
import subprocess
import sys
import time

import agent_call

AGENT = r'''import json, os, sys, time
with open(os.environ["AGENT_SAID"], "w") as out:
    json.dump({"argv": sys.argv[1:], "pid": os.getpid(), "env": sorted(os.environ)}, out)
time.sleep(float(sys.argv[sys.argv.index("-p") + 1]))
print("done")
'''


def wrapper(tmp_path, monkeypatch, limit=30, denied=("/no/such/home",)):
    """(the command that runs the attempt's wrapper, its environment, the file the agent writes)."""
    agent = tmp_path / "agent" / "claude"
    agent.parent.mkdir()
    agent.write_text("#!%s\n%s" % (sys.executable, AGENT))
    agent.chmod(0o755)
    monkeypatch.setenv("PATH", os.pathsep.join([str(agent.parent), os.environ.get("PATH", "")]))
    env = {**os.environ, **agent_call.environment(tmp_path / "attempt", 1.5, limit, denied, tmp_path / "notes"),
           "AGENT_SAID": str(tmp_path / "said.json")}
    assert env["PATH"].split(os.pathsep)[0] == str(tmp_path / "attempt" / "bin")
    assert env["SHOP_EVAL_CLAUDE"] == str(agent)
    return [str(tmp_path / "attempt" / "bin" / "claude")], env, tmp_path / "said.json"


def test_the_agent_is_started_with_the_attempt_s_budget_session_and_denied_folders(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch)
    done = subprocess.run([*command, "-p", "0", "--max-budget-usd", "9", "--session-id", "s-1"], env=env,
                          capture_output=True, text=True, timeout=30)
    assert done.returncode == 0 and done.stdout == "done\n", done
    argv = json.loads(said.read_text())["argv"]
    assert argv == ["-p", "0", "--session-id", "s-1", "--max-budget-usd", "1.50", "--disallowedTools",
                    "Read(/no/such/home/**)"]
    assert not [k for k in json.loads(said.read_text())["env"] if k.startswith("SHOP_EVAL_")]
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert kept["session"] == "s-1" and kept["budget"] == 1.5 and kept["time limit"] == 30
    assert kept["checkout"] == str(tmp_path / "notes") and kept["ending"] == "ended" and kept["exit"] == 0


def test_an_agent_given_no_session_is_given_one_of_its_own(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch, denied=())
    subprocess.run([*command, "-p", "0"], env=env, check=True, capture_output=True, timeout=30)
    argv = json.loads(said.read_text())["argv"]
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert argv == ["-p", "0", "--session-id", kept["session"], "--max-budget-usd", "1.50"]


def test_a_resumed_agent_keeps_the_session_it_resumes(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch, denied=())
    subprocess.run([*command, "-p", "0", "--resume", "s-1"], env=env, check=True, capture_output=True, timeout=30)
    argv = json.loads(said.read_text())["argv"]
    assert "--session-id" not in argv and argv == ["-p", "0", "--resume", "s-1", "--max-budget-usd", "1.50"]
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert kept["session"] == "s-1"


def test_a_session_given_with_an_equals_sign_is_the_session(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch, denied=())
    subprocess.run([*command, "-p", "0", "--resume=s-2"], env=env, check=True, capture_output=True, timeout=30)
    assert "--session-id" not in json.loads(said.read_text())["argv"]
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert kept["session"] == "s-2"


def test_an_agent_past_its_time_limit_is_killed(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch, limit=1)
    began = time.monotonic()
    done = subprocess.run([*command, "-p", "60"], env=env, capture_output=True, text=True, timeout=30)
    assert done.returncode == 124 and time.monotonic() - began < 15, done
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert kept["ending"] == "killed"
    try:
        os.kill(json.loads(said.read_text())["pid"], 0)
        raise AssertionError("the agent still runs")
    except ProcessLookupError:
        pass


def test_an_agent_whose_wrapper_is_told_to_stop_is_killed(tmp_path, monkeypatch):
    command, env, said = wrapper(tmp_path, monkeypatch)
    process = subprocess.Popen([*command, "-p", "60"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        if said.is_file():
            break
        time.sleep(0.1)
    process.send_signal(signal.SIGTERM)
    assert process.wait(15) == 124
    [kept] = agent_call.processes(tmp_path / "attempt")
    assert kept["ending"] == "killed"


def test_an_agent_still_running_once_its_attempt_ended_was_killed_with_its_shop_program(tmp_path):
    agent_call.written(tmp_path / "agents" / "s.json", {"session": "s", "started": 1.0, "ending": "running"})
    assert [p["ending"] for p in agent_call.processes(tmp_path)] == ["killed"]


def test_with_no_agent_program_the_wrapper_starts_none(tmp_path, monkeypatch):
    monkeypatch.setenv("SHOP_EVAL_CLAUDE", "")
    assert agent_call.main(["-p", "x"]) == 127
