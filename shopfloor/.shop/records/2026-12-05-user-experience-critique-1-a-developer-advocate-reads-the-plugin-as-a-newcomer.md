---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-05-user-experience-critique-1-a-developer-advocate-reads-the-plugin-as-a-newcomer
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-05
---

# User-experience critique 1: a developer advocate reads the plugin as a newcomer

# User-experience critique 1: Priya, a developer advocate, reads the plugin as a newcomer

Run by the session at the person's direction (directive-23: periodically a friendly but knowledgeable persona critiques the user experience), on main after release 0.51.0, while b1085, b1086, b1089 and b1100 were in flight. One read-only agent in the persona.

# Priya reviews shopfloor

## 1. First impression

The opening paragraph makes a bold, specific promise: plain English with a strict grammar, a logic check across every line, and Gherkin you never write by hand. I'd keep reading, because the requirement-to-scenario pair right under it shows the idea working, which most plugin READMEs never do. But the first screen never says what problem I have that this solves, and install doesn't appear until line 154.

## 2. What delights

- **The refusal demos** (README, "What it will not let you write"). The ambiguous-"it" refusal and the r4/r6 clash caught by `shop spec logic` are the best "aha" moments I've seen in a BDD tool. Lead with these.
- **"You talk; Claude runs the plugin's tools"** (README:87). The five-step basic flow is a clear mental model, and "no approval is waited on" is refreshingly honest.
- **Traceability** (README, "From conversation to code"). The chain from quote to item, line, scenario, commit and PR is something a team lead buys on sight.
- **The tone of the troubleshooting page.** "This page is for anyone who's just been told 'no'" is warm, and teaching people to read `parsed up to / nearest words / may follow` is excellent.

## 3. Where a newcomer stumbles (ranked)

1. **Platform limits are buried** (README:164, getting-started.md:44). "Linux x86_64 (elsewhere, … your own GF 3.12)" sits in the last paragraph. A Mac user finds out after installing. *Fix:* put a "Runs on" line near the top that names macOS and Windows plainly, with a link to building GF.
2. **No "why" before the "how"** (README:3–6). *Fix:* add one sentence of pain first, e.g. "Specs drift from tests, and Claude guesses what you meant. shopfloor makes every requirement mean one thing and become a test."
3. **The plugin.json description reads like internal notes.** It says "shopsystem harness", "capability files" and "GF", and the keyword "ears" is never explained. This is the marketplace blurb people actually see. *Fix:* "Turn plain-English requirements into checked, testable Gherkin scenarios, then let Claude build them in reviewed batches."
4. **`/tutorial` is hidden.** The best on-ramp (a guided, checked walkthrough) appears only in a table row on docs/index.md:126. *Fix:* make "type `/tutorial`" the README's second call to action, right after install.
5. **The skill descriptions leak internals** (skills/*/SKILL.md). "`language: codified-2`, the controlled language 4", "`<shop>/backlog/`" and "an integrate round" can show up when a user lists skills. *Fix:* start each description with the user's own phrasing ("when you describe a feature you want…") and move the triggers on internal state after it.
6. **A heading doesn't match its example** (troubleshooting.md:48). The heading says "the verb run takes as its object …", but the example and its output are about *show*. A newcomer searching their own error text gets confused. *Fix:* make the two match.
7. **The README's middle sections lean on DDD** (README:100–121, "Ports and adapters", "Three kinds of decisions"). For someone who has never heard of hexagonal architecture, that's a wall. *Fix:* move both sections to concepts.md and leave one link.
8. **Every message you send is recorded and nobody says so up front** (hooks.json, UserPromptSubmit `quote`; getting-started.md:255). People will ask what gets stored. *Fix:* add a short "What the plugin keeps" note in the README: quotes go under `.shop/quotes/` in your repo and nothing leaves the machine.

The command walls in getting-started (step 4's ten `shop spec` calls) and the grammar install are already covered by b1086/b1089/b1100 and b1085, so I won't repeat them.

## 4. Jargon, in plainer words

| Term | Say instead |
|---|---|
| bounded context | a part of your product with its own code and spec (often one repo) |
| controlled language | strict plain English: only words and sentence shapes it knows |
| shop | the repos of one product, kept together |
| item / batch | a backlog card / a set of cards built together into one PR |
| ready (an item) | checked and queued to build |
| upstream | another part of your product you depend on |
| GF / RGL | the grammar engine (Grammatical Framework) and its language library |
| plays (`spec plays`) | links the product's user ("the writer") to the code's actor ("the person") |

## 5. The one change before launch

Rewrite the first screen of the README: one sentence of pain, then the refusal-and-clash demo, then the install commands with "Linux today, macOS via your own GF build" and "then type `/tutorial`." The demos are the pitch, and right now they sit under a definition, with install 150 lines down.
