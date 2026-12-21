"""The live spec's `model logic`, solved once per session (once per xdist worker) for every test that asks for it
(design-r3 §7): `live_logic` is `spec_solve.run` of this repository, its findings. A test that uses it is marked
`@pytest.mark.live_logic`, so `-m "not live_logic"` leaves out every test that solves the live spec.

`EXPECTED` is {"<code> <id> <id>": why} of the live findings that are known and open; the tests pass over them. A
finding is keyed by its code and ids, not its text, whose witness pre-state is one model of many (plan-r3 S12). An
accepted contradiction is an item of the backlog, never only a row here: each why names its item, and settling the
item removes its findings from here."""
import os
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import toolchain

REPO = pathlib.Path(__file__).resolve().parents[2]

# b592: no warming of a base (batch_warm) started by a test that runs `work batch merged`; test_batch_opening
# switches it on again for its own test
os.environ["SHOPSYSTEM_NO_WARM"] = "1"

# The tests against GitHub run only when they are given a repository to write to (requests r27-r41).
collect_ignore = [] if os.environ.get("SHOPSYSTEM_TEST_GITHUB_REPO") else ["test_request_github.py"]

# none is open: the last fifteen were settled by i1521; a row added here names the backlog item that settles it
EXPECTED: dict[str, str] = {}


@pytest.hookimpl(tryfirst=True)
def pytest_pyfunc_call(pyfuncitem):
    """A test marked `budget` (a time budget the parallel run's load may pass, b474) run once more when it fails an
    assertion, so a passing load does not fail it while a test over its budget under any load fails both."""
    if pyfuncitem.get_closest_marker("budget") is None:
        return None
    args = {name: pyfuncitem.funcargs[name] for name in pyfuncitem._fixtureinfo.argnames}
    try:
        pyfuncitem.obj(**args)
    except AssertionError:
        pyfuncitem.obj(**args)
    return True

@pytest.fixture(scope="session")
def live_logic():
    import spec_solve
    toolchain.require()
    return spec_solve.run(REPO)


@pytest.fixture(scope="session")
def live_check():
    """What `spec check --json` finds in the live repository, run once for the suite (b1198): every test that asks for it
    is of the xdist group `model_check`, so one worker runs them all."""
    import json

    import shop_run
    toolchain.require()
    return json.loads(shop_run.run("spec", "check", "--json", cwd=REPO).stdout)["content"]


def expected(finding):
    """The why of a known open finding (`EXPECTED`), or None."""
    return EXPECTED.get(" ".join([finding.code] + list(finding.ids)))


@pytest.fixture(scope="session")
def live_expected():
    """`expected`, for a test module, which cannot import this conftest by name."""
    return expected


@pytest.fixture(scope="session", autouse=True)
def batch_templates(tmp_path_factory):
    """batch_templates' templates kept under the session's (the xdist worker's) temporary directory."""
    import batch_templates
    batch_templates.FACTORY = tmp_path_factory


@pytest.fixture
def backlog_repo(tmp_path):
    """A git repository with an identity whose spec/index.md names the context `ex.com/prod/ctx`, all committed: the
    repository the backlog's script tests run `work` in."""
    import subprocess

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, capture_output=True, text=True, check=True)
    git("init", "-q", "-b", "main")
    for key, value in (("user.name", "T"), ("user.email", "t@example.com"), ("commit.gpgsign", "false")):
        git("config", key, value)
    (tmp_path / "spec").mkdir()
    (tmp_path / "spec/index.md").write_text("---\nid: bounded-context/ex.com/prod/ctx\n---\n# ctx\n")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    return tmp_path


GENERATE_SPEC = pathlib.Path(__file__).resolve().parent / "fixtures" / "generate" / "repo" / "spec"


@pytest.fixture
def ready_repo(backlog_repo):
    """`backlog_repo` with the codified spec of fixtures/generate/repo/ over its spec/, less the uncodified
    `legacy.md`, its index naming the context `ex.com/prod/ctx`, all committed (plan 3, D17): the repository an item's
    lines are written and readied in."""
    import re
    import shutil
    import subprocess
    shutil.copytree(GENERATE_SPEC, backlog_repo / "spec", dirs_exist_ok=True)
    (backlog_repo / "spec" / "capabilities" / "legacy.md").unlink()
    index = backlog_repo / "spec" / "index.md"
    index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", index.read_text(), count=1))
    for args in (("add", "-A"), ("commit", "-q", "-m", "a codified spec")):
        subprocess.run(["git", *args], cwd=backlog_repo, capture_output=True, text=True, check=True)
    return backlog_repo


# What the fixture's work-queue holds that spec check fails, which `batch_repo` takes out (reviews r36, i1704)
UNRULED = (("### [r2] `work start` starts a proposed initiative (2)\nWhile an initiative is `proposed`, when the person "
            "runs `work start` on the initiative, `work` shall exit successfully.\n\n```given\nan initiative i1 that is "
            "`proposed`\n```\n\n"), "\n```given\nan initiative i1 that is `proposed`\n```\n")


@pytest.fixture
def batch_outside(tmp_path_factory):
    """The directory beside a batch repository: its bare remote, the stand-in gh and the stand-in's files."""
    return tmp_path_factory.mktemp("outside")


@pytest.fixture
def batch_repo(ready_repo, batch_outside, monkeypatch):
    """`ready_repo` with a bare repository in `batch_outside` as its `origin` (`main` pushed) and a committed
    `.shop/delivery.toml` whose `[batch] tests` is `python3 -c pass` and whose `[review] checks` is empty (a test of
    the brief's runs sets its own: test_batch_brief's `configure`); `gh` is the stand-in (D20), and no git or gh
    reaches a network or asks for a password (plan 4, Task 1)."""
    import subprocess

    from batch_testing import gh_env
    from plumbing import layout

    def git(*args):
        subprocess.run(["git", *args], cwd=ready_repo, capture_output=True, text=True, check=True)
    (ready_repo / ".shop").mkdir(exist_ok=True)
    (ready_repo / ".shop" / "delivery.toml").write_text('[batch]\ntests = "python3 -c pass"\n\n[review]\nchecks = []\n')
    # supervision's groups have no scenario (g2 can have none): left out, so the spec a batch merges holds v_s3
    # (reviews r35, i1702)
    layout.located(ready_repo).capability("supervision").unlink()
    # work-queue#r1's given block (v15m) and r2, which has it too, taken out, so the spec a batch merges violates
    # no rule (reviews r36, i1704)
    queue = layout.located(ready_repo).capability("work-queue")
    text = queue.read_text()
    for part in UNRULED:
        text = text.replace(part, "", 1)
    queue.write_text(text)
    git("add", "-A")
    git("commit", "-q", "-m", "delivery")
    subprocess.run(["git", "init", "-q", "--bare", str(batch_outside / "origin.git")], check=True, capture_output=True)
    for key in ("maintenance.auto", "receive.autogc"):      # a push drops the root conftest.py's GIT_CONFIG_*
        git("--git-dir", str(batch_outside / "origin.git"), "config", key, "false")
    git("remote", "add", "origin", str(batch_outside / "origin.git"))
    git("push", "-q", "origin", "main")
    for key, value in gh_env(batch_outside).items():
        monkeypatch.setenv(key, value)
    return ready_repo
