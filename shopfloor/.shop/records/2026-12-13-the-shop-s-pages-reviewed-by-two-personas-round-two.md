---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-shop-s-pages-reviewed-by-two-personas-round-two
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The shop's pages reviewed by two personas, round two

The second review of the shop's pages by the two personas of the first (quote-292 to quote-295), each a fresh agent with the same tasks, told neither what was changed nor what round one said. They stand in for people; they are not people. Between the rounds: the front page (i1555), the pages of a capability (i1556, i1565) and of a requirement (i1557), and the search (i1558, i1571).

## What it says, read by the session

- The newcomer says what the product is and names its jobs and their requirements, which round one could do only in part. Its two blocking findings, no test and no code on a requirement's page, come from the sample: plugin/docs/examples/notes-cli ships no tests and no history. On a notes product a batch built, the same page links the test module, the item and the batch. Round three needs a product with both.
- The power user fails no task. One thing still blocks: nothing shows what changed recently.
- Both ask for a way to the front page from every page, and both ask for a requirement's reason in one place.
- A fault found: a draft number in an item's notes of its renumbering links the requirement that has that number now.

## A mistake in how it was run

The two addresses were first given the wrong way round, so each persona began on the other's product. The power user's run was stopped; the newcomer's ran to its end on this shop and is kept below, as what the pages say of a shop that declares no product. It is not counted as round two. A brief is now to name the title its first page must have.

## The newcomer, on the notes product

**Overall:** the front page explains the product well. The trail stops at the requirement page, which shows neither a test nor the code.

#### Tasks

1. **What the product is: succeeded, 1 step.** It keeps a writer's passing thoughts at hand, and it is for a writer. They can note a thought down, see every note they kept, and remove the ones they are done with. The front page never says it is a command-line tool.
2. **Jobs and requirements: succeeded, 2 steps.** The front page lists three jobs. Any "Notes" link leads to requirements grouped under each job. "Note a thought down" is served by r2, r6 and r9.
3. **Built or not: partly, 1 step.** The front page says "2 of 2 built" and "8 of 8 built". That seemed clear until every requirement page I opened said "No test runs it."
4. **One requirement's test and code: failed by following links.** I took "A note added without a title is refused" (3 pages from the front). It shows a scenario, then "No test runs it.", and nothing about code. I found `notes.py` only by guessing a search for "title" (2 more steps), then matched lines 23–25 by eye.
5. **Go back and discover something: partly.** No page I reached by links or search has a link to the front page, so I needed the browser's back button. By searching I found `store.py`, which keeps notes in a `notes.json` file. Nothing on the front page hints that code can be viewed here.

**Wrong address** (`/nonsense`): handled, with a link home. **Narrow window:** the front page and a requirement page read well, with nothing cut off.

#### Findings

1. **BLOCKS: a requirement doesn't lead to its code** (`/notes%23r2`, and all the others I opened). "Which code does this?" is my main question. I expected "Code: notes.py", ideally with the lines.
2. **BLOCKS: "No test runs it." with no explanation** (all 8 Notes requirements, and `/note-storage%23r1`). I can't tell whether tests are missing, were never run, or live elsewhere. I expected the test's name and last result, or a sentence saying why there is none and what to do.
3. **HURTS: "8 of 8 built" sits beside "No test runs it."** (`/`, `/notes`). I no longer know what "built" promises. I expected the count to say both, such as "8 built, 0 tested", with "built" explained.
4. **HURTS: no way home** (`/notes`, requirement, code and search pages). Only the wrong-address page links to the front page. I expected the product's name at the top of every page, linking home.
5. **HURTS: code is invisible unless you guess a search word** (`/`). No page links to `notes.py` or `store.py`, and searching "code" gives "no matches". I expected a "Code" list on the front page.
6. **HURTS: code pages are dead ends** (`/notes.py`, `/store.py`). They have no links back to the requirements they serve, and `import store` isn't a link. I expected "Serves these requirements".
7. **HURTS: search misses words I had just read on the front page** (`/?search=writer`, `/?search=thought`). Both say "no matches", though they are in the product's own description. "test", "batch" and "epic" also find nothing, with no suggestion of what to try. I expected the jobs to be searchable.
8. **HURTS: a requirement page doesn't name its job** (`/notes%23r2`). It says only "In the capability notes", so arriving from search I lose why it exists. I expected the job's sentence at the top.
9. **HURTS: all three jobs link to the top of the same page** (`/`). I had to find my job again there. I expected each link to land on its job, or the requirements listed under it with their count.
10. **HURTS: "Named by" and "Relied on by" are unexplained** (`/notes%23r6`, `/note-storage`). The r6 page lists note-storage#r1 under "Named by", but I couldn't tell which needs which. I expected "Needs: Storing a note keeps it", with titles rather than codes like `notes#r8`.
11. **POLISH: unexplained jargon.** "Started epics", "Open batch" and "Ready items" fill the lower front page only to say there are none. "Details of the capability" shows "codified-2" and "rests_on". The wrong address says "the name of no artifact this shop holds". I expected "Nothing is being worked on right now" and "There is no page called nonsense".
12. **POLISH: the search hint "a name such as i12"** means nothing to me, and `i1` finds nothing here. I expected an example that works, such as "remove" or "r2".

#### Keep

- The front page's order: purpose, who it is for, jobs, then what it does.
- Requirements grouped under the job they serve, with plain titles above the formal wording.
- A readable scenario on every requirement page.
- Search results grouped by kind with counts, and code searched too.
- Clean, readable code pages with line numbers.
- The calm layout, the narrow view, and the wrong-address page's way back.

#### The one change that would help most

On each requirement page, finish the chain: the job it serves, its scenario, the test that runs it with its result, and the code that does it, each a link. Link the code pages back the same way.

## The power user, on this shop

I followed the real trail through about 60 pages. Nothing in the trace itself was broken, but the interface can't show what changed recently, and it sometimes links to the wrong requirement.

**Tasks**

1. **Trace a requirement and go back: succeeded, 7 clicks.** From the front page I went to Product, product#r89, b842 and quote-104, then batch-205 and its review. The way back works too. No decision is named anywhere on this trail, and the page doesn't say there is none.
2. **State of the specification: partly, 1 page.** The capabilities, their sizes and "all built" are clear at once. "What changed recently" has no answer anywhere.
3. **What is in flight: partly, 2 steps.** The front page shows three started epics, no open batch and nothing ready. To learn what is left in an epic, I had to open its items one by one.
4. **Code to reason to scenario: succeeded, 3 clicks.** In spec_pages.py, `_python` led to i1538, pages#r10 and its scenario. I had to guess which of the item's three requirements applied.
5. **Replaced requirement: succeeded, 2 clicks.** batches#r458 says it replaced r426, and i1548 with quote-289 says why. This is the best demo in the interface.
6. **"graph runner": succeeded, 1 search.** It found 208 results, with the capability first.

**Findings, most serious first**

1. **BLOCKS (part of task 2). Nothing shows what changed recently.** This affects `/` and every batch page I opened.
   - Batch pages carry no date.
   - Searching "what changed recently" gives "no matches".
   - I'd expect the last merged batches on the front page, with date, item titles and the requirements added or retired.
2. **HURTS. Some links lead to the wrong requirement.** The notes on `/b842` say "renumbered: product#r75 -> product#r88".
   - The old draft number r75 links to today's product#r75, which is about inf and nan and has nothing to do with it.
   - That page then lists b842 under "Named by", so the false link runs both ways.
   - i1557 has the same kind of renumbering links.
   - Draft numbers should not be links.
3. **HURTS. There is no way home.** Capability, item, batch, requirement and search pages have only the search box. Only the wrong-address page links to the front page. I'd expect the shop's name at the top of every page, linked.
4. **HURTS. Epics don't show progress.** `/epic-16` lists eight bare ids, then a "Named by" list with titles but no statuses.
   - i1553 and i1554, the two still ideas, are missing from the titled list, so the unfinished work is the hardest to see.
   - `/epic-2` and `/epic-4` also give no statuses.
   - I'd expect one list of items with title and status, unfinished first.
5. **HURTS. There is nowhere to browse batches, items, decisions, quotes, epics or directives.**
   - "Batches" and "Decisions" on the front page are capabilities.
   - Searching "epic" gives 250 results, "batches" 3,660, and "status idea" 749.
   - I'd expect a list for each kind, newest first, with status.
6. **HURTS. A requirement's page doesn't give its reason.** `/product%23r89` gives the item and batch, but not the quote, review or decision. Those take further pages, which is jumping around in front of an audience. I'd expect the whole chain in one place: words, decision, item, batch, review.
7. **HURTS. "Named by" mixes causes with passing mentions.** i1538 uses quote-268 and batch-379 only as examples of names, yet they are linked like real sources. Searching quote-268 returns items that cite it only as an example.
8. **HURTS. An item's links to its history are buried.** On `/b842` the batch and review are at the very bottom, under a long unbroken block of notes and the code files. I'd expect "Asked for in, built in, reviewed in" at the top.
9. **HURTS. Very long capability pages have no way around them.** `/batches` is about 44,000 pixels tall, with 236 requirements in one run and then a long list of items. There are no sub-headings, contents or filter.
10. **HURTS. Batch and review pages and results have no title.** The heading is just "batch-205", and its task table shows only "b842". The 17 review results for "graph runner" are bare ids. I'd expect item titles and the review's result.
11. **POLISH. Code is marked by its last change, not its function.** In spec_pages.py, `_python` is split between i1538 and i1557. Blank lines get their own item too.
12. **POLISH. Pull request addresses are plain text** on batch and review pages.
13. **POLISH. Raw storage details come first.** Examples are the full id, "kind", "[]", session ids and microsecond times. Tables inside quotes show as raw pipes, and one heading reads "batchs".
14. **POLISH. Some ids in running text are dead.** On `/b842`, "r47 retired" isn't a link, though `/product%23r47` exists.

**Keep**

- Pages opened in about a second or less, so there were no embarrassing waits.
- "It replaced" and "In its place", with the retired wording kept.
- The scenario and the test that runs it, on the requirement's own page.
- Quotes shown inside the conversation they came from, with the items they led to.
- The item beside each passage of code.
- Search that takes ids or plain words, groups by kind with counts, and marks retired requirements.
- A helpful page for wrong addresses.
- The "46 of 46 built" counts.

**The one change that would help most**

Put the whole chain at the top of every requirement and item page: the person's words, decision, item, batch with date, review, and what it replaced. Each should have its title and link, kept apart from mere mentions. The batch dates would also feed a "recently changed" list on the front page.

## Not counted: the newcomer, on this shop by mistake

**One caveat first.** These pages describe shopfloor itself, not my notes tool, and nothing on them says so. No product is declared here, so I couldn't judge what the pages look like for a declared product. The requirements on `/pages` (r21 to r23) say the front page should show the purpose, users and jobs once a product is declared.

#### Tasks

1. **What it is and who it is for: failed** (4 steps). The front page has only the name "shopsystem-bdd" and a word list. Searching "what is this product for" gave 150 results and no answer. My guess is a tool that writes requirements and builds code through Claude Code, but I pieced that together from scattered pages.
2. **Jobs and their requirements: failed** (4 steps). The front page has no jobs. "Product" turned out to be rules about declaring products. Searching "job" gave 308 results, none of them a job of this product.
3. **Built or not: partly** (3 steps). Every count reads "N of N built", so the built side is clear. For the rest I found three started epics, but no count of what is left in them.
4. **One requirement to its test and code: partly** (4 steps: Handoffs, first requirement, test file, code file). The scenario and test file were easy to find. The code was a guess among 16 files.
5. **Back to the start, find something new: succeeded** (2 steps). Only the browser's Back button, or typing the address, returned me to the front page. From there epic-16 led to the person's own words (`/quote-292`), a nice surprise.

**Wrong address** (`/my-notes`): clear, and links to the front page. **Narrow window**: the front, epic and requirement pages read well; code is cut off at the right edge.

#### Findings

1. **BLOCKS: the front page doesn't say what the product is** (`/`). There is no purpose, no audience and no hint that a declaration is missing. I expected one or two sentences, or "No product is described yet; here is how to add one".
2. **BLOCKS: missing jobs are not mentioned** (`/`). I can't tell whether there are none, whether they are elsewhere, or whether I missed them. I expected "No jobs declared yet", with what a job is and how to add one.
3. **HURTS: "What it does" is 32 bare words in alphabetical order** (`/`). "Applying", "Laying" and "Graphs" mean nothing to me, and nothing shows how they relate. Each capability page has a purpose sentence. I expected it beside the name, and related ones grouped.
4. **HURTS: "all built" hides unfinished work** (`/`, `/epic-2`). Everything reads 100%, yet three epics are in flight. The epic page lists dozens of items without their status, so I would have to open each one. I expected "x of y done" on the epic and a status beside each item.
5. **HURTS: no link to the front page from ordinary pages** (`/handoffs`, `/handoffs%23r1`, `/plugin/scripts/handoff.py`). Only the wrong-address page has one. I expected the product name at the top of every page, linking home.
6. **HURTS: a requirement doesn't say which code does it** (`/handoffs%23r1`). "Python files its item's commits changed" is a closed list of 16 files, mixing code, tests and unrelated-looking parser files. I expected the likely main file first, and tests separate from code.
7. **HURTS: the test page shows no test** (`/tests/scenarios/test_handoffs.py`). It is a short file that loads scenarios from elsewhere. It names the step code only in prose, without a link, and nothing says whether the test passes. I expected a link to the step code and the last result.
8. **HURTS: words are never explained**: capability, epic, batch, item, quote, "Ready items" (`/`, `/epic-16`). I expected a short explanation on first use, or a one-page "how to read this".
9. **HURTS: search swamps a newcomer.** "notes" gave 2277 results, and "not built" gave 480, none a list of unbuilt things. Links are ids (`b253`) with the title as plain text beside them. I expected titles as links and a way to narrow by kind.
10. **HURTS: capability pages are one long flat list** (`/product`). It has 89 requirements with no subheadings, and main behaviour sits among refusals and edge cases. I expected the main behaviour first and refusals folded.
11. **POLISH: "31 more with no requirement" is unexplained** (`/`). `/telemetry` turned out to be a leftover whose requirements had moved. I expected "older, replaced parts", with a link to the replacement.
12. **POLISH: internal details come before the goal on epic pages** (`/epic-16`). The long id, kind and bracketed id lists sit above it.

#### Keep

- The requirement page: plain title, sentence, scenario, test link, and the item and batch that brought it, all in one place.
- Built counts beside each capability, and the purpose at the top of its page.
- Code pages linking passages to the work that wrote them.
- The search box on every page, results grouped by kind with counts, and the wrong-address page.
- The clean, uncluttered look, which holds up in a narrow window.

#### The one change

Make the front page open with a short plain account: what this is, who it is for and its jobs, with each capability's purpose sentence beside it. When nothing is declared, say so and say how to fix it.
