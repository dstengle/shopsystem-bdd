---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-01-the-backlog-items-that-serve-any-product
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-01
---

# The backlog items that serve any product

An agent read the conversion report against the backlog and main on 2026-12-01; "seen" means it reproduced the fault on main that day.

### Already delivered, so left out
- **Report item 8 and the first half of gap 6** ("1 of 8 requests traced") are stale. b571 (2026-11-25) and b604 (2026-11-26) delivered this. I ran the trace code on main: 13 `batches` lines have parameterless or parametered requests, and all are followed, reaching 188 lines. The docstring of `spec_lf_request` is what misled the report.
- Gap 8's docs reorder and the tutorial are delivered: b862, b863, b868, b869.
- b415 was fixed directly on main, so it should not be built.

### Candidates, in suggested order
Most are unrated; the sizes are mine except b256's. "Seen" means I reproduced it on main today.

| # | item | status | why any product | blocked by | size |
|---|---|---|---|---|---|
| 1 | b678 A product detail holding inf, nan or a control character... | idea | **Seen:** `v = inf` is rewritten as `Infinity`, and every later product command then refuses the file. | - | small |
| 2 | b650 An id out of the context id form is not entrusted to the shop | shaped | **Seen:** `work context keep "nonsense id"` is kept when no product is declared. Must precede b866. | its stated blocker b645 is delivered; check that the word is readable from the shop module | small |
| 3 | b681 The domain map's bounded context addresses a subdomain, one id... | idea | **Seen:** a context with no `--addresses` is kept, and check says nothing. The two-keys part is now refused, so trim it. The third point is unchecked. | - | small |
| 4 | b842 The product's refusals name every blocker and an unknown job | idea | **Seen:** one blocker named at a time; an unknown job reported as "not assigned" or "served by no group"; `Bad_Job` accepted; a subdomain accepted before any product. | - | medium |
| 5 | b677 A job is reassigned, history kept; no job or actor to an outside context | idea | A second assign is refused with no reassign (**seen**). Any product that splits a context needs it. r39 and r69 already deliver the "outside the domain map" refusals, so shape only reassignment and history. Q3 concerns only this repo's use of it. | b675 (delivered) | medium |
| 6 | b682 A provider that addresses a core subdomain is warned of | idea | **Seen:** check is silent (decision 0143). | - | small |
| 7 | b866 A shop health check fails with no context configuration | shaped | Checks the configuration of every shop, and **nothing in the docs or skills tells a user to run `context keep`**. | The context-configuration and plugin-version parts are free. **Q2 partly blocks** "the product file is missing": a context whose product lives in another repository has none. Split that part out. | medium |
| 8 | b841 `spec --help` describes the layout kept now | idea | **Seen:** still says `## Glossary`, codified-1, `.shop/work/`. | - | small (chore) |
| 9 | b864 talking-with-claude shows the conversation, not commands | shaped | A page every user reads; **11 console blocks remain**. | - | medium (chore) |
| 10 | b865 The notes example gets a driven port with an adapter spec | shaped | The example has no `adapters/`. Will meet b619 and b624. | after 11; tutorial's file-for-file test must follow | medium to large |
| 11 | b619, b620, b621, b624 (adapter spec and contract tooling) | idea | Any product with a port. **Seen:** b620 crashes with a traceback; b624 no adapter spec form listed. b619 and b621 taken from their notes. | - | small each |
| 12 | b911-b915 (tutorial fixes) | idea | The new-user path. b911 **seen** (no git identity step). The others are unchecked. | check each first | small, one chore |
| 13 | b947 Product and bounded-context brainstorming skills | idea | How a person gets from words to a declared product. No notes yet, so it needs a brainstorming with the person. | b952 (delivered) | medium |
| 14 | b256 pytest-bdd 9 / pytest 9.2 | idea | Every consumer is pinned to 9.1.1 / 8.1.0; `__scenario__` is still read in `work_items.py` and `spec_unbuilt.py`. | - | medium |
| 15 | b804, b689 | idea | Low value. b804 is already partly answered: **seen**, a fresh context is refused with a clear reason. b689 is a wrong coordination kind in a saga; its note says the line is hard to shape. | - | small / medium |

Also possible, not central: b679, b685 (tests and docs of product commands), b661 (`--serves` silently drops options), b909 (index title and imports by command), b394, b406 (fresh setup), b551-b556 (a contracts programme with its own dependency chain).

### Recommendations with no item
- **Report item 11 (report a defect, alpha breakage):** any user benefits. Breakage is covered (decisions 0092 and 0097, `docs/upgrading.md` Versions). A page on reporting a defect is missing and small. Not blocked strictly, though a support commitment touches Q6.
- **Gap 6, second half (preconditions that read another area's state are not traced):** generic but large, with unproven benefit. Leave it until a trace misleads someone.

### Left out as this repository's own
- b867, and report items 1, 4, 5, 6, 7, 9 and 12.
- Report item 10, the plugin's own release.
- b577, b613, b616 (the split of this repository).
- b832, b820, b690 (this repository's tests and docstrings).

b613 would serve a multi-context shop, but decision 0131 defers it.

### The six open questions, verbatim, and what each blocks
1. "**Product id and scope.** Is the product `missingmass.io/shopsystem`? Does it hold other bounded contexts or repositories (for instance "the shopsystem harness" plugin.json names) that the domain map must list, hosted by other shops or as third-party providers?" Blocks b867, report items 1 and 9. **Blocks nothing above.**
2. "**Where the layer lives.** Is it here (compact shop), or in a product repository of its own, as subscriptions-viewer has (Q6)?" Blocks b867, report item 1, **and the product-file half of b866**.
3. "**Assignments.** Should every job be assigned to `shopsystem-bdd` now and reassigned at a split (recommended), or should the 0130/0133 target contexts be declared now?" Blocks b867, report item 12. **Not b677 itself.**
4. "**Actors.** Should sessions and downstream contexts be product actors (with model actors to play them), or should the person be the only product actor?" Blocks b867, report item 6. **Nothing above.**
5. "**Jobs.** Is the six-job list right? Should jobs be added for "keep the person's direction for every session", "know my code" and "declare what my product is for"?" Blocks b867, report items 5 and 7. **Nothing above.**
6. "**Plain reading.** Should releases become a specified capability (a `shop` release command with its checks)? Is there a 1.0 bar?" Blocks report item 10, and only the support-commitment part of item 11.

**Suggested waves**
- Product-file correctness: 1-4 and 6.
- 5 and 7, then 8 and 9.
- 11, then 10.
- 12-14 as room allows.

Every wave except b866's product-file half is free of the six questions. b947 still needs its own brainstorming.
