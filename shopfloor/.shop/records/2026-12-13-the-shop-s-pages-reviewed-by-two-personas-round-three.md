---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-shop-s-pages-reviewed-by-two-personas-round-three
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The shop's pages reviewed by two personas, round three

The third and last review of the shop's pages by the two personas (quote-292 to quote-295), fresh agents with the tasks of rounds one and two. They stand in for people; they are not people. Built since round two: the home link (i1574), an epic's progress (i1575), no link of a draft number (i1577), recent changes and purposes on the front page (i1573), its contents line (i1581), and why a requirement is here (i1576).

## The three rounds, task by task

| Newcomer | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| What the product is | partly | succeeded | succeeded |
| Its jobs and their requirements | partly | succeeded | succeeded |
| Built or not | failed | partly | succeeded |
| One requirement's test and code | failed | failed (sample without tests or history) | partly: test yes, wrong code file |
| Something new | failed | partly | succeeded |

| Power user | Round 1 | Round 2 | Round 3 |
|---|---|---|---|
| Trace a requirement and back | partly | succeeded | succeeded |
| State of the specification | failed | partly | partly: no total, no changes by requirement |
| What is in flight | failed | partly | succeeded |
| Code to reason to scenario | partly | succeeded | partly: an item's requirements, not the function's |
| A replaced requirement | partly | succeeded | succeeded |
| "graph runner" with no id | failed | succeeded | succeeded |

## What it says, read by the session

- Both still mark one thing BLOCKS, the same from two sides: nothing ties a requirement to the code that does it. The pages show which files an item's commits changed, which is history. No artifact of the system holds the other fact, so no page can show it; it is a question of the specification and not of the pages.
- The newcomer's wrong code file comes in part from the sample: its first history was written by hand by the session, with notes.py under the first item alone. The finding stands without it.
- The power user did task 4 in round 2 and only in part in round 3, though no page it used had lost anything: two agents judged one guess differently. One run a round is one opinion, not a measurement.
- Three rounds were agreed, so no fourth is run.

## The newcomer, on a notes product with tests and a delivered batch

The front page was the expected "notes" one, and I changed nothing.

#### Tasks

1. **What it is: succeeded, 1 step.** It keeps a writer's passing thoughts at hand, for a writer who jots ideas down. They can add, list and remove notes. The front page never says it is a command-line tool; I only saw that under "What changed recently".
2. **Jobs and requirements: succeeded, 2 steps.** The front page lists three jobs. "Notes" groups its requirements under each; "note it down" has three (r2, r6, r9).
3. **Built or not: succeeded, 1 step.** 2 of 2 and 9 of 9 are built, and nothing is in progress. I had to infer "nothing is left to do" from three empty lists.
4. **One requirement's test and code: partly, 3 steps to the test.** For "A note added with a title and a tag is stored", the scenario and test file were easy to find. The page led me to the wrong code file.
5. **Something new: succeeded, 2–3 steps.** The review of batch-3 says an empty tag beside a real one gets stored, and that the reviewer saw no test run.

**Wrong address:** clear enough, with a way home. **Narrow window:** the pages I viewed fit, except code.

#### Findings

1. **BLOCKS: the requirement page misses the code that does it.** `/notes%23r6` lists only `store.py` and `test_note_storage.py`. The add command is in `notes.py`, which isn't listed. I found it only because text inside `store.py` mentions it, and I typed the address. r9 has the same list. The heading, "Python files its item's commits changed", describes history, not my question. I'd expect "Code that does this", ideally with lines, or a plain warning that the list may be incomplete.
2. **HURTS: nothing says whether the tests pass.** `/notes%23r6` says "Run by" a test file, with no result. The front page says "built", while `/batch-3/review-1` says no test run was seen. I'd expect "last run: passed, on this date", or "no run recorded".
3. **HURTS: the test link drops me at the top of a 162-line file** (`/tests/scenarios/test_notes.py`). Nothing there ties a line to my scenario; the margin shows only i1 and i3. I'd expect to land on the steps that run it.
4. **HURTS: searching for what the product does can miss it.** "add" and "add a note" find no requirements, though "adds" finds four. "delete a note" gives a bare "no matches". I'd expect word forms to match, and a hint when nothing does.
5. **HURTS: unexplained words.** Capability, item, batch, epic, "ready", "Named by" and r/g/i numbers appear with no explanation, and searching "capability" doesn't define it. The front page's "In flight" section is three jargon headings saying "No…". I'd expect one-line meanings, and "Nothing is being built now" when all are empty.
6. **HURTS: review findings are buried.** The empty-tag problem shows only on the review page. Neither the front page, `/i3` nor `/notes%23r11` mentions it, and the result reads "clean". I'd expect "3 minor observations" beside the review link.
7. **HURTS: "Serving no job" looks like a mistake I should fix.** On `/notes`, "A note added without a tag is refused" sits there, while its twin about titles serves a job. `/notes%23r11` doesn't mention the gap; only the review explains it. I'd expect a short explanation on the requirement page.
8. **HURTS: item pages show raw internals.** `/i2` has "retires: [r6 r1, r7 r3]", "withheld: […]", "Frame: <actor> stores <note>" and an unlabelled table above the explanation. I'd expect the plain explanation first and the rest folded, as the Notes page already does.
9. **POLISH: all three "Served by Notes" links on the front page open the top of the same page.** I'd expect each to open at its own job.
10. **POLISH: "notes" means four things.** It is the product, a capability, the "Notes" heading on items and the home link. In "In the capability notes" it looks like the home link but goes elsewhere. I'd label the home link "Front page".
11. **POLISH: in the narrow window `/notes.py` runs past the right edge**, so the whole page goes sideways. I'd expect only the code to scroll.
12. **POLISH: small wording and link slips.** "batchs" is misspelt on item pages. The pull request address on `/batch-3` is not a link. "is the name of no artifact this shop holds" is an odd way to say "page not found".

#### Keep

- The front page opening: purpose, who it is for, jobs in plain sentences, built counts.
- Requirements grouped under the job they serve, each with a readable title.
- The requirement page's order: statement, why it is here, scenario, test.
- Replaced requirements linking both ways (r1 and r6).
- Search results grouped by kind, with retired ones marked.
- The folded details on the Notes page, and the search box on every page.

#### The one change

Make each requirement page answer "which code does this, which test proves it, and did it pass?" correctly. It is the page I trusted most, and there it sent me to the wrong file.

## The power user, on this shop

The front page showed "shopsystem-bdd". I changed nothing.

#### Tasks

1. **Trace a requirement: succeeded.** Two clicks from the front page to `/product%23r7`. Its "Why it is here" names the item, batch, three quotes, three decisions and the review, each one click away. Going back, quote-90 → b602 → r7 is two clicks.
2. **State of the specification: partly.** Each capability shows its purpose and "N of N built". There is no total, and "What changed recently" names batches and items, not the requirements added, replaced or retired.
3. **What is in flight: succeeded.** One click: epics 2, 4 and 16, no open batch, nothing ready. Epic progress takes another click each.
4. **From code to the scenario: partly.** On `/plugin/scripts/spec_pages.py`, the line `def stamp` leads to i1539, then pages#r7 and its scenario. But i1539 holds three requirements, and nothing says which one `stamp` serves. I guessed.
5. **Replaced requirement: succeeded.** `/batches%23r458` says "It replaced batches#r426", one click away, and r426 links back. The reason was clear from i1548 and quote-289.
6. **"graph runner": succeeded.** One search gave 208 results, counted by kind, capability first.

**Wrong addresses** (`/nonsense`, `/i99999`, `/product%23r999`) get a clear page with search and a way home.

**Long page:** `/batches` is about 44,000 pixels tall.

#### Findings

1. **BLOCKS (task 4's last step): code leads only to an item.** One small function such as `stamp` alternates between i1539 and i1571. The margin has bare ids, no titles. I expected each function to name its items by title, and the requirements and scenarios or tests that hold it.
2. **HURTS: there is no list of epics, batches, items, quotes or decisions.** `/epics`, `/batches`, `/items`, `/quotes` and `/decisions` are capabilities *about* those things. Draft epics such as epic-15 are not on the front page; I found all 16 only by searching "epic". I expected lists with statuses, and a link to the list from each such capability.
3. **HURTS: long capability pages are one flat list.** `/batches` has 236 requirements and `/product` 89, with no contents, grouping, filter or way back to the top. I expected groups with jump links.
4. **HURTS: no summary of the specification's state.** Nobody can say "so many requirements, all built, these changed this week" without adding up 32 rows. I expected a total line and the recent changes by requirement.
5. **HURTS: the front page says "In this shop no product is described yet."** That is the first sentence an audience reads, above more than 30 built capabilities. I expected at least what the shop itself is for.
6. **HURTS: the batch page is the weak link in the trail.** `/batch-108` is titled only "batch-108", lists b602 without its title, and gives no merge date, though the front page has one. The review's result shows only on the review page, and the pull request address is plain text. I expected item titles, date, verdict and a working link.
7. **HURTS: epic tables break their ids.** On `/epic-2`, i1241 is split over three lines ("i1 / 24 / 1") and the status reads "ide / a". This is hard to read on a projector. Ids and statuses should never wrap.
8. **HURTS: search results show no item status.** In "graph runner", ideas (i1271) and delivered work (i1548) look alike. I expected the status beside each, as on the epic page.
9. **HURTS: a retired requirement does not say why or by which item.** `/product%23r14` ("holds a comma is declared") says "In its place: product#r62", a refusal about a missing actor, which looks like a mistake. The reason is in b813's notes, two clicks on. I expected "Retired by b813", with its title, on the page.
10. **HURTS: quotes are cut or say little.** Long ones stop mid-word ("capability that ac…"), and `/batches%23r426` offers only "Reset is at 9am UTC. go, all four". The words are the point of the demo. I expected the full quote, and the message it answered when it is a bare "go".
11. **HURTS: item pages open with file fields and a dense wall of notes.** On `/b602` the batch and review come last, under "Named by". I expected batch, review and requirements near the top.
12. **POLISH: some requirement titles are really repair notes.** `/graph-runner%23r23` is titled "…so spec check's v_pb3 and v_pb4 pass". An audience cannot read that as behaviour.
13. **POLISH: duplicates and raw labels.** Epic-16's items appear again under "Named by", the top search hit appears twice, and headings say "batchs" and "design-decision design-decision/…".
14. **POLISH: the first opening of `/product` was slow.** It took about 5 seconds once, then under 1. Open the pages before a demo.

#### What works well, keep it

- "Why it is here", with the scenario on the same page.
- Two-way links between a requirement and its replacement, with retired words kept.
- Search from every page, by words or id ("0194" finds the decision), with counts.
- The front page's jump links, and one plain line when nothing is open or ready.
- Quotes shown inside their conversation.
- Epics showing "145 of 199" with undelivered items first.
- Speed: most calls took about a second or less, browser start included.

#### The one change that would help most

Carry "Why it is here" to every step of the trail. Batch, item, retired requirement and code function should each open with the same short, titled chain: words, decision, item, requirement, batch with date and verdict, scenario. Today only the live requirement page tells the story well.
