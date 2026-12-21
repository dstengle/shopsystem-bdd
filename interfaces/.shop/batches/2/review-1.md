---
id: review/missingmass.io/shopsystem/interfaces/batch-2/review-1
kind: review
batch: batch-2
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/574
head: b098dd71070ba202cafb6ad2322157104344b7a4
range: ce44db4a1901da8e3762a96bbf71e37c479b7383..b098dd71070ba202cafb6ad2322157104344b7a4
result: clean
---

# batch-2 review 1

## Verdict

The batch builds all eight lines of i2, with no test removed or weakened and no finding to fix before the merge. Six observations are recorded. The main one is that no test run is among the given runs.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i2
- where: -
The brief gives 20 files, +1253 -2, against a limit of 1000 changed lines. i2 is the batch's only item and makes all of it. About half is tests (`test_channels.py`, `test_web_channel.py`, `channels_world.py`, `test_chromium_drawings.py`, `test_channel_file.py`, `test_channel_check.py`, `served.py`). No Python file it adds is over 300 lines.

### f2 Minor observation: no run shows that the tests of this context pass
- item: i2
- where: -
The brief's runs are `features generate --check`, `features bindings --unbound` and `spec decisions --check`. None of them runs pytest in `interfaces/`, `spec check` or `tools size`. I read `.github/workflows/tests.yml`: it works in `shopfloor` only and does not install playwright, so it does not run these tests either. That the scenarios, the adapter's tests on the real browser and the first case on the work page pass is therefore not shown to this review. I judged them by reading only. Fix: run `python3 -m pytest` in `interfaces/` at the head before the merge, and add it to the batch's checks.

### f3 Minor observation: a kind the surface has no applying state of passes with nothing compared
- item: i2
- where: interfaces/scripts/channel_check.py:13
`elements` gives an empty list when no state of the kind applies. The check then holds the page only to its places being drawn, and prints that it passes. What I read that shows it: the only `refused` state of `surfaces/work-page.toml` has `applies = false`, so `channels check --channel web --page work --address <url> --kind refused` passes any page that has a `main`, even an empty one. A surface that leaves a kind unsaid gives the same. No line names this case, so it does not hold the merge. Fix: a later line that has the check say no state of the kind applies, in place of a pass.

### f4 Minor observation: some elements of the web channel are met by something else on the page
- item: i2
- where: interfaces/channels/web.toml:12
The patterns are broad enough that a lost element can go unseen:

- `batch` is any link `batch-\d+` in `main`. The work page also links the batches merged last and the batch that delivered each completed item (`spec_page_work.py`, `spec_page_board.py`), so the link of the batch being built can vanish and the check still passes in a shop with merged batches.
- `title` is only an epic's heading, so the titles of the batch's items and of the prioritized items can vanish unseen.
- `link` and `pages.open` are met by any one link.

The planted faults do not show this, because the test's small shop has no merged batch and no case removes an item's title. r2 holds as written, since some such element is drawn. Fix: more than one place on the page, one for each column, once the page gives them roles and names.

### f5 Minor observation: a correct filled work page with no started epic is reported as faulty
- item: i2
- where: interfaces/channels/web.toml:40
In a shop that has a batch being built and no started epic that holds an item, the work page correctly says `No started epic holds an item.` (`spec_page_upcoming.py`). The check with kind `filled` then gives faults for `epic` and for `title`, whose only pattern is an epic's heading. `epic` follows from the surface's one `filled` state, which this batch does not change. `title` follows from this channel file, as a batch's heading and an item's row show titles too. The item is scored on the faults it reports wrongly, so this case should be counted there. Fix: split the surface's filled state, or give `title` a pattern that a titled batch heading also meets.

### f6 Minor observation: a page that answers but does not finish loading is refused as not answering
- item: i2
- where: interfaces/scripts/chromium_drawings.py:27
`page.goto(address)` waits for the page's `load` event under Playwright's default timeout, and every Playwright `Error` it raises becomes `NotReachable`. A page that is served at once but holds one subresource that never finishes would be refused with "the address does not answer", which is not true of it. A download address would be refused in the same words. The refusal carries Playwright's own first line, so the cause can still be read. The work page the channel names today is not such a page. This is from reading the code; I ran nothing. Fix: tell a timeout after the response apart from a failed connection, or wait for `domcontentloaded`.
