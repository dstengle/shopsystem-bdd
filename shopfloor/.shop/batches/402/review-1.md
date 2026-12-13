---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-402/review-1
kind: review
batch: batch-402
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/423
head: 923125c2a4097ab609e1d982c6af5cdbaff28923
range: 0567fdcdeccb01c063da3ed3bb9c417c1ccd66bb..923125c2a4097ab609e1d982c6af5cdbaff28923
result: fix-now
---

# batch-402 review 1

## Verdict

The batch builds i1554: the skill, its helper, the agent type and the listings are in place, and every run passed. There is one finding to fix: the brief the skill has a session write leaves a persona unable to click, type or search.

## Findings

### f1 Important fix now: a persona's brief is not told to hold the browser's actions
- item: i1554
- where: shopfloor/plugin/skills/reviewing-an-interface/SKILL.md:48
Step 3 lists what the persona's brief holds: who it is, its tasks, its address and title, "the two look commands above with its own `<who>`", and the form of its report. The two commands above show only `size:1200x900 goto:/ full`.

The list of actions (`click`, `nth`, `type`, `press`, `back`, `scroll`) stands in a separate paragraph of the skill, and step 3 does not name it. The persona cannot find the actions any other way. `interface-persona.md` tells it to run only the commands its brief gives and to read no files, documentation or code.

A session that follows step 3 as written therefore dispatches a persona that can open the first page but knows no way to follow a link or search. Its tasks fail because of the brief, not the interface, and the round is lost. The item wants the browser to be the persona's way in to do its tasks.

Fix: have the brief also hold the list of actions from "The browser", and say that each call starts from a fresh browser, so a chain repeats the steps before it. Add that to the words `test_a_persona_has_the_browser_alone_and_reports_by_task` checks.

### f2 Minor observation: a look gives a persona no selector for a field
- item: i1554
- where: shopfloor/plugin/skills/reviewing-an-interface/look.py:71
`type:<selector>=<text>` needs a CSS selector, but `report` prints only the page's text and its links. A persona that may read no code has to guess the selector, for example `input`. On a page with two fields the guess may fill the wrong one or fail, and that would read as the interface's fault. Printing each field with its name or label beside the links would close this, or the session could give the selectors in the brief.

### f3 Minor observation: the status printed is the last goto's, not the page's
- item: i1554
- where: shopfloor/plugin/skills/reviewing-an-interface/look.py:88
Only `goto` returns a status, and `act(...) or status` keeps it through every later action. With `goto:/ click:<a dead link>`, the report prints the address of the 404 page with `status 200`. I read this in `act` and `main`; I did not run it. Printing the status only when the last navigation was a `goto`, or following the page's main-frame responses, would make it true.

### f4 Minor observation: a goto to an anchor of the page already open crashes
- item: i1554
- where: shopfloor/plugin/skills/reviewing-an-interface/look.py:58
Playwright's `page.goto` returns `None` when it navigates to the same address with a different hash, so `goto:/ goto:/#changed` ends in an `AttributeError` on `.status`, with no picture and no text. I read this in the code; I did not run it. Fix: take the status only when a response came back.

### f5 Minor observation: text and links are cut with nothing said
- item: i1554
- where: shopfloor/plugin/skills/reviewing-an-interface/look.py:69
The text stops at 6000 characters and the links at 150, and no line says so. The skill asks for looks at a large product, where both limits are likely to be reached. A reader of the output may then report something missing that is on the page. One line such as "text cut at 6000 of N characters" would prevent that.
