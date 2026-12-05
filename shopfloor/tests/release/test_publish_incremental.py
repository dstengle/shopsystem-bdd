"""release/publish.py splits over the commits since the newest tag already published (b1091, decision 0172): a
fixture with two releases, the first published; the second's publish and --check give the same split commit as a
whole split, a merge of a branch begun before the first tag included, and the split walks no commit before the first
tag; with no tag published, or only tags this repository lacks, the whole history is split; a published tag that is
not the split of that tag is refused, naming it. Run in publish_world's fixture: a bare remote and a fake gh."""
import sys

import pytest
from publish_world import RELEASE, World, git, outcome

sys.path.insert(0, str(RELEASE))
import published_git  # noqa: E402
import split_since  # noqa: E402


def change(world, path, text, message):
    """A commit on the current branch writing `text` to the context folder's file `path`."""
    target = world.context / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    git(world.root, "add", "-A")
    git(world.root, "commit", "-q", "-m", message)


@pytest.fixture
def world(tmp_path):
    """Commits before v0.1.0 (in and out of the plugin), v0.1.0 published, then a branch begun before v0.1.0
    merged, more commits and v0.2.0."""
    made = World(tmp_path)
    for n in range(4):
        change(made, "plugin/notes%d.md" % n, "note %d\n" % n, "early plugin %d" % n)
        change(made, "spec.md", "spec %d\n" % n, "early spec %d" % n)
    git(made.root, "branch", "side")
    made.release("0.1.0")
    assert made.publish("0.1.0").returncode == 0
    git(made.root, "checkout", "-q", "side")
    change(made, "plugin/side.md", "from the side\n", "side plugin")
    change(made, "spec.md", "side spec\n", "side spec")
    git(made.root, "checkout", "-q", "main")
    change(made, "plugin/README.md", "the plugin, later\n", "later plugin")
    git(made.root, "merge", "-q", "--no-ff", "-m", "merge side", "side")
    change(made, "spec.md", "later spec\n", "later spec")
    made.release("0.2.0")
    return made


def whole_split(world, tag):
    """The split git subtree gives of `tag` over the whole history."""
    shop = published_git.Shop(world.context)
    return shop.split(shop.commit_of(tag))


def since(world, older, newer):
    return git(world.root, "rev-list", "%s..%s" % (older, newer)).split()


def test_a_later_publish_gives_the_whole_split_over_the_commits_since(world):
    result = world.publish("0.2.0")
    assert result.returncode == 0, result.stderr
    line = outcome(result)
    assert line.startswith("outcome: published v0.2.0"), line
    walked = len(since(world, "v0.1.0", "v0.2.0"))
    assert "%d commits since the published v0.1.0" % walked in line, line
    refs = world.remote_refs()
    assert refs["refs/heads/main"] == refs["refs/tags/v0.2.0"] == whole_split(world, "v0.2.0")


def test_the_split_walks_no_commit_before_the_published_tag(world):
    shop = published_git.Shop(world.context)
    published = published_git.Published(shop, str(world.remote))
    made = split_since.split(shop, published, shop.commit_of("v0.2.0"))
    assert made.commit == whole_split(world, "v0.2.0")
    assert made.base == "v0.1.0"
    assert sorted(made.walked) == sorted(since(world, "v0.1.0", "v0.2.0"))
    early = set(git(world.root, "rev-list", "v0.1.0").split())
    assert early.isdisjoint(made.walked)


def test_check_says_current_from_the_split_since_the_published_tag(world):
    assert world.publish("0.2.0").returncode == 0
    result = world.publish("--check")
    assert result.returncode == 0, result.stderr
    line = outcome(result)
    assert line.startswith("outcome: current") and "v0.2.0" in line, line
    assert "0 commits since the published v0.2.0" in line, line


def test_check_names_the_split_since_the_published_tag_behind(world):
    published = world.remote_refs()["refs/heads/main"]
    result = world.publish("--check")
    assert result.returncode == 1
    line = outcome(result)
    assert line.startswith("outcome: behind") and published[:12] in line, line
    assert whole_split(world, "v0.2.0")[:12] in line, line
    assert "since the published v0.1.0" in line, line


def test_with_no_tag_published_the_whole_history_is_split(tmp_path):
    made = World(tmp_path)
    change(made, "plugin/notes.md", "note\n", "early plugin")
    made.release("0.1.0")
    result = made.publish("0.1.0")
    assert result.returncode == 0, result.stderr
    assert "the whole history" in outcome(result)
    assert made.remote_refs()["refs/heads/main"] == whole_split(made, "v0.1.0")


def test_a_published_tag_this_repository_lacks_is_not_built_on(tmp_path):
    made = World(tmp_path)
    made.release("0.1.0")
    git(made.root, "push", "-q", str(made.remote), "v0.1.0:refs/tags/v9.9.9")
    result = made.publish("--check")
    assert "the whole history" in outcome(result), outcome(result)


def test_a_published_tag_that_is_not_its_split_is_refused(world):
    other = world.tmp / "edited"
    git(world.tmp, "clone", "-q", "-b", "main", str(world.remote), str(other))
    (other / "README.md").write_text("edited by hand\n")
    git(other, "commit", "-q", "-am", "edited")
    git(other, "push", "-q", "-f", "origin", "HEAD:refs/tags/v0.1.0")
    refs, calls = world.remote_refs(), len(world.calls())
    result = world.publish("0.2.0")
    line = outcome(result)
    assert result.returncode == 1
    assert line.startswith("outcome: refused") and "v0.1.0" in line, line
    assert world.remote_refs() == refs
    assert not any(c["args"][:2] == ["release", "create"] for c in world.calls()[calls:])
    assert "publish" not in git(world.root, "branch", "--format=%(refname:short)")


def test_a_published_tag_of_the_same_files_but_another_commit_is_refused(world):
    other = world.tmp / "reworded"
    git(world.tmp, "clone", "-q", "-b", "main", str(world.remote), str(other))
    git(other, "commit", "-q", "--amend", "-m", "reworded by hand")
    git(other, "push", "-q", "-f", "origin", "HEAD:refs/tags/v0.1.0")
    result = world.publish("--check")
    line = outcome(result)
    assert result.returncode == 1
    assert line.startswith("outcome: refused") and "not the split of v0.1.0" in line, line
