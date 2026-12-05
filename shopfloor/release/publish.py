"""Publish a release of the plugin to its own repository (decision 0172, after decision 0171).

Run in shopfloor/, after the release is tagged:

    python3 release/publish.py <version> [--remote <url>] [--repo <owner/name>]
    python3 release/publish.py --check [--remote <url>]

Publishing refuses, naming why and changing nothing, unless v<version> is a tag on main's history whose
plugin/.claude-plugin/plugin.json says <version> and whose plugin/CHANGELOG.md has a section of <version>, or when the
published main is not in the split's history (a non-fast-forward). Else it splits plugin/ out at the tag with its
history into a temporary branch, pushes it to the published main, pushes the tag v<version> on the split commit,
makes the GitHub release of the tag with the CHANGELOG section as its notes unless it exists, and deletes the
branch. A version already published changes nothing. --check says whether the published main is the split of the
newest v* tag on main. Each outcome is one line beginning `outcome:`; it exits 1 on a refusal, a failure or a
published repository behind, else 0. The split is made over the commits since the newest v* tag the published
repository holds, on its split, and is the one a whole split gives (split_since, b1091); a published tag that is not
the split of that tag here is refused, naming it. This is the shop's own release tooling, kept outside plugin/ so it is never
published."""
import argparse
import json
import pathlib
import re
import sys

import split_since
from published_git import Failed, Published, Shop, make_release, release_exists
from split_since import Edited

REMOTE = "https://github.com/dstengle/shopfloor.git"
REPO = "dstengle/shopfloor"


class Refused(Exception):
    """Why a release is not published; nothing has changed."""


def short(sha):
    return sha[:12] if sha else "none"


def release_notes(changelog, version):
    """The body of CHANGELOG.md's section `## <version>` (its heading's title after a colon), up to the next
    section; None when it has no such section."""
    section = r"^## %s(?::[^\n]*)?\n(.*?)(?=^## |\Z)" % re.escape(version)
    found = re.search(section, changelog or "", re.MULTILINE | re.DOTALL)
    return found.group(1).strip() if found else None


def tagged_release(shop, version):
    """The commit and release notes of the tag v<version>, refused unless the release is fit to publish."""
    tag = "v" + version
    commit = shop.commit_of(tag)
    if commit is None:
        raise Refused("there is no tag %s" % tag)
    if not shop.on_main(commit):
        raise Refused("the tag %s is not on main's history" % tag)
    manifest = shop.plugin_file(tag, ".claude-plugin/plugin.json")
    said = json.loads(manifest).get("version") if manifest else None
    if said != version:
        raise Refused("plugin.json at %s says version %s, not %s" % (tag, said, version))
    notes = release_notes(shop.plugin_file(tag, "CHANGELOG.md"), version)
    if not notes:
        raise Refused("CHANGELOG.md at %s has no section of %s" % (tag, version))
    return commit, notes


def remote_moves(shop, published, split, tag):
    """What the published repository lacks of the split `split` (its main, its tag), refused when its main is not in
    the split's history or its tag names another commit."""
    refs = published.refs()
    main, tagged = refs.get("refs/heads/main"), refs.get("refs/tags/" + tag)
    if tagged and tagged != split:
        raise Refused("the published tag %s is %s, not the split %s" % (tag, short(tagged), short(split)))
    moves = []
    if main != split and not (main and shop.contains(split, main)):
        if main:
            published.fetch_main()
            if not shop.contains(main, split):
                raise Refused("the published main %s is not in the history of the split %s: a non-fast-forward "
                              "push is refused" % (short(main), short(split)))
        moves.append("refs/heads/main")
    if not tagged:
        moves.append("refs/tags/" + tag)
    return moves


def publish(shop, version, remote, repo):
    """The release v<version> published; the outcome's words and whether it holds."""
    tag = "v" + version
    commit, notes = tagged_release(shop, version)
    branch = "publish-shopfloor-" + tag
    shop.drop_branch(branch)
    try:
        published = Published(shop, remote)
        made = split_since.split(shop, published, commit)
        split = made.commit
        shop.git("branch", branch, split)
        moves = remote_moves(shop, published, split, tag)
        released = not release_exists(repo, tag)
        if not moves and not released:
            return "%s is already published to %s and %s: nothing changed (%s)" % (
                tag, remote, repo, split_since.words(made)), True
        for ref in moves:
            published.push(branch, ref)
        if released:
            make_release(repo, tag, notes)
    finally:
        shop.drop_branch(branch)
    done = [m.split("/")[-1] for m in moves] + (["its release on %s" % repo] if released else [])
    return "published %s to %s at %s (%s; %s)" % (tag, remote, short(split), ", ".join(done),
                                                  split_since.words(made)), True


def check(shop, remote):
    """Whether the published main is the split of the newest tag; the outcome's words and whether it holds."""
    tag = shop.newest_tag()
    if tag is None:
        return "no v* tag is on main's history", False
    published = Published(shop, remote)
    made = split_since.split(shop, published, shop.commit_of(tag))
    split, main, how = made.commit, published.main(), split_since.words(made)
    if main == split:
        return "current: the published main of %s is %s, the split of the newest tag %s (%s)" % (
            remote, short(main), tag, how), True
    return "behind: the published main of %s is %s, not %s, the split of the newest tag %s (%s)" % (
        remote, short(main), short(split), tag, how), False


def main(argv=None):
    parser = argparse.ArgumentParser(prog="release/publish.py", description=__doc__.splitlines()[0])
    parser.add_argument("version", nargs="?", help="the release to publish, its tag v<version>")
    parser.add_argument("--remote", default=REMOTE, help="the published repository's url (%(default)s)")
    parser.add_argument("--repo", default=REPO, help="the published repository on GitHub (%(default)s)")
    parser.add_argument("--check", action="store_true", help="say whether the published main is the newest tag's")
    args = parser.parse_args(argv)
    if not args.check and not args.version:
        parser.error("a version to publish, or --check")
    try:
        shop = Shop(pathlib.Path.cwd())
        words, holds = check(shop, args.remote) if args.check else publish(shop, args.version, args.remote,
                                                                           args.repo)
    except (Refused, Edited) as why:
        words, holds = "refused: %s" % why, False
    except Failed as why:
        words, holds = "failed: %s" % why, False
    print("outcome: " + words)
    return 0 if holds else 1


if __name__ == "__main__":
    sys.exit(main())
