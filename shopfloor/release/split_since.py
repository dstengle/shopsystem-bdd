"""The plugin folder's split of a commit built on a split already published (b1091, decision 0172), so a release and
--check split only the commits since the newest v* tag the published repository holds, not the whole history.

The published tag's commit is the split of the same tag here: it is fetched, its history read as the copies it holds
(each by its plugin tree, author, committer and message), and the commits since the tag here are split over it in
git subtree split's own way (`Splitter.process`, `copy_or_skip`: a commit with the folder's tree of one of its
parents' splits is that split, else a copy made with git commit-tree with its author, committer and message), so the
split is the same commit a whole split gives. A parent from before the tag (a branch begun before it) is the copy
the published history holds of it, or is split from its own parents the same way. With no tag published that this
repository has, the whole history is split with git subtree (`Shop.split`). A published tag whose plugin tree or
commit is not the split of that tag here is refused (`Edited`), naming the tag."""
import os
import subprocess
from collections import namedtuple

from published_git import Failed

Made = namedtuple("Made", "commit base walked")
Commit = namedtuple("Commit", "tree parents author committer message")


class Edited(Exception):
    """A published tag that is not the split of the same tag here."""


class Objects:
    """The repository's objects, read through one `git cat-file --batch`."""

    def __init__(self, root):
        self.proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE)
        self.commits = {}

    def read(self, name):
        """The sha, type and content of the object `name` (a sha or `<rev>:<path>`), or None when there is none."""
        self.proc.stdin.write(name.encode() + b"\n")
        self.proc.stdin.flush()
        header = self.proc.stdout.readline().split()
        if len(header) != 3:
            return None
        body = self.proc.stdout.read(int(header[2]))
        self.proc.stdout.readline()
        return header[0].decode(), header[1].decode(), body

    def commit(self, sha):
        if sha not in self.commits:
            _, _, body = self.read(sha)
            heads, _, message = body.partition(b"\n\n")
            named = {"parent": []}
            for line in heads.split(b"\n"):
                key, _, value = line.decode("utf-8", "replace").partition(" ")
                if key == "parent":
                    named["parent"].append(value)
                elif key in ("tree", "author", "committer"):
                    named[key] = value
            self.commits[sha] = Commit(named["tree"], named["parent"], named["author"], named["committer"],
                                       message)
        return self.commits[sha]

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()


def identity(who, role):
    """The environment git commit-tree takes the person and date `who` (`Name <email> <seconds> <zone>`) from."""
    person, _, when = who.rpartition("> ")
    name, _, email = person.partition(" <")
    return {"GIT_%s_NAME" % role: name.strip(), "GIT_%s_EMAIL" % role: email, "GIT_%s_DATE" % role: "@" + when}


class Splitter:
    """The splits of the plugin folder `prefix` of the shop repository, each commit's kept in `split`."""

    def __init__(self, shop):
        self.shop, self.objects = shop, Objects(shop.root)
        self.split, self.notree, self.copies, self.missed, self.walked = {}, set(), {}, set(), []

    def tree(self, rev):
        """The plugin folder's tree at `rev`, or None when it has none."""
        found = self.objects.read("%s:%s" % (rev, self.shop.plugin))
        return found[0] if found and found[1] == "tree" else None

    def key(self, rev, tree):
        made = self.objects.commit(rev)
        return tree, made.author, made.committer, made.message

    def learn(self, published):
        """Each copy the published commit `published` holds in its history, by its tree and what it copies."""
        for sha in self.shop.git("rev-list", published).split():
            self.copies[self.key(sha, self.objects.commit(sha).tree)] = sha

    def resolve(self, rev):
        """`rev`, of before the walk, split: the published copy of it, else split from its parents' splits."""
        stack = [rev]
        while stack:
            top = stack[-1]
            if top in self.split or top in self.notree:
                stack.pop()
                continue
            tree = self.tree(top) if top not in self.missed else None
            if tree and self.key(top, tree) in self.copies:
                self.split[top] = self.copies[self.key(top, tree)]
                stack.pop()
                continue
            self.missed.add(top)
            parents = self.objects.commit(top).parents
            todo = [p for p in parents if p not in self.split and p not in self.notree and p not in stack]
            if todo:
                stack.extend(todo)
                continue
            stack.pop()
            self.process(top, parents)

    def process(self, rev, parents):
        """git subtree split's process_split_commit of `rev` with `parents`."""
        if rev in self.split:
            return
        for parent in parents:
            if parent not in self.split and parent not in self.notree:
                self.resolve(parent)
        news = [self.split[p] for p in parents if p in self.split]
        tree = self.tree(rev)
        if tree is None:
            self.notree.add(rev)
            if news:
                self.split[rev] = rev
            return
        self.split[rev] = self.copy_or_skip(rev, tree, news)

    def copy_or_skip(self, rev, tree, news):
        identical, nonidentical, got, copy = None, None, [], False
        for parent in news:
            ptree = self.objects.commit(parent).tree
            if ptree == tree:
                if identical:
                    base = self.shop.git("merge-base", identical, parent, check=False).stdout.strip()
                    if base == identical:
                        identical = parent
                    elif base != parent:
                        copy = True
                else:
                    identical = parent
            else:
                nonidentical = parent
            if parent not in got:
                got.append(parent)
        if identical and nonidentical and self.shop.git(
                "rev-list", "--count", "%s..%s" % (identical, nonidentical)) != "0":
            copy = True
        if identical and not copy:
            return identical
        made = self.objects.commit(rev)
        env = {**os.environ, **identity(made.author, "AUTHOR"), **identity(made.committer, "COMMITTER")}
        argv = ["git", "commit-tree", tree] + [a for p in got for a in ("-p", p)]
        done = subprocess.run(argv, cwd=self.shop.root, env=env, input=made.message, capture_output=True)
        if done.returncode != 0:
            raise Failed("git commit-tree failed: %s" % done.stderr.decode().strip())
        return done.stdout.decode().strip()

    def walk(self, commit, base):
        """Each commit since `base` up to `commit` split, oldest first, `walked` the commits it read."""
        listed = self.shop.git("rev-list", "--topo-order", "--reverse", "--parents", commit, "^" + base)
        for line in listed.splitlines():
            rev, *parents = line.split()
            self.walked.append(rev)
            self.process(rev, parents)


def split(shop, published, commit):
    """The split of `commit` (`Made`): over the commits since the newest v* tag in its history that `published`
    holds, else over the whole history (base None)."""
    refs = published.refs()
    tags = shop.git("tag", "--list", "v*", "--merged", commit, "--sort=-v:refname").split()
    base = next((t for t in tags if "refs/tags/" + t in refs), None)
    if base is None:
        return Made(shop.split(commit), None, None)
    held = refs["refs/tags/" + base]
    shop.git("fetch", "-q", "--no-tags", published.remote, "refs/tags/" + base)
    splitter = Splitter(shop)
    try:
        here = shop.commit_of(base)
        if splitter.tree(here) != splitter.objects.commit(held).tree:
            raise Edited("the published tag %s is %s, whose plugin tree is not the one of %s here" % (
                base, held[:12], base))
        splitter.learn(held)
        splitter.resolve(here)
        if splitter.split.get(here) != held:
            raise Edited("the published tag %s is %s, not the split of %s here" % (base, held[:12], base))
        splitter.walk(commit, here)
        return Made(splitter.split[commit], base, splitter.walked)
    finally:
        splitter.objects.close()


def words(made):
    """How the split was made, for an outcome line."""
    if made.base is None:
        return "split over the whole history"
    count = len(made.walked)
    return "split over the %d commit%s since the published %s" % (count, "" if count == 1 else "s", made.base)
