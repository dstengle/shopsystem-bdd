---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-exit-code-says-only-whether-the-program-crashed
kind: design-decision
summary: "Every command exits 0 when it ran and gave its response, a refusal, a failed check and bad usage included, and 1 only when the program crashed; the response's outcome carries the meaning."
date: 2026-11-30
status: accepted
tier: judgement
audience: any code
verified_by: [judgement]
source: [quote-135, quote-37, design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-cli-is-an-adapter]
by: "person"
---

# 0156. An exit code says only whether the program crashed

## Context

Decision 0098 made exit codes the CLI adapter's, but the commands still exit 1 on a refusal, a failed check and a crash alike, and 2 on bad usage. A reviewer read tools check's exit 1 in a worktree with no .venv as a failed check (quote-134), and its response said the same whether tools were missing or lint was found. The person had said statuses other than 0 and 1 are hard to map (quote-37), and asked whether exit 1 was to have no application meaning, said yes: 0 and 1 only inform about the program crashing or not.

## Decision

A command that ran to its response exits 0, whatever the outcome: done, returned, passed, failed, refused, bad usage included. It exits 1 only when the program crashed (outcome broken). No other status is used. What the response means is read from its outcome, in its text and under --json, and a check that could not run says so apart from a check that found something. What reads a command of shop (the review brief, a chore's check, a hook, a script) reads the outcome and never the exit for that meaning. The exit clauses of decisions 0058 and 0091 and the two-exit note of b3 give way to this; the item that builds it supersedes or amends them. A program that is not of shop (pytest, git, grep) keeps its own statuses, and a hook answers its host in the host's protocol.

## Alternatives

Exit 1 for a refusal or a failed check (as now): a caller cannot tell them from a crash. A status for each outcome: hard to map (quote-37).
