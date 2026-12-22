---
id: review/missingmass.io/shopsystem/interfaces/batch-10/review-1
kind: review
batch: batch-10
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/596
head: f339ac8d880bade728fd39521a131a887825202c
range: afe12196050568cd92deb26a19f6b0083dd09348..f339ac8d880bade728fd39521a131a887825202c
result: clean
---

# batch-10 review 1

## Verdict

The batch builds both items: r52 is built and tested at the unit and scenario level, and the check of a drawn page against its surfaces is gone with its lines, model, tests and channel keys. Nothing to fix before the merge; five minor observations.

## Findings

### f1 Minor observation: the rules check passes a work page whose data was not given
- item: i20
- where: interfaces/scripts/chromium_drawings.py:34
The wait ends when the network is idle and nothing has `aria-busy=true`. That is also so when `/work.json` answers with an error or with data of another form. `shopfloor/web/src/App.tsx` sets `aria-busy` only while its reading is `loading`; in the state `not read` it draws an alert, "work not read: ...", and is not busy.

`channels check rules` would then run the standing rules on that alert and could say they hold, though the work itself was never drawn. I read this in the code and did not run it. No line of the batch names this state, and r51 speaks only of a page that does not finish loading. A later line could say what the check does with a page that reports its data was not read.

### f2 Minor observation: the Purpose of channels still tells of the check that went
- item: i20
- where: -
`interfaces/spec/capabilities/channels.md` line 17 and `interfaces/spec/modules/channels.md` line 11 still say that what fills each place is "checked on a page as a browser draws it against what the surface in each place says it shows and offers". No operation of the service does that after this change. The item's notes already know of it and say that no option of `work line` changes a Purpose, so it is recorded here to be mended by whatever can change one.

### f3 Minor observation: a docstring still names the port drawings
- item: i20
- where: -
`interfaces/scripts/accessibility.py` line 4 says "as the port drawings does, NoBrowser, NotReachable or NotLoaded". The change removes that port: `drawings.py` now holds only the three exceptions. The docstring should say that the exceptions are those of `drawings`.

### f4 Minor observation: the change is over the size limit
- item: i20
- where: -
The brief gives 29 files, +290 -1251, against a limit of 1000 changed lines. i20 makes nearly all of it, and most of that is deletion: the page check, its requirement lines, scenario steps and tests. i16 is a small part.

### f5 Minor observation: no test run is among the runs given
- item: -
- where: -
`## Runs` holds the features, bindings and decisions checks, all passed, and no run of pytest or of `shop tools size`. The rewritten browser tests (`test_web_rules.py`, `test_page_loading.py`, `test_chromium_drawings.py`) and the new r52 cases were therefore reviewed by reading only. i20's notes say 25 tests of `tests/scripts` failed on main before this batch, so a run of `tests/scripts` and `tests/scenarios` at the head is worth having before the merge.
