"""What a batch's change is published through, checked when a batch is opened (b394, batches r229, r230): "no shared
store exists" is the world's repository with no `origin` (batches_world adds one, taken away just before the run), and
"the access of this issue host is `denied`" the stand-in gh refusing `gh auth status` (`$STUB_GH_FAIL`). The Thens:
the refusal names the shared store (the remote looked for, `origin`) or the issue host, and the reason."""
import sys

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four = F.four
NO_STORE = "no shared store"


def _no_store(step):
    """Before `work batch <command>` runs: the world's `origin` removed, so the repository has no remote."""
    if step.context.get("no_store"):
        T.git(step, "remote", "remove", "origin")


T.BEFORE_RUN.append(_no_store)


@four("GivenDoes", "exist", "batches")
@four("GivenDoesNot", "exist", "batches")
def no_shared_store(step):
    if NO_STORE not in [step.subject, *step.nps]:
        return False
    step.context["no_store"] = True


@W.local("GivenK_A", "issue host")
def issue_host_access(step):
    if step.attribute != "access" or [v.strip("`") for v in step.values] != ["denied"]:
        return False
    step.context.setdefault("env", {})["STUB_GH_FAIL"] = "auth status"


def _said(step):
    done = step.context["result"]
    return done.stdout + done.stderr


@four("ThenDoes", "name", "batches")
def names_store_or_host(step):
    """`names this shared store`: the refusal says no shared store and names the remote looked for; `names this
    issue host`: it names the issue host."""
    if step.nps == ["this shared store"] and step.context.get("no_store"):
        said = _said(step)
        assert "%s: " % NO_STORE in said and "`origin`" in said, (step.text, said)
    elif step.nps == ["this issue host"]:
        said = _said(step)
        assert "issue host" in said, (step.text, said)
    else:
        return False
