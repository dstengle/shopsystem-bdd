"""Handlers of a batch advanced in review (batches r214, r218-r222, b1002, b1005): over batches_world's batch, a batch
the scenario gives `in-review` built `building` with its tasks done and submitted by `work batch review` before the
advance (`submitted`), so that its pull request is the proposed change and its branch is pushed; a findings file that
holds a reply is the brief of its next review written by `work batch brief` and the reply saved at its findings file
(batches_handlers_advance_head's Givens of the brief and its head after it; each review finding on the proposed change a
`fix now` finding on the batch's in-batch item, or `None.`). The Thens read the review folder and the review the advance
kept off the batch step and the base branch."""
import re
import sys
from pathlib import Path

import backlog_items

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")


def _advance():
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_advance.py"))


def advancing(step):
    return _advance().advancing(step)


def first(template, term):
    return _advance().first(template, term)


def title(name):
    return "the reviewer's finding %s" % name


def reply(step, batch):
    """The reply of pr-reviewer: each review finding on the proposed change `fix now` on the in-batch item."""
    items = [i for i, f in step.context["given"]["item"].items() if f.get("batch") == batch]
    item = next(B.ident(i) for i in items if backlog_items.find(step.repo, B.ident(i)).status == "in-batch")
    found = "\n\n".join("### Important fix now: %s\n- item: %s\n- where: src/%s.txt\nWhat the reviewer found." % (
        title(n), item, item) for n in step.context.get("on_change", ())) or "None."
    return "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\n%s\n" % found


def submitted(step, batch):
    """The batch submitted by `work batch review`, and, when a findings file holds a reply, its next review's brief
    written and the reply saved at the brief's findings file."""
    n = T.batch_name(step, batch)
    done = T.run_batch(step, "review", n)
    assert done.returncode == 0, (done.stdout, done.stderr)
    if not (step.context.get("replied") or step.context.get("briefed")):
        return
    done = T.run_batch(step, "brief", n)
    assert done.returncode == 0, (done.stdout, done.stderr)
    brief = step.repo / done.stdout.strip().splitlines()[-1]
    path = next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                if line.startswith("Findings file: "))
    if step.context.get("replied") or step.context.get("moved"):
        (step.repo / path).write_text(reply(step, batch), encoding="utf-8")
    _advance()._module("batches_handlers_advance_head").after_brief(step, batch, brief)


for kind in ("review brief", "findings file", "reply", "proposed change", "head"):
    @first("GivenK", kind)
    def given_outcome(step):
        """`a review brief r1`, `a findings file f1`, `a reply r2`, `a proposed change p1`: what the advance, or the
        world's submit and brief, make."""
        if not advancing(step):
            return False


@first("GivenDoes", "holds")
def holds_reply(step):
    """`the review folder r1 holds the findings file f1` (the brief's), `the findings file f1 holds the reply r2` (a
    reply saved at it), `no review folder of the batch b1 holds a findings file` (none saved)."""
    if not advancing(step):
        return False
    if step.text.startswith("no review folder of the batch "):
        return None
    kinds = [k for k, _ in parts(step)]
    if kinds == ["findings file", "reply"]:
        step.context["replied"] = True
    elif kinds != ["review folder", "findings file"]:
        return False


@first("GivenDoes", "has")
def has_change(step):
    """`the batch b1 has the proposed change p1`: its pull request, which the world's submit opens."""
    if not advancing(step) or [k for k, _ in parts(step)] not in (["batch", "proposed change"],
                                                                   ["batch", "pull request"]):
        return False


@first("GivenDoes", "on")
def on_change(step):
    """`the review finding r3 is on the proposed change p1`: a `fix now` finding of the reply, the first the review
    records (`f<m>` in the order the Givens say them); `no review finding is on the proposed change p1`: none."""
    if not advancing(step):
        return False
    if step.text.startswith("no "):
        return None
    name = parts(step)[0][1]
    step.context.setdefault("on_change", []).append(name)
    T.given(step, "review finding", name)["fid"] = "f%d" % len(step.context["on_change"])


def _content(step):
    return _advance()._next()._step(step)


@first("ThenDoes", "keep")
def keeps_folder(step):
    """`the batches service keeps the review folder r2`: the review folder the batch step returns holds a brief."""
    kind, name = parts(step)[-1]
    if kind != "review folder" or not step.context.get("advancing"):
        return False
    folder = _content(step)["review folder"]
    assert folder and (Path(folder) / "brief.md").is_file(), (step.text, _content(step))
    step.context.setdefault("review_folders", {})[name] = folder


@first("ThenDoes", "has")
def has_kept(step):
    """`the batch b1 has the review folder r2` (the batch's next review's, `batch-<n>-review-<k>`), `the batch b1
    has the review r4` (the review the advance concluded, kept as `.shop/batches/<n>/review-<k>.md`)."""
    (k1, n1), (k2, n2) = parts(step)
    if k1 != "batch" or k2 not in ("review folder", "review") or not step.context.get("advancing"):
        return False
    batch = T.batch_name(step, n1)
    if k2 == "review folder":
        folder = Path(step.context.get("review_folders", {}).get(n2, ""))
        assert folder.name.startswith("%s-review-" % batch), (step.text, folder)
        return
    k = step.context.get("concluded", {}).get(n2)
    assert k and (step.repo / ".shop" / "batches" / batch.split("-")[1] / ("review-%d.md" % k)).is_file(), (
        step.text, k)


@first("ThenDoes", "holds")
def holds_brief(step):
    """`the review folder r2 holds the review brief r1`: its `brief.md`, of the batch at its branch's head."""
    (k1, n1), (k2, _) = parts(step)
    if (k1, k2) != ("review folder", "review brief") or not step.context.get("advancing"):
        return False
    brief = Path(step.context["review_folders"][n1]) / "brief.md"
    text = brief.read_text(encoding="utf-8")
    batch = _content(step)["batch"]
    head = T.git(step, "rev-parse", batch).strip()
    assert "\nBatch: %s\n" % batch in text and "\nHead: %s\n" % head in text, (step.text, text)


@four("ThenDoes", "conclude", *BOTH)
def concludes(step):
    """`the batches service concludes the review r4`: a commit of `work batch reviewed` recording the batch's review."""
    batch = _content(step)["batch"]
    subjects = _advance()._subjects(step)
    found = [re.match(r"work batch reviewed: %s review (\d+) -> " % batch, s) for s in subjects]
    found = [int(m.group(1)) for m in found if m]
    assert found, (step.text, subjects, _content(step))
    step.context.setdefault("concluded", {})[parts(step)[-1][1]] = found[0]
