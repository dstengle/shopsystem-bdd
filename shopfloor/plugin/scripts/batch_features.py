"""The features of a batch's workspace written again by the generator the workspace holds (batches r530-r533, b893): an
item that changes the feature generator commits no feature itself (r379), and the batch's rebuild writes them with the
base's generator, so before the tests of a finish (`finishing`, in the task's workspace) and of a submit (`keep`, once
every task's branch is merged; a base merge's resubmit alike, `keeping`) each service capability's feature is written
by the workspace's own generator (batch_generator's `written`). Those that differ from what the workspace holds are
kept in one commit of the batch, its subject batch_commits' `REWRITTEN` after the batch's name, which is no task's
change: the checks of a task's commits and the merge of its branch leave it out. Where nothing differs, or the workspace
holds no generator of its own, nothing is written. A refused finish takes its commit back (U17)."""
import contextlib
import subprocess

import batch_generator
import batch_plan
import features_generate
import spec_read
from batch_commits import REWRITTEN
from batch_git import git, is_tree, tree_path, uncommitted
from plumbing import layout
from plumbing.shop_files import Refused


def _rewritten(tree, command):
    """{path: its text, or None when the generator writes none} of each feature the workspace's own generator writes
    otherwise than the workspace holds it; refused when that generator does not run to its end."""
    lay = layout.located(tree)
    paths = [p for p in sorted(lay.capabilities.glob("*.md"))
             if spec_read.capability(p).frontmatter.get("group") == "service"]
    try:
        texts = batch_generator.written(tree, paths)
    except features_generate.GenerateError as err:
        raise Refused("%s: the feature generator of %s does not write its features: %s" % (command, tree, err)) from None
    held = {lay.feature(path.stem): text for path, text in texts.items()}
    return {path: text for path, text in held.items() if text != (path.read_text() if path.is_file() else None)}


def keep(tree, batch, items, whose, command):
    """The commit that keeps the features the workspace `tree` of the batch named `batch` holds otherwise than its own
    generator writes them, citing `items` (`whose` the workspace, in its subject); None when there is none."""
    found = _rewritten(tree, command)
    if not found:
        return None
    for path, text in found.items():
        if text is None:
            path.unlink()
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    paths = [layout.located(tree).relative(path) for path in found]
    git(tree, "add", "-A", "--", *paths)
    git(tree, "commit", "-q", "-m", "%s: %s %s\n\n%s" % (
        batch, REWRITTEN, whose, "\n".join("Item: %s" % item for item in items)), "--", *paths)
    return git(tree, "rev-parse", "HEAD").stdout.strip()


@contextlib.contextmanager
def keeping(tree, batch, items, whose, command):
    """`keep`, its commit taken back when the block is refused or fails, unless the branch has moved on since."""
    made = keep(tree, batch, items, whose, command)
    try:
        yield
    except BaseException:
        if made and git(tree, "rev-parse", "HEAD").stdout.strip() == made:
            subprocess.run(["git", "reset", "-q", "--keep", "%s^" % made], cwd=tree, capture_output=True)
        raise


@contextlib.contextmanager
def finishing(root, name, tid, command="work batch done"):
    """`keeping` over the finish of the task `tid`, in its workspace; a task or a workspace the finish refuses before it
    checks any change is left as it is."""
    batch = batch_plan.find(root, name)
    task = batch_plan.task(batch, tid, command)
    tree = tree_path(root, "%s-%s" % (batch.name, task.task))
    if batch.status != "building" or task.status not in ("running", "done") or not is_tree(
            tree, task.branch) or uncommitted(tree):
        yield
        return
    with keeping(tree, batch.name, [task.item], task.task, command):
        yield
