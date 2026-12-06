---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-ci-step-gates-a-shop-command-on-the-exit-of-shop-ci-which-maps-its-outcome-to-0-1-or-2
kind: design-decision
summary: "shop-ci, a program beside shop, runs a shop command with its output unchanged and exits 0 on done, returned or passed, 1 on refused or failed and 2 on broken or no outcome said; shop itself keeps decision 0156."
date: 2026-12-06
status: accepted
tier: judgement
verified_by: [judgement]
source: [quote-189, design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-exit-code-says-only-whether-the-program-crashed]
by: "person"
---

# 0181. A CI step gates a shop command on the exit of shop-ci, which maps its outcome to 0, 1 or 2

## Context

Decision 0156 made every shop command exit 0 but on a crash, the outcome carrying the meaning, so a CI job gates each shop step by grepping its output for 'outcome: passed' (the recipe 'Run the checks in CI'). The person asked for a wrapper script that reads the standard envelope and turns it into something a CI job can use easily (quote-189), in place of a plain exit flag on shop.

## Decision

The plugin ships shop-ci beside shop in its scripts folder, run as 'shop-ci <any shop arguments>'. It runs shop with those arguments, passes its output through unchanged, and exits by the outcome shop said: the last whole line 'outcome: <word>' on its stderr, or under --json the envelope's outcome field when stderr has none. It exits 0 on done, returned or passed; 1 on refused or failed; 2 on broken, when no outcome was said (a hook command) or when shop could not be run. Decision 0156 is kept: shop's own exit still says only whether it crashed, and shop-ci is a program that is not of shop in 0156's sense, keeping its own statuses. A CI step or a script outside shop that wants an exit gate runs shop-ci; what is of shop (a chore's check, a hook, the review brief) still reads the outcome.

## Alternatives

An exit flag on shop (b1166 as first asked): shop's exit would mean two things, against 0156. Exit 1 for broken too: a job could not tell a crash from a refusal, the confusion 0156 was written for. A status for each outcome: hard to map (quote-37).
