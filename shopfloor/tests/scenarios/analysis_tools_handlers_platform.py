"""analysis-tools' platform of the toolchain (toolchain r32, r36, r37, b1122), beside analysis_tools_handlers_grammar.py:
the platform a Given says is `supported` or `unsupported` is the one `tools` sees, Linux x86_64 or macOS arm64, as a
sitecustomize on PYTHONPATH tells its `platform` module; the platform note of the toolchain is the hook's text of it
(tools_session's PLATFORM_NOTE)."""
import os
import sys

from vocab import handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h

# the system and machine `platform` answers with on a platform of each support
PLATFORMS = {"supported": ("Linux", "x86_64"), "unsupported": ("Darwin", "arm64")}
SITE = "import platform\nplatform.system = lambda: %r\nplatform.machine = lambda: %r\n"


for _kind in ("platform", "platform note"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


@four("GivenK_A", "platform", "analysis-tools")
def given_support(step):
    """`the support of the platform p1 is `unsupported``: `tools` runs on macOS arm64, `supported` on Linux x86_64."""
    if "support" not in step.text:
        return False
    site = h.outside(step)
    (site / "sitecustomize.py").write_text(SITE % PLATFORMS[h.bare(step.values[0])])
    env = step.context.setdefault("env", {})
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(site), env.get("PYTHONPATH", os.environ.get("PYTHONPATH"))]))


@four("GivenDoes", "has", "analysis-tools")
def given_toolchain_has(step):
    """`this toolchain has the platform p1`: the platform `tools` runs on; `... the platform note p2`: p2 is the
    hook's note of the platform the grammar tools need."""
    kind = " ".join(step.nps[0].split()[:-1])
    if kind == "the platform":
        return None
    if kind != "the platform note":
        return False
    import tools_session
    h.named(step)[step.names[-1]] = tools_session.PLATFORM_NOTE


@four("ThenPrints", "`tools`", "analysis-tools")
def prints_note(step):
    """`... notifies the session s1 of the platform note p2`: said in place of the installation, which the hook
    does not say; then analysis_tools_handlers_thens' `prints` checks the note itself."""
    if any(h.named(step).get(h.name_of(np)) == platform_note() for np in step.nps):
        out = step.context["result"].stdout
        assert "tools install" not in out, out
    return False


def platform_note():
    import tools_session
    return tools_session.PLATFORM_NOTE
