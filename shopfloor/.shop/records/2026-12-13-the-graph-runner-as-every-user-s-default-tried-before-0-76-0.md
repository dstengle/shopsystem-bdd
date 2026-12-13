---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-graph-runner-as-every-user-s-default-tried-before-0-76-0
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The graph runner as every user's default, tried before 0.76.0

0.76.0 makes the graph runner the default driver of a batch for every user. This is what was tried before it was
published, on 2026-12-13. Each trial used the notes product with one standard task (a tag on a note), outside this
repository, with the plugin's folder as `git archive` gives it and a stand-in for gh; the agents were real.

| Trial | Version | Result |
|---|---|---|
| Graph runner asked for by name | before the default changed | awaiting its merge, 63 s, $0.41 |
| No setting, LangGraph present | default changed | batch start chooses the graph runner |
| No setting, LangGraph missing | default changed | batch start chooses the batch workflow, names LangGraph 1.3.0 and `shop tools install` |
| Nothing installed, then `shop tools install`, then a batch | default changed | 14 tools installed; awaiting its merge, 65 s, $0.41 |
| The same on a later main | 39f9f69c6 | awaiting its merge, $0.46 |
| The same on the code published | a3c174645 | awaiting its merge |
| The notes example at 0.75.1 upgraded | default changed | nothing pending, spec check with no violation, inspect passed |

**The whole test suite, on GitHub's machines.** Run 49080858307, on the code published: macOS 15 on Apple silicon 5862
passed, 4 skipped, in 45 minutes; Ubuntu 24.04 5865 passed, 1 skipped, in 23 minutes; no failure. The run before it
(49075586591) passed on Linux and was cancelled on the Mac at the job's limit of 60 minutes. Its output was not kept, so
whether the machine was slow or a test was stuck is not known. Only the test job changed between the two runs: its
limit is now 120 minutes, its output is printed as it runs, and a test stuck for 10 minutes prints its stack.

**Not tried:** a batch against GitHub itself from a fresh repository; an item that fails its first finish there (this
repository's own batches repair on the same runner); a batch with real agents on a Mac; an Intel Mac, Linux on arm64
and Windows, which 0.76.0 does not support without a devcontainer.
