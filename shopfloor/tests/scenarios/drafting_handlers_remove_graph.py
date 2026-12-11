"""drafting's graph line taken out of an item (r141, r142, r143, i1430): in readiness_world's codified spec, the item
holds a block of work-queue with its own group g4 of one line (`work-queue#r5`), a second group g5 of another, and
the graph line `graph: [g4 queue.start]` joining g4 to `queue.start`. Of r141, `work line <item> --remove
work-queue#r5` takes the line out, its group and the group's graph line with it; of r142, `work line <item>
--remove-graph work-queue#g4` takes the graph line out alone, the group kept; of r143, the item holds no graph line,
the same command refused: the Thens of the refusal (an error exit, no usage error, the item as it was, nothing
committed) and the graph line it names. Each a `local` handler that takes a step of those scenarios (`mine`) and
returns False on any other."""
import re
import sys

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
R = sys.modules["shop_readiness_world"]
local = W.local
GRAPH_LINE = "%s#g4" % R.CAPABILITY
LINE = "%s#r5" % R.CAPABILITY
PAIR = "graph: [g4 queue.start]"
OTHER = ("\n\n#### [g5] Abandoning an initiative keeps it\n- [r6] When the person runs `work abandon` on an "
         "initiative, `work` shall commit the initiative.")


def _tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return set(found.tags) if sys.modules["vocab"].origin(step.request.node) == "drafting" and found else set()


def mine(step):
    """True when the step is of drafting's scenario of r141, r142 or r143."""
    return bool({"r141", "r142", "r143"} & _tags(step))


def _block(held):
    """The item's block of work-queue: the graph line when `held`, the group g4 of one line, the group g5."""
    text = R.block("Starting an initiative sets it started", R.PASSING) + OTHER
    return text.replace("\n\n", "\n\n%s\n\n" % PAIR, 1) if held else text


@local("GivenK")
@local("GivenDoesNot")
@local("GivenDoes")
def given_named(step):
    """a requirement, a requirement group, an item, a graph line, that the item holds them or not: what the When
    writes."""
    return None if mine(step) else False


@local("WhenRuns")
@local("WhenRequests")
def remove(step):
    """`work line <item> --remove work-queue#r5` (r141) or `--remove-graph work-queue#g4` (r142, r143), on the item
    written with the graph line but of r143."""
    if not mine(step):
        return False
    item = step.context["holder"] = re.search(r"\bthe item (i\d+)", " ".join(W.scenario_texts(step))).group(1)
    R.codify(step)
    held = "r143" not in _tags(step)
    step.context["before"] = B.write_item(step, item, status="shaped",
                                          sections={"Requirements": _block(held)}).read_text()
    option = ("--remove", LINE) if "r141" in _tags(step) else ("--remove-graph", GRAPH_LINE)
    B.run_work(step, "line", B.ident(item), *option, **R.NO_INPUT)
    return None


def _committed(step):
    """The item's text as committed, its file clean; `work` exited 0."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    rel = step.context["items"][step.context["holder"]]
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    return W.git(step.repo, "show", "HEAD:%s" % rel)


@local("ThenDoesNot")
def not_kept(step):
    """the item i1 does not hold the graph line g1, the drafting service does not keep it: the item as committed has
    no graph line and its group g5 still; of r141 neither the line nor its group g4, of r142 both kept."""
    if not mine(step) or "graph line" not in step.text or "r143" in _tags(step):
        return False
    text = _committed(step)
    assert "graph:" not in text and "[g5]" in text, (step.text, text)
    assert ("[g4]" in text) == ("r142" in _tags(step)), (step.text, text)
    return None


@local("ThenDoes")
def refused(step):
    """r143: refuses this request (an error exit, no usage error, the item as it was, nothing committed); names the
    graph line g1, `work-queue#g4`, in what `work` printed."""
    if not mine(step) or "r143" not in _tags(step):
        return False
    done = step.context["result"]
    if step.term in ("refuses", "refuse"):
        rel = step.context["items"][step.context["holder"]]
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert (step.repo / rel).read_text() == step.context["before"], step.text
        assert W.git(step.repo, "rev-parse", "HEAD").strip() == step.context["head"], step.text
        return None
    if step.term in ("names", "name") and "graph line" in step.text:
        said = done.stdout + done.stderr
        assert GRAPH_LINE in said, (step.text, said)
        return None
    return False
