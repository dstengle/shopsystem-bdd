---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-front-end-is-linted-with-oxlint
kind: design-decision
summary: "Oxlint, the linter of Vite's React template, in place of the ESLint that decision 0231 names; the rest of 0231 stands."
date: 2026-12-22
status: accepted
tier: judgement
verified_by: [judgement]
source: [quote-444]
by: "the session, 2026-12-22"
---

# 0233. The front end is linted with Oxlint, as Vite's own template sets it up

## Context

On 2026-12-22 ESLint 10, TypeScript 7 and their accessibility and TypeScript plugins have no versions that agree; Vite's current React and TypeScript template uses Oxlint, which has the React and accessibility rules built in.

## Decision

The front end is linted by Oxlint with its react, typescript and jsx-a11y rules, its warnings failing the check.

## Alternatives

ESLint 9 with TypeScript 6: both an old major version kept for a plugin's sake.
