---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/trials
kind: capability
title: Trials
narrator: the session that started a trial
group: guarantees
module: measurement
specifies: guarantees of a trial
language: codified-2
retired: []
unbuilt: []
---

# Trials

## Purpose
One trial conducted by `trial-runner` on its target, changing nothing but the measurement it keeps.

## Behaviour

### [r11] A trial handed to `trial-runner` is conducted
When a session hands a trial to `trial-runner`, `trial-runner` shall conduct the trial.
Restates: trials#r1@0.29.

### [r12] A trial reads only its target
`trial-runner` shall review only files in the target of a trial.
Restates: trials#r2@0.29.

### [r13] A trial changes only its measurement
`trial-runner` shall change only the measurement of a trial.
Restates: trials#r3@0.29.

### [r14] A trial's measurement names its target
When `trial-runner` conducts a trial, `trial-runner` shall change a measurement of the trial that includes the target of the trial.
Restates: trials#r4@0.29.

### [r15] A trial's reply names its measurement
While a trial has a measurement, when `trial-runner` conducts the trial, `trial-runner` shall name the measurement of the trial.
Restates: trials#r5@0.29.
