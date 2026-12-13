"""analysis-tools' platform of the toolchain (toolchain r36-r41, b1122, i1552), beside
analysis_tools_handlers_grammar.py: the platform whose support or machine a Given says is the one `tools` sees, as a
sitecustomize on PYTHONPATH tells its `platform` module (analysis_tools_world's `gf_stub`); the platform note of the
toolchain is the hook's text of it (tools_session's PLATFORM_NOTE)."""
import sys

from vocab import handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from scenarios import analysis_tools_handlers as h

# the system and machine `platform` answers with on a supported platform and on each machine; the other one is an
# Intel Mac, told from Apple silicon by its processor alone
PLATFORMS = {"supported": ("Linux", "x86_64"), "macos-arm64": ("Darwin", "arm64"), "other-machine": ("Darwin", "x86_64")}


for _kind in ("platform", "platform note"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


@four("GivenK_A", "platform", "analysis-tools")
def given_platform(step):
    """`the support of the platform p1 is `supported``, `the machine of this platform is `macos-arm64``: the platform
    `tools` runs on, which a refusal names by its system and machine; one that `is not` a machine is the supported."""
    step.context["platform"] = PLATFORMS["supported" if " is not " in step.text else h.bare(step.values[0])]
    h.named(step)["platform"] = "%s %s" % step.context["platform"]


@four("GivenDoes", "has", "analysis-tools")
def given_toolchain_has(step):
    """`this toolchain has the platform p1`: the platform `tools` runs on; `... the platform note p2`: p2 is the
    hook's note of the platform the grammar tools need."""
    kind = " ".join(step.nps[0].split()[:-1])
    if kind == "the platform":
        return None
    if kind != "the platform note":
        return False
    h.named(step)[step.names[-1]] = platform_note()


@four("ThenPrints", "`tools`", "analysis-tools")
def prints_note(step):
    """`... notifies the session s1 of the platform note p2`: said in place of the installation, which the hook
    does not say; then analysis_tools_handlers_thens' `prints` checks the note itself."""
    if any(h.named(step).get(h.name_of(np)) == platform_note() for np in step.nps):
        out = step.context["result"].stdout
        assert "tools install" not in out, out
    return False


@four("ThenPrintsNot", "`tools`", "analysis-tools")
def prints_no_note(step):
    """`... does not notify the session s1 of the platform note p1`, named first here: the hook says neither the note
    nor the devcontainer it sends to."""
    if not any(np.startswith("the platform note") for np in step.nps):
        return False
    out = step.context["result"].stdout
    assert platform_note() not in out and "devcontainer" not in out, out


@four("ThenDoes", "has", "analysis-tools")
def has_note(step):
    """`this toolchain has the platform note p1`: p1 is the note the Then before it looked for."""
    if not step.nps[0].startswith("the platform note"):
        return False
    h.named(step)[step.names[-1]] = platform_note()


def platform_note():
    import tools_session
    return tools_session.PLATFORM_NOTE
