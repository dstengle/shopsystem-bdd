---
name: reviewing-an-interface
description: Use when the person asks to build, flesh out or review a page, a screen or another interface people look at, or wants its UI or UX judged. Also before the merge of a batch that changes what such an interface draws. It looks at each changed page in a real browser before the merge, and has personas do the same tasks on the interface in rounds until nothing blocks them. Not for a program's text output.
---

# Reviewing an Interface

## Overview

Requirement lines, tests and a code review can all be sound while the page drawn is not: a statement printed eight times, an empty section, a search that misses the word a user types. Only a look finds these. This skill holds two practices: **the look**, the session's own, before the merge of each batch that changes what is drawn; and **the persona rounds**, in which agents standing in for people do real tasks with a browser and say what stopped them.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`. `<skill>` is this skill's base directory.

## The browser

The helper `look.py`, beside this skill, runs Chromium in a docker image that shares your session's network, so it reaches an interface you serve on 127.0.0.1. Start it once, one command a call. Which start depends on where your session runs.

Your session runs on the machine itself:

```
docker run -d --name interface-look --network host --ipc host mcr.microsoft.com/playwright/python:v1.49.0-noble sleep infinity
```

Your session runs inside a container, such as a devcontainer (the file `/.dockerenv` is there). There `host` is the network of docker's machine, and 127.0.0.1 is refused; share your own container's network, named by what the command `hostname` prints:

```
docker run -d --name interface-look --network container:<the output of hostname> --ipc host mcr.microsoft.com/playwright/python:v1.49.0-noble sleep infinity
```

When docker answers that there is no such container, `hostname` is not the name docker knows yours by: use the container's real name, as `docker ps` lists it, or, where your container itself runs with `--network host`, the command with `--network host` above.

Then, in both:

```
docker exec interface-look python3 -m pip install --break-system-packages playwright==1.49.0
docker cp <skill>/look.py interface-look:/tmp/look.py
```

Each look is one chain of actions from a fresh browser, then its picture copied out and read:

```
docker exec interface-look python3 /tmp/look.py http://127.0.0.1:<port> /tmp/<who>.png size:1200x900 goto:/ full
docker cp interface-look:/tmp/<who>.png <a scratch folder>/<who>.png
```

It prints the address, the status of the page shown, the title, the page's text, its numbered links, and each field a person can fill, with the selector `type` takes and its label, placeholder or name; under `NOT TYPED`, the select, checkbox and radio controls `type` does not fill. After `press`, it waits for the page the key leads to. It says what it cut and how much there is in all: what is missing after such a line may still be on the page. Put an action in single quotes when it holds a space, a bracket or a parenthesis. The actions are `goto:/path`, `click:<link text>`, `nth:<link number>`, `type:<selector>=<text>`, `press:<key>`, `back`, `scroll:<px>`, `size:<width>x<height>` and `full` (the whole page in the picture). Each `<who>` has a picture of its own, so two never overwrite each other. At the end: `docker rm -f interface-look`.

**No docker: ask the person** to start it, or to look at the pages themselves and say what they see. Say in the report which pages nobody looked at; never claim a look that was not made.

## Process

Step 1 is made for every batch that changes what is drawn. Steps 2 to 6 are made when the interface is built or fleshed out over several batches, or the person asks for its UI or UX to be judged.

1. **Look before the merge.** Serve the interface from the batch's worktree, so the code is the batch's, on real data.
   - Picture each changed page at 1200 and at 420 wide (`size:1200x900`, `size:420x900`, each with `full`) and read the picture, not only the text: what repeats, what is empty, cut off or split over lines, what looks like a link and is none.
   - Do two or three real tasks on it, on a small product and on a large one: a search with the words a user would type, a way from one page to another and back.
   - Hold each page against the item's Look notes (step 5).
   - What breaks a requirement line is a defect: fix it before the merge. What no line says goes to the backlog in the same turn, with `python3 <scripts>/shop work idea "<what to change>" --note "<the page and what was seen>"`.
   - What the person says feels wrong at the look becomes a rule of the channel, checked on every screen (`shopfloor:checking-every-screen`), not a fix of that page alone.
2. **Prepare a round.** At most as many rounds as the person agreed, three with nothing said.
   - Choose two or three personas who differ in what they know and what they want (one new to the product, one who uses it every day), and write each four to six tasks in the persona's own words, naming no page and no control.
   - Give each a sample that has what a real product has: tests, a history and a delivered batch. A bare sample gives findings about the sample.
   - Serve each persona's sample, open each address yourself, and check it by its page's title. Name that title in the persona's brief, with the instruction to stop and say so when the first page's title is another: swapped addresses lose a round.
3. **Run the round.** Each persona is a fresh `shopfloor:interface-persona` agent, all at once. Its brief holds who it is, its tasks, its address and title, the two look commands above with its own `<who>`, the list of actions from "The browser", and the form of its report. It also says that each call starts from a fresh browser, so a chain repeats the steps before it. The browser is its only way in: no files and no code, but the pictures it takes. It is told neither what changed nor the earlier findings. Its report says:
   - for each task: succeeded, partly or failed, with the steps it took;
   - its findings, each marked BLOCKS (a task could not be done), HURTS (done, with trouble) or POLISH;
   - what to keep, which works and must not be lost;
   - the one change it would make first.
4. **Judge what blocks.** For each BLOCKS, see it yourself in the browser and say whether the fault is the interface's, the sample's or the specification's, before anything is shaped: a sample's fault is mended in the sample. Keep the reports as a record, `python3 <scripts>/shop work record "<title>" --kind analysis --summary "<the index row>" --body <file>`. Then pick the slice that unblocks most; every other finding worth doing goes to the backlog with `shop work idea`.
5. **Shape the slice.** Shape it with shopfloor:shaping-items and build it with shopfloor:building-a-batch.
   - What a page holds and what it links to is a requirement line.
   - The order, place and arrangement of what it holds go into a chore with a test that holds them, and into the item's note under the word Look, which step 1 reads.
   - A chore that changes an arrangement changes what existing tests expect: name the capability's shared test helpers among its files from the start.
6. **Go again, or stop.** After the merge, give the same tasks to fresh `shopfloor:interface-persona` agents (steps 2 to 4) and compare the rounds task by task, never by the number of findings: an agent always fills its list, so the number does not fall. Stop when no task is blocked or the rounds are used. Report to the person: each task's result round by round, what was built, what still blocks and the items it went to, and that the personas are agents standing in for people, not people.

## Red Flags

| Thought | Reality |
|---|---|
| "The tests and the review are clean, merge it" | Neither opened the page; look first |
| "The text it printed reads well" | Read the picture: repeats, gaps and cut-off text show only there |
| "The small example looks fine" | Do the tasks on a large product too |
| "I'll tell the persona what we fixed, so it checks that" | Then it looks for the fix; give it the same tasks and nothing else |
| "Round two has as many findings as round one, so nothing improved" | Compare the tasks; the list is always full |
| "A persona is blocked, so I'll shape the fix" | Say first whose fault it is: the interface's, the sample's or the specification's |
| "Docker is missing, the page is surely fine" | Ask the person; a look not made is said to be not made |
