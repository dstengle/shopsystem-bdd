"""The corrections under way of a batch's review findings (batches r399, r402-r404, i1486): a correction is kept when
the driver requests it of an implementer and dropped when the batch is resumed, so a run that was killed leaves none
that keeps the next run from asking for it again. A finding's status says whether a commit cites it
(batch_finding_status); these say whether a correction was already asked for, so that a node run routed while another
finding's correction is under way does not ask for that one twice.

They are the findings' ids in `corrections.json` beside the batch brief (batch_driver), never committed, written by
`work batch route` as it requests the corrections (batch_route_review). Two node runs routed at once read and keep them
under one lock (`claim`), so only one of them asks for a correction.

A correction that completed is kept in `corrected.json` beside them, with the head of the review it followed
(`complete`, i1820), as `work batch route` routes it: it may have left no commit of its own, where the amendment made as
its open question was settled already settles the finding (batch_fix's `corrections`). A resume leaves it."""
import fcntl
import json
from contextlib import contextmanager

import batch_driver


def where(root, name):
    return batch_driver.path(root, name).with_name("corrections.json")


def kept(root, name):
    """The ids of the review findings of the batch `name` with a correction kept, in the order they were kept."""
    path = where(root, name)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []


@contextmanager
def _locked(root, name):
    path = where(root, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path.with_name("corrections.lock"), "a") as handle:      # closing it gives the lock back
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield path


def claim(root, name, findings):
    """Those of `findings` (ids) with no correction kept, a correction of each now kept (r402, r403, r404)."""
    with _locked(root, name) as path:
        before = kept(root, name)
        new = [f for f in findings if f not in before]
        if new:
            path.write_text(json.dumps(before + new), encoding="utf-8")
        return new


def drop(root, name):
    """No correction kept: the batch is resumed (r399)."""
    with _locked(root, name) as path:
        path.unlink(missing_ok=True)


def _completed(root, name):
    path = where(root, name).with_name("corrected.json")
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def complete(root, name, finding, head):
    """The correction of `finding` kept as completed after the last review, the one of the commit `head` (r288)."""
    with _locked(root, name) as path:
        path.with_name("corrected.json").write_text(json.dumps(dict(_completed(root, name), **{finding: head})),
                                                    encoding="utf-8")


def completed(root, name, head):
    """The ids of the review findings with a correction completed after the last review, the one of the commit `head`:
    one completed before it corrects nothing a later review finds not fixed."""
    return {f for f, reviewed in _completed(root, name).items() if reviewed == head}
