---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-agents-that-build-and-fix-code-may-run-npm-on-the-locked-packages-alone
kind: design-decision
summary: "The nodes that build, repair and correct a task may run npm ci --ignore-scripts and npm run; a new package or version is added by a session, and no other grant that reaches the network is given; the rest of decision 0201 stands."
date: 2026-12-22
status: accepted
tier: judgement
verified_by: [check, judgement]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agents-its-reviewer-among-them-may-run-read-only-search-and-slice-tools]
source: [quote-447, quote-446]
by: "the person, 2026-12-22"
---

# 0232. The agents that build and fix code may run npm, on the locked packages alone and with no install scripts

## Context

The front end is built with MUI, React and TypeScript (decision 0231), and i1848 was parked in batch-539 because decision 0201 grants no tool that reaches the network. npm downloads code others wrote, and a package may run a script as it is installed. On 2026-12-22 MUI and the tools, 172 packages, installed and built with scripts off.

## Decision

The nodes implementers.build, implementers.repair and implementers.correct also hold Bash(npm ci --ignore-scripts:*) and Bash(npm run:*). They install only the versions the lock file holds and add none: a package that is missing is an open question, a session adds it, and one that is a major dependency is the person's to decide (decision 0220). A session that merges a batch looks first at any change of the front end's package.json, package-lock.json or .npmrc. Neither the reviewer nor the settler nor any other node holds npm. As decision 0201 had it: every agent node holds Bash(grep:*), Bash(sed -n:*) and Bash(head:*) beside Read, Glob and Grep, a sed -n that writes refused; the nodes that build, repair or correct also hold Edit, Write, Bash(python3:*) and Bash(git:*), and the settler and the designers and shapers Bash(python3:*) and Bash(git:*) without Edit or Write; the reviewer holds none of these; no grant is added for another tool that writes, moves or deletes a file, or reaches the network.

## Alternatives

The session runs every front-end build itself: such items lose the building side by side and the review of their own. npm with no limit: an unattended agent could add any package. Bash(npm:*) with scripts on: a package's own code would run at each install.
