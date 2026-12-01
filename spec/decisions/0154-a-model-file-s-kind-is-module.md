---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-model-file-s-kind-is-module
kind: design-decision
summary: "A model file's kind: names its file form, module (a driven port's file port), as an item's kind: item does; its area: line goes, and capability and vocabulary files name their module with module:."
date: 2026-11-28
status: accepted
tier: judgement
verified_by: [judgement]
rests_on: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-part-of-the-domain-model-is-a-module]
source: [quote-128]
by: "person"
---

# 0154. A model file's kind is module

## Context

Decision 0153 drops core/supporting/generic from the model files. Every other file form's kind: names the form (item, quote, capability); a model file's kind: held a subdomain type beside a redundant area: line.

## Decision

spec/model/<x>.md says kind: module, or kind: port for a driven port; it carries no area: or module: line, the file being the module; its id is module/<context>/<x> where the id form allows. A capability or vocabulary file names its module with module: <x>. The migrate upgrade step of 0153 writes this.
