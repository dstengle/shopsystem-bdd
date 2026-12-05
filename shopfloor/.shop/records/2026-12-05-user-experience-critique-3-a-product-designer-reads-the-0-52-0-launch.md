---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-05-user-experience-critique-3-a-product-designer-reads-the-0-52-0-launch
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-05
---

# User-experience critique 3: a product designer reads the 0.52.0 launch

# User-experience critique 3: a product designer reads the 0.52.0 launch

Run by the session at the person's direction (directive-23) on release 0.52.0, as published at dstengle/shopfloor. One read-only agent in the persona, reading the repository page and docs as a newcomer arriving from a launch post.

Sam's read is below. I changed no files. Two things are unchecked: whether the shopsystem-bdd links are public, and how the session-start list looks in a real session.

---

## 1. The first 30 seconds

"Specs drift from the tests, and Claude guesses at what you meant." That opening names a pain I've had, and the second paragraph says who it's for and what my first session ends with. Platforms, two install lines and `/tutorial` all show up before I scroll, which is a real front door. Then the explanation of the example arrives: bounded context, domain model, vocabulary, "the operation `shape`". It's a self-referential example about a *backlog service shaping items*, and my attention drops there. I'd still install it, because the refused-line and L1-clash demos are the best "why" on the page. I'd just get to them slightly bruised.

## 2. What landed

- **Pain before mechanism.** The hook is the README's first sentence.
- **Platforms up front.** They come before the install block.
- **`/tutorial` visible.** It's on the first screen.
- **Plain marketplace blurb.** `plugin.json` reads "Turn plain-English requirements into checked, testable Gherkin scenarios…". Clean.
- **"What the plugin keeps."** Honest and specific: quotes, nothing leaves the machine but what the session pushes, issues only after you agree to the draft. Big trust win.
- **Clearer refusals.** Each of batch start's up-front refusals has a troubleshooting entry that ends in a sentence to *say* ("Add … as origin and push main").
- **Getting started as a conversation.** The "You say / The session answers" format works really well.
- **Skill descriptions in user words.** Half landed (see #6).

## 3. What still trips a newcomer, ranked

1. **The platform story has three versions.** README top says "on macOS or Windows, run it in a … devcontainer". README *Install*, `getting-started.md` §1 and the `troubleshooting.md` entry "`shop tools probe` says a grammar tool is missing" all say "build GF 3.12 yourself and set `$SHOPSYSTEM_GF`". That's the last place a page asks the reader to build and run something. **Fix:** say "devcontainer" everywhere, and move `$SHOPSYSTEM_GF` to the commands reference.
2. **README, "A requirement and its scenario": the wrong first example.** A meta line about items and backlogs comes before the friendly notes example. **Fix:** lead with notes r4 ("When the person removes a note…") and its scenario, as Getting started does. Move the paragraph about the domain model and vocabulary under "Ports and adapters".
3. **`getting-started.md` §3: an id in the first minute.** I'm asked for `bounded-context/<domain>/<path>`. Nobody knows that syntax yet. **Fix:** have the session propose one from the folder name ("I'll call it bounded-context/you/notes; fine?").
4. **Two front doors.** README top says `/tutorial`, README *Install* says "Set up this repository for the plugin.", and Getting started never mentions `/tutorial`. **Fix:** one sentence in both places, e.g. "Type `/tutorial` to be guided, or say 'Set up this repository' to start on your own product."
5. **Links to `dstengle/shopsystem-bdd`.** The README's first example, the docs home and the code map all point at a repo other than the one I landed on. If it isn't public, my first click 404s. **Fix:** make sure those files are reachable from the published repo, or quote them inline.
6. **Some skill descriptions still open on internals.**
   - `shaping-items` and `raising-a-request` carry "`language: codified-2`, the controlled language 4".
   - `analyzing-a-batch` still says "the shopsystem-bdd workflow", the old name leaking.
   - **Fix:** use the one-liners from the `docs/index.md` skills table, which are lovely, as the first sentence.
7. **`docs/index.md` "Where to start" skips Getting started for talkers.** "If you talk with Claude" sends me to Talking with Claude and Concepts, and the map has no Tutorial node. Also, `upgrading.md` puts its newest section near the bottom, while CHANGELOG is newest-first. **Fix:** start every path at Getting started, and make upgrading newest-first.

A minor one: `gh auth login` is still a command the reader runs. That's fair, since it's interactive. Say so once in README *Install* ("the one command you'll type yourself") so it doesn't read as a slip.

## 4. The launch post

**Hook:** "Claude guesses at what you meant; shopfloor won't let it. Every requirement is plain English with exactly one meaning, checked against every other line, and turned into a test the code must pass."

**Lead visual:** the clash, side by side. These are the two lines:

```markdown
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.
- [r6] When the person removes a note, the notes service shall set the status of the note to `kept`.
```

And this is what the logic check says of them:

```text
L1 notes#r4 and #r6 clash: on "the person removes a note", r4 sets the status of a note to `removed` and r6 to `kept`
L3 notes#r6 sets the status of a note to `kept`, which no transition allows
```

Caption it with the README's own line: "found in a red build, or never." Anyone who has shipped from a fuzzy ticket gets it at once.
