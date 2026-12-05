"""release/publish.py (b1084, decision 0172): a tagged release's shopfloor/plugin/ split out and pushed to the
published repository's main as a fast-forward, its tag pushed on the split commit and its GitHub release made with
the version's CHANGELOG section, GH_TOKEN kept from gh; refused, changing nothing, without the tag on main, with a
manifest of another version or a remote that diverged; a second run changes nothing; --check names a published
repository behind the newest tag. Run in publish_world's fixture: a bare remote and a fake gh, no network."""
import pytest
from publish_world import World, git, outcome


@pytest.fixture
def world(tmp_path):
    made = World(tmp_path)
    made.release("0.1.0")
    made.release("0.2.0")
    return made


def test_publishing_pushes_the_split_and_its_tag_and_makes_the_release(world):
    result = world.publish("0.2.0")
    assert result.returncode == 0, result.stderr
    assert outcome(result).startswith("outcome: published v0.2.0")
    refs = world.remote_refs()
    assert refs["refs/tags/v0.2.0"] == refs["refs/heads/main"]
    files = git(world.tmp, "--git-dir", str(world.remote), "ls-tree", "-r", "--name-only", "main").split()
    assert sorted(files) == [".claude-plugin/plugin.json", "CHANGELOG.md", "README.md"]
    history = git(world.tmp, "--git-dir", str(world.remote), "log", "--format=%s", "main").splitlines()
    assert history == ["release 0.2.0", "release 0.1.0"]
    creates = [c for c in world.calls() if c["args"][:2] == ["release", "create"]]
    assert [c["args"][:7] for c in creates] == [["release", "create", "v0.2.0", "--repo", "o/shopfloor",
                                                 "--title", "v0.2.0"]]
    assert not any(c["token"] for c in world.calls())
    notes = world.releases()["v0.2.0"]
    assert "What 0.2.0 changed." in notes and "0.1.0" not in notes
    assert git(world.root, "branch", "--format=%(refname:short)") == "main"


def test_a_second_run_changes_nothing_and_says_it_is_published(world):
    world.publish("0.2.0")
    refs, calls = world.remote_refs(), len(world.calls())
    result = world.publish("0.2.0")
    assert result.returncode == 0, result.stderr
    assert "already published" in outcome(result)
    assert world.remote_refs() == refs
    assert not any(c["args"][:2] == ["release", "create"] for c in world.calls()[calls:])
    assert git(world.root, "branch", "--format=%(refname:short)") == "main"


def test_a_later_release_fast_forwards_the_published_main(world):
    world.publish("0.1.0")
    first = world.remote_refs()["refs/heads/main"]
    assert world.publish("0.2.0").returncode == 0
    refs = world.remote_refs()
    assert refs["refs/tags/v0.1.0"] == first
    assert git(world.tmp, "--git-dir", str(world.remote), "merge-base", "--is-ancestor", first, "main") == ""
    assert set(world.releases()) == {"v0.1.0", "v0.2.0"}


def unchanged(world, result, *named):
    """A refusal: one outcome line naming each of `named`, nothing pushed, gh asked for nothing."""
    line = outcome(result)
    assert line.startswith("outcome: refused"), line
    for text in named:
        assert text in line, line
    assert world.calls() == []
    assert "publish" not in git(world.root, "branch", "--format=%(refname:short)")


def test_a_missing_tag_is_refused(world):
    result = world.publish("0.3.0")
    unchanged(world, result, "v0.3.0")
    assert world.remote_refs() == {}


def test_a_tag_off_main_is_refused(world):
    git(world.root, "checkout", "-q", "-b", "side")
    world.release("0.3.0")
    git(world.root, "checkout", "-q", "main")
    result = world.publish("0.3.0")
    unchanged(world, result, "v0.3.0", "main")
    assert world.remote_refs() == {}


def test_a_manifest_of_another_version_is_refused(world):
    world.commit("0.2.0", message="not bumped")
    git(world.root, "tag", "-a", "v0.3.0", "-m", "v0.3.0")
    result = world.publish("0.3.0")
    unchanged(world, result, "0.3.0", "0.2.0", "plugin.json")
    assert world.remote_refs() == {}


def test_a_remote_that_diverged_is_refused(world):
    other = world.tmp / "other"
    git(world.tmp, "init", "-q", "-b", "main", str(other))
    (other / "x").write_text("x")
    git(other, "add", "x")
    git(other, "commit", "-q", "-m", "elsewhere")
    git(other, "push", "-q", str(world.remote), "main")
    refs = world.remote_refs()
    result = world.publish("0.2.0")
    unchanged(world, result, "non-fast-forward", refs["refs/heads/main"][:12])
    assert world.remote_refs() == refs


def test_check_names_a_remote_behind_the_newest_tag(world):
    world.publish("0.1.0")
    behind, calls = world.remote_refs()["refs/heads/main"], len(world.calls())
    result = world.publish("--check")
    assert result.returncode == 1
    line = outcome(result)
    assert line.startswith("outcome: behind") and "v0.2.0" in line and behind[:12] in line, line
    assert len(world.calls()) == calls


def test_check_names_an_empty_remote_behind(world):
    result = world.publish("--check")
    assert result.returncode == 1
    assert outcome(result).startswith("outcome: behind") and "v0.2.0" in outcome(result)


def test_check_says_a_remote_at_the_newest_tag_is_current(world):
    world.publish("0.2.0")
    refs = world.remote_refs()
    result = world.publish("--check")
    assert result.returncode == 0, result.stderr
    assert outcome(result).startswith("outcome: current") and "v0.2.0" in outcome(result)
    assert world.remote_refs() == refs
