---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-exploration-pages-reviewed-by-two-personas-round-1
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The exploration pages reviewed by two personas, round 1

The first review of the exploration pages by two personas (quote-292 to quote-295), each an agent given a persona, six tasks or fewer and a real browser, and neither the files nor the interface's code. The personas stand in for people; they are not people. Reviewed: the pages as i1536, i1538 and i1539 left them.

## How it was run

Chromium in the image mcr.microsoft.com/playwright/python:v1.49.0-noble, in the network of the machine the pages are served on. One call takes a chain of actions (open, click, scroll, type, window size) and gives the page's text, its numbered links and a picture, which the reviewer looks at. The new user was given the notes example (plugin/docs/examples/notes-cli), the power user this shop.

## What both ask for first

A front page, and the requirements of a capability's page as links. Then: a requirement's page that leads to its scenario, its code, its job and what it replaced; and a search.

## The new user

### Tasks

1. **What the product is: partly, 1 step.** My best answer: "It adds, lists and removes notes. It seems to be for one person working at a command line." I only have "Adding, listing and removing notes", the word "notes-cli" and "the person". No page says who it is for.
2. **Jobs and their requirements: partly, 1 step and a full scroll.** I saw "serves: keep-notes", "clear-notes" and "find-notes" and guessed these were the jobs. I collected the requirements for keep-notes by hand (r2, r6, r9). What each job means is written nowhere, and /keep-notes gives an error.
3. **Built or not: failed, 1 step.** The only hint is a table row, "unbuilt []". I guess it means everything is built, but nothing says so.
4. **How a requirement is tested and coded: failed.** From /notes I could not open any requirement. After I learned the address form elsewhere, /notes%23r2 showed only the sentence again, with no test and no code.
5. **Something I didn't know existed: failed by browsing.** /notes has no links at all. By typing about 20 guessed addresses I found /note-storage, a second part of my product. A normal person would have given up.

### Findings

1. **BLOCKS: /notes is a dead end.** The address I was given has no link, menu or search. I would conclude this one page is everything. I expect every requirement, job and related part to be clickable.
2. **BLOCKS: there is no front page.** `/` is a "page not found" with one line: "is the name of no artifact this shop holds". The sentence has no subject, and the page has no way out. I expect my product's name, what it does, its parts and jobs, and how far along it is.
3. **BLOCKS: no tests or code anywhere.** /notes%23r2 and /notes%23r5 repeat one sentence and stop. That was half of what I came for. I expect the scenarios, test file, code file and last result, or a plain "none yet".
4. **BLOCKS: built or not built is not stated.** "unbuilt []" on /notes is a programmer's empty list that I have to decode. I expect "8 of 8 built", and a mark on each requirement.
5. **HURTS: jobs are bare labels.** "serves: keep-notes" on /notes is not a link and is not explained, and requirements are not grouped by job. The requirement pages (/notes%23r2) drop the job entirely. I expect the job in a sentence, with its requirements beneath it.
6. **HURTS: the link between the two parts shows from one side only.** /note-storage says what relies on it. /notes mentions "the note storage service" in r9 and r10 without linking it, and shows "rests_on []", which reads as "depends on nothing". I expect /notes to say it uses Note storage, with a link.
7. **HURTS: the page opens with a table of internals.** On /notes, eleven rows (narrator, group, specifies, codified-2, rests_on and so on) fill half the first screen, above the one sentence I can read. I expect the purpose first and these details folded away.
8. **HURTS: the order hides the story.** /notes starts with a refusal (g2), then removing (g4, g5), and only then adding (g6) and listing (g7). I expect the main path first: add, list, remove, with refusals after.
9. **HURTS: wrong addresses give no help.** /nothing-here says "is the name of no artifact this shop holds". "Artifact" and "shop" mean nothing to me, and there is no link home or list of what exists.
10. **HURTS: dropped requirements lead nowhere.** /notes lists "retired [g1, r1, g3, r3]" and ends with an empty heading, "Dropped". /notes%23r1 silently shows the whole Notes page instead. I expect what was dropped, why and what replaced it.
11. **POLISH: "Named by" is unclear.** On /notes%23r8 it lists the storage requirement and then its parent part, which looks like the same thing twice. I read it as "who named this". I expect "Relies on: Storing a note keeps it".
12. **POLISH: links are codes.** "Relied on by: notes#r6, notes#r8" on /note-storage makes me click to learn what they are. I expect the titles.

### Works well, keep it

- Requirement titles are short, plain sentences I understood at once ("A note added without a title is refused").
- Each requirement has its own page with its title and a link back to its part.
- Where links exist, they work in both directions: /note-storage to /notes%23r8 to /note-storage%23r1.
- Pages are calm and readable. At 420 wide, /notes wraps cleanly with nothing cut off.

### The one change that would help most

A front page at `/` that says in plain words what my product is. It would list its jobs, with the requirements serving each as links marked built or not built. Each requirement's page would then show its tests and code.

## The power user

The trace works once I am on an item, but I need to know an id to start. The shop's overall state can't be seen anywhere.

### Tasks

1. **Trace `product` to the words and back: partly.**
   - `/product` links no requirement, so I typed `/product%23r7`.
   - From there it is smooth: b602, then batch-108, then its review. b602 also links quote-91 and decisions 0128 and 0129. That is about six steps.
   - The links back exist: quote-91 to b602 to r7.
2. **State of the specification now: failed.** `/`, `/specification` and `/spec` are all "No page". I could read one capability at a time if I knew its name. There are no counts, totals or recent changes.
3. **What is in flight: failed without known ids.** `/epics`, `/items`, `/batches` and `/backlog` open capabilities, not lists. Typing `/batch-386` (building) and `/epic-2` (started) worked. Nothing lists the ready items.
4. **Code to reason to test: partly.**
   - In `spec_pages.py`, `held` is marked i1539. One click shows why it exists, its requirements pages r7 to r9, and its test files.
   - Nothing says which requirement the function serves, or which scenario holds it.
5. **Replaced requirement: partly.**
   - `/consistency%23r59` says nothing about replacing anything.
   - Its item i1298 says "retires: [r59 r5]" in plain text and gives the reason in its notes.
   - The old r5 can't be read: its link opens the top of the consistency page.
   - batches#r430 and consistency#r58 show no replacement.
6. **"Graph runner" without an id: failed.** There is no search, and `/graph%20runner` is "No page". I only met related items because I already had r430.

### Findings

1. **BLOCKS: no front page.** `/` shows one line, "is the name of no artifact this shop holds", with the name missing and no links. A live demo opens on an error. I expect the capabilities, epics, running batch, ready items and recent changes.
2. **BLOCKS: no search**, by word or by id, on any page. I expect a box on every page that finds titles, lines and quotes.
3. **BLOCKS: requirements on a capability page are not links** (`/product`, `/batches`). The main route down from the specification is a dead end, though the same ids are links on item pages. Each `[r7]` should open its page.
4. **HURTS: a retired requirement opens the wrong thing.** `/product%23r14` shows the whole Product page headed "capability product#r14", with no notice and no old text. I expect the old wording, "retired", what replaced it, the item and the reason.
5. **HURTS: a live requirement doesn't show its history.** `/consistency%23r59` and `/batches%23r426` show the line and "Named by" items. They don't say what it replaced, or that ready item i1548 is due to retire r426.
6. **HURTS: "Named by" mixes the item that brought a requirement with items that only mention it.** `/batches%23r430` lists i1475, i1512 and i1548 alike; only i1475 holds the line. I expect "brought by i1475, built in batch-373", then the other mentions.
7. **HURTS: no route from a requirement to its scenario.**
   - Requirement pages name no test or code.
   - `tests/scenarios/test_product.py` only names `product.feature`, and the two feature addresses I guessed are "No page".
8. **HURTS: `/epic-2` doesn't show progress.** It has well over a hundred bare ids in one table cell, with no titles or statuses, so I can't say what is done or left. I expect items grouped by status, with titles.
9. **HURTS: long pages have no way around them.**
   - `/batches` is about 52,000 pixels tall, with no contents list, and its "Named by" list is at the very bottom.
   - The "batches" link on r430 lands at the top, not at r430.
10. **HURTS: planned requirements have no page.** r455 and r456 on `/i1548` are not links, and `/batches%23r455` is "No page". I expect "proposed by i1548, not built".
11. **HURTS: wrong addresses are dead ends.** `/B602`, `/0194` and `/r7` give one line, with no suggestion and no link out.
12. **POLISH: the details table squeezes its labels** to one or two letters a line on `/epic-2` and `/batches`. On `/batches` it fills more than a screen before the purpose, mostly retired ids. It looks broken to an audience.
13. **POLISH: linked lists lack the facts I choose by.** Items have no status, reviews have no verdict, and decisions show a long address before their number. The heading reads "batchs".
14. **POLISH: pull request addresses are plain text** on `/batch-108` and its review, so the last step to the change is copy and paste.

### Keep
- Links in both directions, with titles beside the items.
- Ids inside ordinary prose are links, including "decision 0129".
- The item page as the hub: notes, requirements, files, batch and review together.
- Code with the item beside each block of lines. It is the best thing to demonstrate.
- Quotes with the conversation around them.
- Status badges and calm, readable pages.
- Speed: most pages took about a second including browser start, and `/batches` took 1 to 2.5 seconds.
- Going back returned me to roughly where I had been.

### The one change

Build a front page with a search box: every capability with its size and unbuilt count, open epics, the running batch, ready items and recent changes. It would fix tasks 2, 3 and 6. Making the requirements on capability pages links is the smallest fix and should come with it.
