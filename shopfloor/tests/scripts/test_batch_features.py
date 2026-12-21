"""batch_features over a repository that holds a generator of its own (b893): the features it writes otherwise kept in one
commit, taken back when the finish is refused unless the branch has moved on, a generator that fails refused with nothing
changed, and that commit left out of what the task's own commits touch (batch_commits' `touching_feature`, a chore's
paths, the merge's own paths, the fix loop's commits)."""
import backlog_chore
import batch_commits
import batch_features
import batch_fix
import batch_merge
import pytest
from batch_git import git
from plumbing import layout, plugin_home
from plumbing.shop_files import Refused

STAND_IN = '''import sys
args = sys.argv[1:]
out = args[args.index("--dir") + 1]
for name in args[args.index("--root") + 2:]:
    open("%s/%s.feature" % (out, name), "w").write("written again\\n")
'''


@pytest.fixture
def tree(tmp_path):
    """A repository of one service capability, its feature and a generator that writes the feature otherwise."""
    lay = layout.located(tmp_path)
    code = lay.code[0]
    for folder in (code, lay.capabilities, lay.features):
        folder.mkdir(parents=True)
    lay.index.write_text("# Index\n")
    lay.capability("a").write_text("---\nid: capability/ex.com/prod/ctx/a\nkind: capability\ngroup: service\n---\n\n# A\n")
    lay.feature("a").write_text("as the base writes it\n")
    _generator(tmp_path).write_text(STAND_IN)
    (code / "features_generate.py").write_text("")
    git(tmp_path, "init", "-q", "-b", "task")
    git(tmp_path, "config", "user.name", "t")
    git(tmp_path, "config", "user.email", "t@example.com")
    _commit(tmp_path, "the lines")
    return tmp_path


def _generator(tree):
    return layout.located(tree).code[0] / plugin_home.script("features").name


def _commit(tree, subject):
    git(tree, "add", "-A")
    git(tree, "commit", "-q", "--allow-empty", "-m", "%s\n\nItem: b1" % subject)


def _head(tree):
    return git(tree, "rev-parse", "HEAD").stdout.strip()


def _keep(tree):
    return batch_features.keep(tree, "batch-1", ["b1"], "t1", "work batch done")


def _refused_finish(tree, meanwhile=lambda: None):
    with pytest.raises(Refused, match="a check"), batch_features.keeping(tree, "batch-1", ["b1"], "t1", "work batch done"):
        assert layout.located(tree).feature("a").read_text() == "written again\n"
        meanwhile()
        raise Refused("a check")


def test_the_rewritten_features_are_one_commit_and_none_the_second_time(tree):
    before, lay = _head(tree), layout.located(tree)
    made = _keep(tree)
    assert git(tree, "rev-list", "%s..HEAD" % before).stdout.split() == [made]
    assert git(tree, "show", "--format=", "--name-only", made).stdout.split() == [lay.relative(lay.feature("a"))]
    assert _keep(tree) is None and _head(tree) == made


def test_a_feature_the_generator_writes_none_of_is_taken_out(tree):
    _generator(tree).write_text("")
    _commit(tree, "a generator that writes none")
    _keep(tree)
    assert not layout.located(tree).feature("a").exists() and git(tree, "status", "--porcelain").stdout == ""


def test_a_refused_finish_takes_the_commit_back(tree):
    before = _head(tree)
    _refused_finish(tree)
    assert _head(tree) == before and layout.located(tree).feature("a").read_text() == "as the base writes it\n"


def test_a_refused_finish_leaves_a_branch_that_moved_on(tree):
    _refused_finish(tree, lambda: _commit(tree, "another commit"))
    assert git(tree, "log", "-1", "--format=%s").stdout.strip() == "another commit"


def test_a_generator_that_fails_is_refused_changing_nothing(tree):
    _generator(tree).write_text("raise SystemExit('no grammar')\n")
    _commit(tree, "a broken generator")
    before = _head(tree)
    with pytest.raises(Refused, match="(?s)feature generator.*no grammar"):
        _keep(tree)
    assert _head(tree) == before and git(tree, "status", "--porcelain").stdout == ""


def test_the_commit_is_no_change_of_the_tasks_own(tree):
    before = _head(tree)
    _keep(tree)
    assert batch_commits.uncited(tree, before, "task", ["b1"]) == []
    assert batch_commits.touching_feature(tree, before, "task", "batch-1") == []
    assert backlog_chore.touched(tree, before, "task", "b1") == []
    assert batch_merge.own_paths(tree, before, "task") == []
    assert batch_fix.cited_findings(tree, before, "task") == []
