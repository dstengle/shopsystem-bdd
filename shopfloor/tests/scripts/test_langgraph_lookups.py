"""The sed guard of a program's read-only lookups (graph-runner r28, i1461, decision 0199): a call of sed -n that writes
a file or runs a command denied, one that only reads passed to sed, and the guard first on the PATH of an agent whose
node grants sed -n alone."""
import os
import subprocess

import langgraph_lookups as ll
import pytest

GRANTS = {"allowed tools": ["Read", ll.SLICE]}
WRITING = [["-n", "-i", "1p", "a.txt"], ["-ni", "1p", "a.txt"], ["-n", "--in-place=.bak", "1p", "a.txt"],
           ["-n", "1p", "a.txt", "-i"], ["-n", "1w out.txt", "a.txt"], ["-n", "w out.txt", "a.txt"],
           ["-n", "/x/W out.txt", "a.txt"], ["-n", "1e touch out.txt", "a.txt"], ["-n", "s/a/b/w out.txt", "a.txt"],
           ["-n", "s/a/b/e", "a.txt"], ["-n", "-e", "1p", "-e", "2w out.txt", "a.txt"],
           ["-n", "--expression=1w out.txt", "a.txt"], ["-n", "-f", "script.sed", "a.txt"], ["-n", "1p;$w o", "a.txt"],
           ["-n", "1,3{p;w o\n}", "a.txt"]]
READING = [["-n", "120,160p", "a.txt"], ["-n", "/where/p", "a.txt"], ["-n", "/w/,/e/p", "a.txt"],
           ["-n", "s/we/ew/gp", "a.txt"], ["-n", "\\,w,p", "a.txt"], ["-n", "-e", "1p", "-e", "$=", "a.txt"],
           ["-nE", "/(a|w)/{=;p}", "a.txt"], ["-n", "0~4p;3q", "a.txt"], ["-n", "1,+2p", "a.txt"],
           ["-n", "y/abc/xyz/;p", "a.txt"], ["-n", "1p", "/abs/worktrees/w.txt"]]


@pytest.mark.parametrize("words", WRITING)
def test_a_call_that_writes_is_named(words):
    assert ll.sed_writes(words), words


@pytest.mark.parametrize("words", READING)
def test_a_call_that_reads_is_not(words):
    assert ll.sed_writes(words) is None, words


def test_a_grant_without_sed_leaves_the_path():
    assert ll.guarded({"allowed tools": ["Read", "Bash(grep:*)"]}, os.environ["PATH"]) == os.environ["PATH"]
    assert ll.guarded(None, os.environ["PATH"]) == os.environ["PATH"]


def test_the_guard_denies_a_writing_call_and_runs_a_reading_one(tmp_path):
    (tmp_path / "a.txt").write_text("one\ntwo\n")
    env = {**os.environ, "PATH": ll.guarded(GRANTS, os.environ["PATH"])}
    for words in (["-n", "1w out.txt", "a.txt"], ["-n", "-i", "1p", "a.txt"], ["-n", "--in-place", "1p", "a.txt"]):
        done = subprocess.run(["sed", *words], cwd=tmp_path, env=env, capture_output=True, text=True)
        assert done.returncode != 0 and "denied" in done.stderr, done
        assert not (tmp_path / "out.txt").exists() and (tmp_path / "a.txt").read_text() == "one\ntwo\n"
    for words in (["-n", "2p", "a.txt"], ["-n", "--posix", "2p", "a.txt"]):
        done = subprocess.run(["sed", *words], cwd=tmp_path, env=env, capture_output=True, text=True)
        assert done.returncode == 0 and done.stdout == "two\n", done
