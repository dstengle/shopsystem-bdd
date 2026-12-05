---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-report-is-kept-as-a-github-issue-on-the-plugin-s-repository
kind: design-decision
summary: "The report of the backlog's model, a fault or a wish a user of the plugin files, is kept by its host as an issue of dstengle/shopfloor reached through the issue host port, its link to items a mention on each side; no requirement line names GitHub."
date: 2026-12-05
status: accepted
tier: judgement
source: [quote-173, quote-174]
---

# 0175. A report is kept as a GitHub issue on the plugin's repository

## Context

The person: reports should remain GitHub issues and be processed into the backlog during a session (quote-173), linking, review and updates separate (quote-174); GitHub is an adapter, out of the requirements (directive-7). b1094's lines name a report and its links in business terms only.

## Decision

A report is an issue of the plugin's published repository dstengle/shopfloor (decision 0171), filed by a user through the reporting skill (b1092) or by hand. The backlog reaches it through the issue host port the request exchange uses (SHOPSYSTEM_WORK_GH, the gh program), never a second gh path. Linking an item to a report writes the report's issue reference on the item and a comment naming the item on the issue; the report's status open or closed is the issue's state. Whether the report is also on a channel (the repository) is left to b1093, which adds it when a session reviews more than one repository's reports.

## Alternatives

Reports copied into .shop/ as files: two stores of one report that drift. The request exchange's requests: a request is between bounded contexts, a report comes from a user outside any.
