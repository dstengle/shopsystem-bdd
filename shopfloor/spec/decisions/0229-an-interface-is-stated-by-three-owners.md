---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-interface-is-stated-by-three-owners
kind: design-decision
summary: "The product states tasks and flows, each bounded context states what its part of an interface shows and offers in each state, and each channel states its pages, what fills them and its standing rules."
date: 2026-12-21
status: accepted
tier: judgement
source: [quote-434, quote-436]
by: "the person, 2026-12-21"
---

# 0229. An interface is stated by three owners: the product its tasks and flows, a bounded context what its part shows and offers, a channel its pages and standing rules

## Context

Research on specifying interfaces found that a contract of one file for each interface failed on its unit: a page is made of modules of several bounded contexts, within flows and an information architecture (quote-298). It was open where flow and information architecture live as opposed to the experience of one channel (quote-308). The person took the split in three owners (quote-436).

## Decision

The product owns what holds in every channel: a task, under its job (decision 0203), and the flow it belongs to. A bounded context owns what its part of an interface shows and offers in each of its states, in the words of its own model, naming no page, region or width. A channel, such as the web or the terminal, owns its pages, which context's part fills each place, where each leads, and its standing rules. Requirement lines stay for domain facts and gain no words for layout.

## Alternatives

One contract file for each interface: rejected, a page draws on several contexts (quote-298). Page and layout words in the requirement language: rejected, the lines parse but the model doubles and nothing checks what they say of a page.
