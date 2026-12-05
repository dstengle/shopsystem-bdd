---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-plugin-is-published-as-its-own-repository-shopfloor-the-plugin-folder-at-its-root
kind: design-decision
summary: "At each release the plugin folder is published by a subtree split as the repository shopfloor, whose marketplace and plugin are named shopfloor; this repository stays the shop that develops it."
date: 2026-12-05
status: accepted
tier: judgement
source: [quote-162, quote-163]
---

# 0171. The plugin is published as its own repository shopfloor, the plugin folder at its root

## Context

New users found this repository confusing: the plugin's README and docs sit two folders down, beside the spec, the backlog and the records (quote-162, quote-163). The root of this repository stays a shop of several bounded contexts (decision 0170), so the user's files cannot move up here. A Claude Code plugin is installed from one folder, which a marketplace may name in another repository; it cannot fetch its scripts from a second repository at install.

## Decision

At each release, after the tag, the plugin folder shopfloor/plugin/ is split out of main with its history (git subtree split --prefix=shopfloor/plugin) and pushed to the repository dstengle/shopfloor, tagged with the same version. That repository's root is the plugin: its README is the plugin's README, its docs/ the user's docs, and its .claude-plugin/marketplace.json offers the plugin from ./ under the marketplace name shopfloor. The plugin is named shopfloor; its agents and skills are shopfloor:<name>. Nothing is edited in dstengle/shopfloor directly: every change is made here and published. Every relative link of the plugin folder resolves inside it, since nothing outside it is published. This repository keeps its marketplace for development, with the plugin from ./shopfloor/plugin.

## Alternatives

The tools and code in a separate repository, the plugin repository holding docs only: the plugin's skills read its docs and run its scripts, so they must be installed together, and a batch would span two repositories. The context folder at the repository's root with its spec, features, tests and .shop under development/: blocks the further contexts of this shop. A marketplace in a docs-only repository pointing at this one by git-subdir: the README and docs would be kept twice.
