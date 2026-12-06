---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-modules-folder-is-spec-modules
kind: design-decision
summary: "The domain model's module files live in spec/modules/<module>.md, as capabilities live in spec/capabilities/ and decisions in spec/decisions/; spec/model/ goes."
date: 2026-11-28
status: accepted
tier: judgement
verified_by: [judgement]
rests_on: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-model-file-s-kind-is-module]
source: [quote-132]
by: "person"
---

# 0155. The modules folder is spec/modules

## Context

Decisions 0153 and 0154 make each model file a module (kind: module). Its folder still said spec/model/, unlike the other file forms' plural folders.

## Decision

A module file is spec/modules/<module>.md (a driven port's file too, kind: port). The commands that read and write module files use spec/modules/; an upgrade step moves spec/model/ to spec/modules/ in an existing repository.
