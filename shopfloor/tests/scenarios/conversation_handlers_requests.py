"""items r114 (b17), beside conversation_handlers.py: a session that starts in a repository holding a context request
(`c1`, file `q1`, titled `Title of c1`, `awaiting-upstream`), written before conversation_handlers' `names_hook` runs
the SessionStart hook; and the Thens that the names table has the request's row and its title on it. `request` is
what conversation_handlers_display writes a context request with too."""
import hashlib
import importlib.util
import re
import sys
from pathlib import Path

import request_text

S = sys.modules["vocab"]


def _own(name):
    """The plugin's plumbing module `name` of this checkout, whichever `plumbing` the run imported first."""
    key = "shop_plumbing_%s" % name
    if key not in sys.modules:
        spec = importlib.util.spec_from_file_location(key, S.SCRIPTS / "plumbing" / ("%s.py" % name))
        sys.modules[key] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules[key])
    return sys.modules[key]


HERE = Path(__spec__.origin).resolve().parent     # this file's folder, whose files vocab.load_handlers named (i1440)
C = sys.modules["shop_handlers_%s" % hashlib.sha256(str(HERE / "conversation_handlers.py").encode()).hexdigest()[:12]]
sys.modules["shop_names_requests"] = sys.modules[__name__]
local, talk, W = C.local, C.talk, C.W


def ident(name):
    """The request file's name of the scenario's context request: `c1` is `q1`."""
    return "q" + re.sub(r"^\D+", "", name)


def request(step, name, title, status="awaiting-upstream"):
    """The context request `name` written under the context's requests folder, titled `title`."""
    path = request_text.folder(step.repo) / ("%s.md" % ident(name))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\nid: request/ex.com/prod/ctx/%s\nkind: request\nasker: other\nstatus: %s\nturn: upstream\n"
                    "---\n\n# %s\n\n## Lines\n1. line 1\n" % (ident(name), status, title))


def _requests(step):
    return sorted({n for t in W.scenario_texts(step) for n in re.findall(r"\bthe context request (c\d+)\b", t)})


@local("WhenRuns")
def starts(step):
    """The session starts: each context request the scenario names written, then conversation_handlers' hook."""
    if not step.context.get("conversation") or step.term != "`work names`":
        return False
    for name in _requests(step):
        request(step, name, "Title of %s" % name)
    return False


@local("ThenPrints")
def request_row(step):
    """`work` prints the context request c1 (a row whose first cell is `q1`), the title t1 a context request has (on
    the request's row)."""
    if not step.context.get("conversation") or not _requests(step):
        return False
    done, name = step.context["result"], step.names[0]
    rows = [C.B.cells(line) for line in done.stdout.splitlines() if line.startswith("|")]
    if step.nps[:1] == ["the context request %s" % name]:
        assert done.returncode == 0, done.stderr
        assert any(row[:1] == [ident(name)] for row in rows), (step.text, done.stdout)
        return None
    owner = talk(step).get("titles", {}).get(name)
    if not step.text.startswith("`work` prints the title ") or owner not in _requests(step):
        return False
    assert any(row[:2] == [ident(owner), "Title of %s" % owner] for row in rows), (step.text, done.stdout)
    return None
