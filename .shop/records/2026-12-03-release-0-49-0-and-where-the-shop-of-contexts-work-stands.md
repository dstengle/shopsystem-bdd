---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-03-release-0-49-0-and-where-the-shop-of-contexts-work-stands
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-03
---

# Release 0.49.0 and where the shop-of-contexts work stands

# Release 0.49.0 and where the shop-of-contexts work stands

## Done (2026-12-03), for directive-20

- Batches 215-222 delivered b1022, b1029, b1030, b1031 (215); b1023, b1030 (216); b1024, b1025 (217); b1011 (218);
  b1026, b1042, b1046, b1047, b1048 (219); b1044, b1045, b1049 (220); b1043, b1052 (221); b1059, b1060 (222).
  Costs $3.16, $6.51, $8.77, $7.46, $5.08, $3.65, $9.33, $2.89 (about $47).
- Decision 0169 (requirement tier, enforced by code-analysis#r19-r21) supersedes 0168.
- Release 0.49.0 tagged and published (https://github.com/dstengle/shopsystem-bdd/releases/tag/v0.49.0), this
  repository upgraded to it, docs/reference/layout.md and the upgrading section written (b1052).
- User-experience trials: the tutorial on a fresh repository through `shop work batch start` printed what the
  tutorial says (2026-12-03-tutorial-walk-0-49); a moved layout (`spec = "specification"`, `shop = "work"`) found two
  faults, fixed by b1059 and b1060 and confirmed by a re-run (2026-12-03-moved-layout-walk-0-49, -recheck-0-49).

## Seen, filed, not done

- Every batch but one lost a review round to test code writing a layout path: `work batch done` should run
  `tools check` (filed). The batch brief carries no directives (b1034); a driver subagent cannot write the findings
  file (filed); advance returns one finding at a time (filed); test_check_scale's time bound is 16x (filed).
- shop_frozen.WORK and migrate_upgrade_simplified.WORK still use the default layout (filed, batch-221 f2).
- The tutorial's outputs omit the `outcome:` line every command prints, and the tutorial does not say its paths follow
  a layout file (not filed).

## Next

After the release, per the 2026-12-02 handoff: b1020 (shopfloor moves into shopfloor/), b1027 (batches of several
contexts), b1028 (dependencies across backlogs), then messaging b1013, b613 and execution b1014. Still waiting on the
person: b1017 (rename to shopsystem-plugin), b977, and the brainstorming for b947. The installed plugin is still
0.45.0; the person should update it to 0.49.0.
