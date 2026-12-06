---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-245/review-1
kind: review
batch: batch-245
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/267
head: 657c423755eea4593d81e0113db52e1f7778c4e3
range: e392bcb1afd0d95a9b3527c7c1f92b1cc825d537..657c423755eea4593d81e0113db52e1f7778c4e3
result: clean
---

# batch-245 review 1

## Verdict

The batch builds b870's three lines (items#r103, r104, r105) and b880's chore. The runs pass at Head, every new Python file has a code-map row, and each b880 commit stays inside the chore's files. No test is weakened: b880's added fourth tuple elements only tighten how worlds are matched. Nothing to fix now; two observations.

## Findings

### f1 Minor observation: an id inside inline code or a fenced block is rewritten on screen
- item: b870
- where: shopfloor/plugin/scripts/conversation_display.py:16
The `ID` pattern excludes only `\w`, `/`, `.` and `-` before an id. A backtick or a space inside a code span still matches, and `display` does not skip fenced blocks. A command Claude shows, such as `shop work show b870`, appears on screen as
```
shop work show b870 "A hook on Claude's output names each item and batch id with its title"
```
If the person copies that from the screen, the command gets an extra argument. The same happens to a bare file name with no path before it: `b870.md` shows as `b870 "<title>".md`, because `.` is allowed after an id. No line asks for either case. Hardening: leave ids inside backtick spans and fenced blocks as written, and add `.` followed by a word character to the negative lookahead.

### f2 Minor observation: an id followed by any parenthesis counts as already titled
- item: b870
- where: shopfloor/plugin/scripts/conversation_display.py:17
`TITLED` treats any `(` after an id as an existing title. In a message such as `b880 (the chore) is done`, b880 does not get its title, even though r103 says every title of an item the message mentions is returned. The capability's Implementation bullet and commands.md both describe this behaviour, so it is not a wrong answer to the line as built. Still, a parenthetical aside is common in Claude's output. Hardening: count a `(` as a title only when what follows matches the batch-label form, `(b<n> "`.
