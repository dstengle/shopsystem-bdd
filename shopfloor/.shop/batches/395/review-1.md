---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-395/review-1
kind: review
batch: batch-395
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/416
head: fa26951e6aca61660ed11dffab4c4ad8f531dcd2
range: da13f0985209aa2a501535b8c4d5341303cc90c5..fa26951e6aca61660ed11dffab4c4ad8f531dcd2
result: clean
---

# batch-395 review 1

## Verdict

The batch builds all four lines of its item (pages r32 to r35), and retires r6 under the new id r34. No test is removed or weakened, every run passed, and the size is under the limit. Nothing has to be fixed before the merge. There are three minor observations.

## Findings

### f1 Minor observation: a retired requirement in the results looks like a live one
- item: i1558
- where: plugin/scripts/spec_page_search.py:87
I checked whether a search can mislead the person about what is in force. `artifacts` yields `shop.every()`, which includes the retired requirements of each capability. Each result shows only its kind, name and title, and a retired requirement has the kind `requirement`, like a live one. Within a rank, `order` sorts by kind and name only, so a retired id with a lower number comes before the live one in its place.

In this shop, the phrase "name of nothing the shop holds is not opened" matches the titles of both `pages#r6` (retired) and `pages#r34`. `pages#r6` is listed first with no mark. r32 asks only for the kind and the title, so no line is broken. The artifact's `fields["progress"]` already says `retired`; a mark beside it, or placing retired ones after live ones, would settle it.

### f2 Minor observation: a very long one-word search phrase or address crashes instead of finding nothing
- item: i1558
- where: plugin/scripts/spec_page_search.py:66
I checked whether an arbitrary phrase is safe to pass to `shop.readable`. A single word of more than about 252 lower-case letters or digits has the form of a capability name. `_capability` then builds a path from it, and `stamp` in `spec_pages.py` calls `path.stat()`, catching only `FileNotFoundError` and `NotADirectoryError`. The file system answers "File name too long", an `OSError` that neither `readable` nor the server catches.

I read this and did not run it. To reproduce, run `shop work open --search` with 300 letters `a` and `--json`; the outcome should be `broken` where r33 gives `no matches`. Opening such a name as an address had the same fault before this batch, but the search box makes it easier to reach. The fix is for `stamp` to return None for that error too.

### f3 Minor observation: the refusal of a wrong name is caught and printed outside the one refusal path
- item: i1558
- where: plugin/scripts/spec_page_cli.py:31
Decision 0178 says each tool catches the base refusal once and answers there. `cmd_open` now catches `Refused` itself, writes its own `work: <reason>` line to stderr and builds the refused response, beside the catch in `adapter_cli_respond.respond`.

I compared the two paths. The outcome, the exit, the reason and the names are the same, and the decision's own tests hold, so the person sees nothing wrong today. The risk is that a later change to how `respond` says a refusal would miss this command. A refusal that carries its own content and its further lines, read by the one catch in `respond`, would keep the single path.
