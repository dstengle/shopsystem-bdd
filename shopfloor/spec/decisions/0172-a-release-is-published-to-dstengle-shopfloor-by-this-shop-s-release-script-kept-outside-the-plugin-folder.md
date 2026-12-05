---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-release-is-published-to-dstengle-shopfloor-by-this-shop-s-release-script-kept-outside-the-plugin-folder
kind: design-decision
summary: "The step of decision 0171 that pushes a release to dstengle/shopfloor is run by release/publish.py in shopfloor/, outside plugin/ so it is never published, and its check names a published repository behind the newest tag."
date: 2026-12-05
status: accepted
tier: judgement
source: [quote-168]
---

# 0172. A release is published to dstengle/shopfloor by this shop's release script, kept outside the plugin folder

## Context

Decision 0171 has each release split shopfloor/plugin/ out and push it to dstengle/shopfloor, but only CLAUDE.md and the decision say so: a session cutting a release can skip it and leave the repository users install from behind (quote-168).

## Decision

shopfloor/release/publish.py <version> publishes a tagged release: it refuses unless the tag v<version> is on main and plugin/.claude-plugin/plugin.json says <version>; it splits plugin/ out with its history, pushes the split to dstengle/shopfloor's main as a fast-forward only, pushes the tag v<version> there on the split commit, and makes that repository's GitHub release of the tag with the version's CHANGELOG section as its notes; run again on a published version it changes nothing and says so. --check exits 1 naming the newest tag and the published head when dstengle/shopfloor's main is not the split of the newest tag. It is this shop's own release tooling, not the plugin's: it lives outside plugin/, so it is neither published nor a requirement of the context's spec. Release is a step of the session that cuts a release, after the tag; CLAUDE.md names the script in place of the bare git commands.

## Alternatives

A shop command in the plugin (shop tools publish): it would ship to every user a command that pushes to one repository. A GitHub Actions workflow on the tag: pushing to a second repository needs a token kept in this repository's secrets, and a failed run is seen by no session. The steps left in CLAUDE.md: what was found missing.
