---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-02-where-the-shop-of-contexts-work-stands-at-the-session-clear-of-2026-12-02
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-02
---

# Where the shop-of-contexts work stands at the session clear of 2026-12-02

# Where the shop-of-contexts work stands, for the next session

## The direction

directive-20 (quote-158): keep working on this until there is a release with updated documentation and a test of
the user experience. "This" is the conversion of this repository into a shop of several bounded contexts (decisions
0160, 0161, 0162, 0163, 0165, 0167, 0168), starting with decoupling the plugin from a fixed layout.

## State on main (2026-12-02)

- No batch open, no agent running, main in sync with origin. Installed plugin still 0.45.0 (repository on 0.48.0),
  so b3 stays out of the next release.
- Delivered today: b635, b1003 (batch-211); b1002 `work batch advance` (batch-212); b1004, b1005 (batch-213, the
  brief now has the driver run advance); b1021 the layout resolver `scripts/plumbing/layout.py`, `work context
  paths`, `scripts/plumbing/plugin_home.py` (batch-214).
- Decision 0168 (judgement) is the rule that every file path comes from the layout module. A first try, 0166, was a
  check decision with no test, which broke test_decision_checks; it was reverted. When b1022 is delivered, write a
  check decision superseding 0168 with `--enforced-by` its test.
- The designs: `.shop/records/2026-12-02-a-shop-whose-contexts-are-projects-of-their-own/design.md` (current, under
  0165) and the earlier one under 0164 (superseded).

## Next, in order

1. Shape in parallel (wave brief already filled at the scratchpad's `wave-1022.md`, may be gone after a reboot:
   refill skills/shaping-items/parallel-brief.md): b1022 (tools check refuses a new hard-coded layout path),
   b1029 and b1030 (batch-214 review defects of the resolver), b1031 (test_check_scale's ceiling; merge b991
   into it if the same). Then build them.
2. b1023, b1024, b1025, b1026: move the call sites onto the resolver (scripts by module, then skills, agents and
   hooks). Each about one batch.
3. b1011 (`shop.toml` lists the contexts, `record = "shopfloor"` per 0167; `work context keep --project`).
4. Release 0.49.0: CHANGELOG, docs (docs/reference/commands.md for `work context paths`, `work batch advance`;
   a page on a context's layout file and the shop file; docs/upgrading.md), and a user-experience test: a
   trial-runner agent on a fresh fixture repository walking the tutorial and a layout file that moves spec/,
   its measurement record committed. The release recipe is the one used for 0.47.0 and 0.48.0 (scratch clone,
   migrate upgrade, suite, tag, gh release).
5. After the release: b1020 (shopfloor moves into shopfloor/), b1027 (batches of several contexts), b1028
   (dependencies across backlogs), then messaging b1013, b613, execution b1014.

## Open with the person

- b1017: rename this repository shopsystem-plugin (recommended) or not; waits on their word.
- b977 and the productizing questions still open; b947 needs a brainstorming.

## Gaps seen in the batches today (filed)

b1006, b1007, b1008, b1009, b1010 (driver and advance), b1029-b1032. advance kept returning a stored `fix task`
after a review that failed only on a test failing on main too (batch-214); the driver ran `work batch review` by
hand. Filed as b1033: advance has no step for a test that fails on main.
