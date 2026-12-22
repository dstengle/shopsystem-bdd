---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-546/review-1
kind: review
batch: batch-546
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/598
head: b01808e771d6c9fc55721be9288569007dfeb86a
range: 23a4071f71cd088b2f4051ea2cbbc3d485a196a9..b01808e771d6c9fc55721be9288569007dfeb86a
result: fix-now
---

# batch-546 review 1

## Verdict

The batch builds the lines of both items but for one case of items r199: a report in a repository that does not exist is refused without being named. One finding to fix, and one observation.

## Findings

### f1 Important fix now: a report in a repository that does not exist is refused without naming the report
- item: i1858
- where: plugin/scripts/backlog_reports.py:64
items r199 says that linking an item to a report that does not exist is refused, naming the report. `_comments` recognises that case only when gh's message holds this text:

```python
if "Could not resolve to an" not in str(why):     # as gh says there is no such issue, or no such repository
    raise
```

The comment says this covers a missing repository too, but it does not. For a missing issue gh says `Could not resolve to an issue or pull request with the number of <n>`. For a missing repository, or one the account cannot see, it says `Could not resolve to a Repository with the name '<owner>/<name>'`, with "a", not "an". That wording is from my knowledge of gh; I ran nothing.

`reference` accepts any `https://github.com/<owner>/<name>/issues/<n>`, so a mistyped owner or repository reaches this code. The person then gets the raw `work link report: gh issue view failed: GraphQL: Could not resolve to a Repository ...`, which names the repository and never the report. I read `gh` in `plumbing/batch_gh.py`: its refusal holds only `issue view` and the first line of gh's stderr, not the URL.

No test shows it: `stub_gh.py` answers every unknown issue with the "to an issue" wording.

Fix: match both messages, for example on `Could not resolve to a`, which is the start of each. Add a script test whose stand-in gh gives the repository message and which asserts that the refusal names the report's URL.

### f2 Minor observation: the new test file has no row of its own in the code map
- item: i1858
- where: tests/scripts/test_backlog_links.py:1
`CLAUDE.md` says a new concern gets a new Python file and a row in the code map. The change adds rows for `backlog_header.py`, `backlog_links.py` and `backlog_handlers_links.py`, but none for `tests/scripts/test_backlog_links.py`. The map's general `tests/scripts/` row covers it loosely, and many older test files have no row either, though others such as `test_backlog_uses.py` and `test_backlog_compose.py` do. A row could say: the header's lists of links read back as written, a value of another form refused, a decision link made twice kept once, a link to a quote that is gone taken out, and the links of `shop work show --json`.
