---
name: releasing-the-plugin
description: Use when releasing the shopfloor plugin from this repository - a release asked for, a merged batch whose changes a user would notice waiting under the changelog's ## Unreleased, or before publishing to dstengle/shopfloor. Also use when about to edit plugin.json's version, the changelog's index or docs/upgrading.md by hand for a release.
---

# Releasing the Plugin

## Overview

A release is this repository's own work, never the plugin's: users of the plugin do not release shopfloor, so this
skill lives in the context folder's `.claude/skills/`, not in `plugin/skills/`. A script does the mechanical part,
`release/prepare.py`; you pick the version and the title, read its diff, commit, tag and publish.

Run every command in `shopfloor/` (the context folder), on `main`, with no batch open, one command a call. Run
`unset GH_TOKEN` before any push or `gh` call (directive-3).

## Process

1. **Check the base.** `git status` is clean and `main` is up to date with `origin/main` (`git pull --ff-only`).
   Read `plugin/CHANGELOG.md`'s `## Unreleased`: with nothing under it there is nothing to release, so stop.
2. **Pick the version.** From `plugin/.claude-plugin/plugin.json`'s version, by docs/upgrading.md's Versions rule
   (design-decision 0092): the minor (`0.y.0`) goes up for a feature, an incompatible change, a migration step or a
   rewording of lines; the patch (`0.y.z`) for fixes alone. `shop work epic note` lists the items delivered since the
   newest release tag, by epic, to judge it.
3. **Pick the title.** One phrase, lower case, naming the release's two or three main changes as a user sees them, read
   off the bold leads of `## Unreleased`'s entries (as `changelog entries that never conflict, two whose clauses in a
   line, and graph runs that read the shop's own status`).
4. **Prepare.** `python3 release/prepare.py <version> --title "<title>"`, with, for a minor release, one `--note
   "**<What changed for a user> (<version>).** <what to know>."` for each change a user upgrading must know, and
   `--upgrade "<text>"` only when the release has an upgrade step of its own (it replaces "No upgrade step of its
   own"). For a patch, a `--note` goes at the end of its line's section. It writes:
   - `plugin/CHANGELOG.md`: `## Unreleased`'s content under `## <version>: <title>`, the Unreleased heading left empty,
     and the release's link in the Line/Releases index (a new line's row, or first in its line's row);
   - `plugin/docs/upgrading.md`: a new line's `## From <previous line> to <line>` section, newest first;
   - the version moved in `plugin.json`, `docs/recipes.md`, `docs/reference/commands.md` and the notes example's
     `.shop/plugin-version`.

   Its `outcome:` line names each file written; `outcome: refused: <why>` changed nothing (an empty Unreleased, a
   version not above plugin.json's, a file that no longer names the old version: a doc that moved its version
   elsewhere is settled first, and `MOVED` in release/prepare.py follows it).
5. **Read the diff.** `git diff`: the new section holds every entry, the index link reaches its heading, the
   upgrading section says what a user upgrading needs. Any other page naming the old version as the current one is
   moved by hand too.
6. **Commit.** `git commit -am "Release <version>: <title>"`, with the session's attribution lines.
7. **Tag and push.** `git tag v<version>`, then `git push origin main`, then `git push origin v<version>`.
8. **Publish.** `python3 release/publish.py <version>` splits `plugin/` at the tag, pushes it to
   `dstengle/shopfloor`'s `main` with the tag and makes the GitHub release with the changelog section as its notes;
   its `outcome:` line says so. A refusal changed nothing: settle what it names and run it again.
9. **Check.** `python3 release/publish.py --check` says the published repository is the split of the newest tag. Its
   exit 1 says the published repository is behind: run step 8 again.

## Never

- Never edit `dstengle/shopfloor` directly; it is only ever published to.
- Never release while a batch is open: its review writes its entries under `## Unreleased` after the release.
- Never move a tag that is pushed; a wrong release is followed by a patch release.
