"""What release/publish.py reads and writes through git and gh: the shop repository a release is cut in
(`Shop`: its tags on main, a file at a tag, the split of the plugin folder at a tag) and the published repository
(`Published`: its main and tags read with ls-remote, a fast-forward checked against a fetched main, a push), and the
GitHub release of a tag (`release_exists`, `make_release`), gh run with GH_TOKEN removed (directive-3)."""
import os
import shutil
import subprocess

# Where a distribution keeps git-subtree when the git on PATH was built without it: put on PATH, git finds it there.
SUBTREE_HOMES = ("/usr/lib/git-core", "/usr/libexec/git-core", "/usr/share/doc/git/contrib/subtree")


class Failed(Exception):
    """A git or gh command that did not run to its end: its words and what it printed."""


def run(argv, cwd=None, env=None, check=True):
    done = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True)
    if check and done.returncode != 0:
        said = (done.stderr.strip() or done.stdout.strip()).splitlines()
        raise Failed("%s failed: %s" % (" ".join(argv[:3]), said[-1] if said else "exit %d" % done.returncode))
    return done


def subtree_env():
    """The environment `git subtree` runs in: PATH given a home of git-subtree when git has none of its own."""
    if run(["git", "subtree", "-h"], check=False).returncode != 129:
        homes = [h for h in SUBTREE_HOMES if os.access(os.path.join(h, "git-subtree"), os.X_OK)]
        return {**os.environ, "PATH": os.pathsep.join([os.environ.get("PATH", "")] + homes)}
    return None


class Shop:
    """The repository the release is cut in, seen from its context folder `context` (where the script is run)."""

    def __init__(self, context):
        self.root = self.git("rev-parse", "--show-toplevel", cwd=context)
        self.plugin = self.git("rev-parse", "--show-prefix", cwd=context) + "plugin"

    def git(self, *args, cwd=None, check=True):
        done = run(["git", *args], cwd=cwd or self.root, check=check)
        return done.stdout.strip() if check else done

    def commit_of(self, tag):
        """The commit the tag `tag` names, or None when there is no such tag."""
        done = self.git("rev-parse", "-q", "--verify", "refs/tags/%s^{commit}" % tag, check=False)
        return done.stdout.strip() if done.returncode == 0 else None

    def on_main(self, commit):
        return self.git("merge-base", "--is-ancestor", commit, "main", check=False).returncode == 0

    def newest_tag(self):
        """The newest v* tag on main's history by version, or None."""
        tags = self.git("tag", "--list", "v*", "--merged", "main", "--sort=-v:refname").split()
        return tags[0] if tags else None

    def plugin_file(self, tag, name):
        """The text of the plugin folder's file `name` at `tag`, or None when it has none."""
        done = self.git("show", "%s:%s/%s" % (tag, self.plugin, name), check=False)
        return done.stdout if done.returncode == 0 else None

    def split(self, commit, branch=None):
        """The commit of the plugin folder split out of `commit` with its history, kept on `branch` if one is given."""
        argv = ["git", "subtree", "split", "-q", "--prefix=" + self.plugin, commit] + (["-b", branch] if branch else [])
        return run(argv, cwd=self.root, env=subtree_env()).stdout.strip().splitlines()[-1]

    def drop_branch(self, branch):
        self.git("branch", "-D", branch, check=False)

    def contains(self, ancestor, commit):
        """Whether `commit` is `ancestor` or has it in its history (False when either is not here)."""
        return self.git("merge-base", "--is-ancestor", ancestor, commit, check=False).returncode == 0


class Published:
    """The published repository at the url `remote`, read and pushed from the shop repository `shop`."""

    def __init__(self, shop, remote):
        self.shop, self.remote = shop, remote

    def refs(self):
        """Each branch and tag of the remote with the commit it names, an annotated tag peeled."""
        named = {}
        for line in self.shop.git("ls-remote", self.remote).splitlines():
            sha, ref = line.split("\t")
            if ref.endswith("^{}"):
                named[ref[:-3]] = sha
            else:
                named.setdefault(ref, sha)
        return named

    def main(self):
        return self.refs().get("refs/heads/main")

    def fetch_main(self):
        """The remote's main fetched (to FETCH_HEAD only), so its history can be compared with the split's."""
        self.shop.git("fetch", "-q", self.remote, "refs/heads/main", check=False)

    def push(self, branch, ref):
        """`branch` pushed to the remote's `ref`, never forced."""
        self.shop.git("push", "-q", self.remote, "refs/heads/%s:%s" % (branch, ref))


def gh(*args):
    env = {k: v for k, v in os.environ.items() if k != "GH_TOKEN"}
    if shutil.which("gh", path=env.get("PATH")) is None:
        raise Failed("gh is not on PATH")
    return run(["gh", *args], env=env, check=False)


def release_exists(repo, tag):
    return gh("release", "view", tag, "--repo", repo).returncode == 0


def make_release(repo, tag, notes):
    done = gh("release", "create", tag, "--repo", repo, "--title", tag, "--notes", notes)
    if done.returncode != 0:
        said = (done.stderr.strip() or done.stdout.strip()).splitlines()
        raise Failed("gh release create failed: %s" % (said[-1] if said else "exit %d" % done.returncode))
