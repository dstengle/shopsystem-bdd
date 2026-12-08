"""`spec compile --target gherkin` (graphs r15, i1255, finding f1 of batch-288): the outcome is the one `features
generate` gave, read off its envelope and never off its exit, since the adapter exits 0 on a refusal (decision 0156):
a refusal of the generator is passed on as refused, a crash of it as broken, and only a done is done."""
import json
import subprocess
from types import SimpleNamespace

import shop_run
import spec_graph_render


def compiled(root, *more):
    done = shop_run.run("shop", "spec", "compile", "--json", "--target", "gherkin", "--specification", root, *more)
    return json.loads(done.stdout)


def test_a_refusal_of_the_generator_is_refused_not_done(tmp_path):
    envelope = compiled(tmp_path, "--capability", "nosuch")
    assert envelope["outcome"] == "refused"
    assert "nosuch" in envelope["errors"][0]["reason"]
    assert not envelope["errors"][0]["reason"].startswith("features: ")


def test_a_crash_of_the_generator_is_broken(tmp_path, monkeypatch):
    crash = subprocess.CompletedProcess([], 1, "", "Traceback (most recent call last):\nKeyError: 'x'\n")
    monkeypatch.setattr(spec_graph_render.subprocess, "run", lambda *_args, **_kwargs: crash)
    response = spec_graph_render.gherkin(tmp_path, SimpleNamespace(capability=None, json=True))
    assert response.outcome == "broken"
    assert "KeyError" in response.errors[0]["reason"]


def test_the_langgraph_target_takes_the_Mermaid_format_as_before():
    """Only the gherkin target refuses an option it does not read (graphs r46, r47; finding f1 of batch-298): the
    langgraph target still ignores --Mermaid-format, as before, since no line asks it to refuse it."""
    spec_graph_render.unread(SimpleNamespace(target="langgraph", operation="svc.op", Mermaid_format=True))
