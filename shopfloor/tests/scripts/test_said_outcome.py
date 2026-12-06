"""Every command says its outcome (b943, decision 0156): its last line on stderr is `outcome: <word>`, for each
response, of done and returned too; a usage error is refused as bad usage and an uncaught exception broken, both the
envelope under --json; --help and a --hook command say nothing; a command that runs another says it once. It exits 0
for every response, a refusal, a failed check and bad usage included, and 1 only when broken (b3)."""
import json
import os
import pathlib
import subprocess
import sys
from types import SimpleNamespace

import adapter_cli_respond
import outcome_read
import pytest
from plumbing.domain_envelope import Response
from plumbing.shop_refused import Refused

SCRIPTS = pathlib.Path(adapter_cli_respond.__file__).resolve().parent
PROGRAMS = ("work", "spec", "features", "measure", "migrate", "tools")
ERROR = {"reason": "no", "names": []}


def run(program, *args, cwd=None, **more):
    return subprocess.run([sys.executable, str(SCRIPTS / program), *args], capture_output=True, text=True, cwd=cwd,
                          timeout=600, env={**os.environ, **more})


def merged(*args, cwd):
    """What `shop` run with `args` printed, both streams as one."""
    return subprocess.run([sys.executable, str(SCRIPTS / "shop"), *args], stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, cwd=cwd, timeout=600).stdout


def last(text):
    return (text.splitlines() or [""])[-1]


def respond(handler, capsys, code, checks=False, **given):
    args = SimpleNamespace(**given)
    assert (adapter_cli_respond.respond("tool", handler, args, checks=checks) or 0) == code
    return capsys.readouterr()


def printing(result=0, out="", err=""):
    def handler(args):
        sys.stdout.write(out)
        sys.stderr.write(err)
        return result
    return handler


CASES = [("done", printing(None), 0, False, {}), ("returned", printing(0), 0, False, {"own_json": True}),
         ("refused", printing(1, err="no\n"), 0, False, {}), ("passed", printing(0), 0, True, {}),
         ("failed", printing(1, err="found\n"), 0, True, {}), ("failed", printing(1), 0, False, {"check": True}),
         ("returned", printing(Response("returned", "x")), 0, False, {}),
         ("refused", printing(Response("refused", None, [ERROR])), 0, False, {}),
         ("broken", printing(Response("broken", None, [ERROR])), 1, False, {})]


@pytest.mark.parametrize("as_json", [False, True])
@pytest.mark.parametrize("word, handler, code, checks, given", CASES)
def test_each_response_is_said_last_on_stderr(capsys, word, handler, code, checks, given, as_json):
    said = respond(handler, capsys, code, checks, json=as_json, **given)
    assert last(said.err) == "outcome: " + word and outcome_read.of(said.err) == [word]
    if as_json:
        assert json.loads(said.out)["outcome"] == word


@pytest.mark.parametrize("as_json", [False, True])
def test_a_refusal_raised_is_said_after_its_message(capsys, as_json):
    def handler(args):
        raise Refused("no title")
    assert respond(handler, capsys, 0, json=as_json).err == "tool: no title\noutcome: refused\n"


def test_a_handler_that_stops_the_program_says_its_outcome(capsys):
    def stops(why):
        def handler(args):
            sys.exit(why)
        return handler
    assert respond(stops(None), capsys, 0).err == "outcome: done\n"
    assert respond(stops("no git"), capsys, 0).err == "no git\noutcome: refused\n"
    assert respond(stops(1), capsys, 0, checks=True).err == "outcome: failed\n"


def test_a_hook_keeps_its_exit(capsys):
    """A hook answers its host in the host's protocol: its own exit, not the response's."""
    assert respond(printing(2), capsys, 2, hook=True) == ("", "")


def test_a_hook_says_nothing(capsys):
    assert respond(printing(0, "told\n"), capsys, 0, hook=True) == ("told\n", "")


def crash(args=None):
    raise KeyError("lost")


def test_an_uncaught_exception_is_broken_with_its_traceback(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["shop"])
    assert adapter_cli_respond.run("shop", crash) == 1
    said = capsys.readouterr()
    assert "Traceback" in said.err and "KeyError: 'lost'" in said.err and last(said.err) == "outcome: broken"
    assert said.out == ""


def test_an_uncaught_exception_gives_the_envelope_under_json(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["shop", "--json"])
    assert adapter_cli_respond.run("shop", crash) == 1
    said = capsys.readouterr()
    assert json.loads(said.out)["outcome"] == "broken" and last(said.err) == "outcome: broken"


def test_a_handlers_exception_is_broken_with_its_traceback_once(capsys, monkeypatch):
    for argv in (["shop"], ["shop", "--json"]):
        monkeypatch.setattr(sys, "argv", argv)
        args = SimpleNamespace(json="--json" in argv)
        assert adapter_cli_respond.run("shop", lambda a=args: adapter_cli_respond.respond("tool", crash, a)) == 1
        said = capsys.readouterr()
        assert said.err.count("Traceback") == 1 and outcome_read.of(said.err) == ["broken"], said.err
        assert last(said.err) == "outcome: broken"
        assert not said.out or json.loads(said.out)["outcome"] == "broken"


def test_no_outcome_is_said_when_the_output_is_not_given(tmp_path):
    """A reader gone before the output is written: no positive word, so a gate fails closed."""
    script = tmp_path / "p.py"
    script.write_text("import sys\nsys.path.insert(0, %r)\nimport os, types, adapter_cli_respond as a\n"
                      "r, w = os.pipe()\nos.close(r)\nos.dup2(w, 1)\n"
                      "sys.exit(a.respond('p', lambda x: print('lost'), types.SimpleNamespace()))\n" % str(SCRIPTS))
    done = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
    assert outcome_read.of(done.stderr) == [] and done.returncode != 0


# the programs

@pytest.mark.parametrize("program", PROGRAMS + ("shop",))
def test_a_usage_error_is_refused_keeping_its_usage_text_and_exits_0(program, tmp_path):
    done = run(program, "nosuch", cwd=tmp_path, SHOPSYSTEM_BY_SHOP="1")
    assert done.returncode == 0 and done.stderr.startswith("usage: shop"), done.stderr
    assert done.stdout == "" and last(done.stderr) == "outcome: refused"
    assert outcome_read.of(done.stderr) == ["refused"]


@pytest.mark.parametrize("program", PROGRAMS + ("shop",))
def test_a_usage_error_gives_the_envelope_under_json(program, tmp_path):
    done = run(program, "nosuch", "--json", cwd=tmp_path)
    envelope = json.loads(done.stdout)
    assert done.returncode == 0 and envelope["outcome"] == "refused"
    assert [e["reason"] for e in envelope["errors"]] == ["bad usage"]
    assert "usage: shop" in done.stderr and last(done.stderr) == "outcome: refused"


@pytest.mark.parametrize("program", PROGRAMS + ("shop",))
def test_help_says_nothing(program, tmp_path):
    done = run(program, "--help", cwd=tmp_path)
    assert done.returncode == 0 and outcome_read.of(done.stderr) == []


ANSWERS = [("features", ["count", "--by-tag"], "done"), ("features", ["list", "--tag", "@x", "--json"], "returned"),
           ("features", ["bindings"], "passed"), ("features", ["bindings", "--json"], "passed"),
           ("features", ["bindings", "--unbound"], "failed"),
           ("features", ["bindings", "--unbound", "--json"], "failed"),
           ("features", ["bindings", "--unbound", "nosuch.feature"], "refused"),
           ("tools", ["size"], "passed"), ("tools", ["size", "--limit", "1"], "failed"),
           ("measure", ["show", "nosuch"], "refused"), ("migrate", ["run", "--context", "a/b/c"], "refused"),
           ("spec", ["forms"], "returned"), ("work", ["show", "b1"], "refused")]


@pytest.mark.parametrize("program, args, word", ANSWERS)
def test_each_program_says_its_outcome_once_by_shop_and_by_its_name(program, args, word, tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "a.py").write_text("a = 1\nb = 2\n")
    (tmp_path / "features").mkdir()
    (tmp_path / "features" / "a.feature").write_text("Feature: a\n\n  @x\n  Scenario: b\n    Given c\n")
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    for done in (run("shop", program, *args, cwd=tmp_path), run(program, *args, cwd=tmp_path)):
        assert last(done.stderr) == "outcome: " + word and outcome_read.of(done.stderr) == [word], done
        assert done.returncode == 0, done
        if "--json" in args:
            assert json.loads(done.stdout)["outcome"] == word


def test_model_says_the_outcome_of_spec_once(tmp_path):
    done = run("model", "forms", cwd=tmp_path)
    assert done.returncode == 0 and outcome_read.of(done.stderr) == ["returned"]


def test_tools_finding_no_interpreter_says_refused(tmp_path):
    for more in ([], ["--json"]):
        done = run("tools", "refs", "x", *more, cwd=tmp_path)
        assert done.returncode == 0 and outcome_read.of(done.stderr) == ["refused"], done
        assert not more or json.loads(done.stdout)["outcome"] == "refused"


@pytest.mark.parametrize("command", [["migrate", "status", "--hook"], ["work", "names", "--hook"],
                                     ["work", "directives", "--hook"], ["work", "watch", "--hook"]])
def test_a_hook_command_says_nothing(command, tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    assert outcome_read.of(run("shop", *command, cwd=tmp_path).stderr) == []


def test_the_line_is_last_after_the_output_when_both_streams_are_one(tmp_path):
    assert last(merged("spec", "forms", cwd=tmp_path)) == "outcome: returned"
