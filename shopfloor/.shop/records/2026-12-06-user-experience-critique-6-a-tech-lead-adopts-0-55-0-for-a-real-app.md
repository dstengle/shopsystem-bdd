---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-user-experience-critique-6-a-tech-lead-adopts-0-55-0-for-a-real-app
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# User experience critique 6: a tech lead adopts 0.55.0 for a real app

# User experience critique 6: a tech lead adopts 0.55.0 for a real app

## Who I am

I'm Sam, tech lead of a five-person product team. We'd use shopfloor on a real app with a real CI and a protected
`main`, not on a solo toy. I like tools that do the boring part for me. I lose patience with ceremony that doesn't pay
for itself. Critiques 1 to 5 covered the front door, the platform story, the session-start flood, launch consistency,
exit codes, the directive introduction and the first title display. I won't go over those again. This critique covers
what changed in 0.54.0 and 0.55.0, and the question critiques 1 to 5 never asked: what happens when more than one
person uses it?

## What I tried

- I read the README, the docs index, the new glossary, the tutorial, upgrading's 0.53, 0.54 and 0.55 sections, the
  CHANGELOG's 0.53.0 to 0.55.0 sections, Working with the session's new "Directives" section, and the
  `writing-a-directive` and `reviewing-directives` skills.
- In a scratch folder I walked the tutorial by hand with the installed 0.55.0 `scripts/shop`. I went from `migrate
  init` through step 6 (`work ready b1`), then `work batch start` and one `work batch advance`. The remote was a
  GitHub URL that doesn't exist, so I could watch what happens when pushes fail.
- I skipped the shared vocabulary entry on purpose, to see the new refusal (b1143). Then I added it with `work line
  --shared` (b398) and added it a second time.
- I wrote four directives from a stand-in transcript ("from now on…", "for this week…", "you can merge when…",
  "until I say otherwise…"). Then I ran the SessionStart directives hook and read the files they made.
- I fed the MessageDisplay hook plain messages, a message with a command in a code block, and a message over this
  repository's real backlog (items, a batch, a request, a requirement).
- I simulated two teammates. I made a bare repository and two clones, and each clone noted one idea with `work idea`.

## What worked

- **Speed.** Every command answered in under half a second. `work ready b1`, with the grammar and logic checks,
  took 0.44 s. For a tool that runs a parser and a logic check on every line, that feels instant.
- **The shared vocabulary on the item (b398) is the fix I'd have asked for.** The person's entry now travels with
  b1. `spec check` stayed at 0 violations from step 3 through `work ready`, so critique 5's violation partway through
  the tutorial is gone. Adding the entry twice is refused.
- **The missing-actor refusal finally points at the cause (b1143).** `refused: the subject's word person is no
  term's: declare it … an actor's as - **the person** (proper noun) → actor the person.` That's the line I'd need.
- **Expected warnings say so (b1170).** Each warning group on a fresh context now has a `remedy:` line, and the
  tutorial says plainly "None of them is a problem."
- **Titles beside ids are restrained now (b1169, b17).** A title shows on the first mention only and is cut at 60
  characters. A batch shows `(3 items: b111, b171, b1174)` instead of three titles, and a request shows its short
  title. On the real backlog, a five-id status line stayed readable.
- **The directive skills are well judged.** `writing-a-directive` keeps the words verbatim and says so in one line.
  It also has a sensible "ask once if unclear" rule. The review proposes everything and acts only on the person's
  word. The Working with the session section is short and clear.

## Problems, ranked

### 1. High: two people in one repository collide on their first day

**Where:** item ids (`work idea`), the push after every command (`docs/reference/commands.md`, "Commits"), and
directives (`.shop/directives/`). No page has the word "team". `docs/` speaks of "the person" throughout.

**What I saw:** two clones of one repository each ran `shop work idea`. Both got **b2**. The second push printed
`not pushed: origin: To /tmp/.../bare.git`, and the next `git pull` stopped at
`CONFLICT (add/add): Merge conflict in .shop/backlog/b2.md`. Every `shop work` and product command commits and pushes
the current branch, so on a protected `main` (every team I've run has one) each bookkeeping command ends in "not
pushed". Nothing says whether that's fine. Directives record no author. My "until I say otherwise, use British
spelling" was committed and would be shown to every teammate's session as "the person's live directives". A teammate's
review could drop it without asking me.

**Why it matters:** this is the first thing a team hits, and it hits on day one, not in month three. A merge
conflict in a file the docs say never to edit by hand leaves people stuck with no way forward.

**Fix:** before taking an id, `work idea` (and anything else that allocates an id: requests, directives, quotes)
fetches and takes the next free id from the remote branch too, or retries with the next id when the push is rejected.
Add a short "Working as a team" section to Working with the session. It should cover whose directives are shown
(record the git author on each directive and show it), and what to do about a protected `main`: either a setting
that sends bookkeeping commits to a branch of their own, or a plain statement that `main` must accept those pushes.

### 2. High: titles are written into code, so a command copied from the session doesn't run

**Where:** `scripts/conversation_display.py`, the MessageDisplay hook (b870, b1169).

**What I saw:** the session showed

```
python3 "$SHOP/scripts/shop" work ready b1 "A command-line notes tool"
```

inside a fenced block, and `` `shop work shape b1 "A command-line notes tool" --note x` `` inline. The display hook
added the titles. The transcript and Claude both still see the clean command, but I see the one with the title. When I
paste it, I get `shop work: error: unrecognized arguments: A command-line notes tool`, `outcome: refused`, and an
exit of 0.

**Why it matters:** "here's the command if you want to run it yourself" is exactly when a tech lead reads closely.
A display hook that changes text people copy breaks trust in everything else it shows.

**Fix:** leave every id inside inline code or a fenced block as written. Add a scenario with a command in each.

### 3. Medium: a failed push hides git's reason, and a batch opens against a remote it can't reach

**Where:** the `not pushed:` line (`docs/troubleshooting.md` "not pushed"), and `work batch start`.

**What I saw:** in the team case above, the reason given was `To /tmp/.../bare.git`. That's git's first stderr line,
not the `! [rejected] main -> main (fetch first)` that explains it. With an origin that doesn't exist,
`work batch start` printed `not pushed: origin: remote: Repository not found.` and then opened batch-1 anyway, and
`work batch advance` went on to the build step. Troubleshooting says to fix "network, credentials, a renamed
repository". A rejected push from a teammate's commit, or a protected branch, isn't on that list.

**Why it matters:** the batch would build the whole item, at agent cost, and fail only when it tries to open the pull
request.

**Fix:** print the line of git's output that says why the push was rejected (`rejected`, `denied`, `not found`), and
name "pull first" when the push was rejected because the remote has newer commits. Have `work batch start` refuse when the remote can't be reached, as it already
refuses when there's no remote.

### 4. Medium: no way to run the checks in CI is written down

**Where:** README, Getting started, Recipes. `grep -i "github actions\|in CI"` over `docs/` finds only the 0.53
upgrade warning. b1166, the plain exit flag critique 5 asked for, is still an idea two releases later.

**Why it matters:** on a real app, `spec check`, `features generate --check` and the scenarios must run on every
pull request, including ones nobody opened through Claude. On a CI runner the plugin isn't installed. It lives in
`~/.claude/plugins/cache`. Nothing says how a runner should get `scripts/shop` at the version pinned in
`.shop/plugin-version`, install GF, and gate on the outcome.

**Fix:** add a recipe, "Run the checks in CI", with a copyable GitHub Actions job. It fetches dstengle/shopfloor at
the tag in `.shop/plugin-version`, runs `shop tools install`, then runs `spec check` and the scenarios, gated on the
outcome. When b1166 lands, the job uses its flag.

### 5. Medium: the glossary has 8 words, and the tutorial uses about 20 more before step 6

**Where:** `docs/glossary.md` (b1111). It lacks **directive** and **outcome**, which critique 5 asked for. It also
lacks job, actor, subdomain (and "core"), capability, module, narrator, pack, lifecycle, frame, scenario, quote,
design-decision, record, and "retired", which now means two things (see 7).

**Why it matters:** "subdomain note-keeping --type core", "the one pack you asked for", "narrator" and "lifecycle"
all come before the first line is written. A glossary that covers the words a newcomer can guess (item, batch) and not
the ones they can't hasn't done its job yet.

**Fix:** add an entry for each word above, one line each, in the order the tutorial uses them. Add a docs test that
every bold term in tutorial steps 0 to 6 has a glossary entry.

### 6. Low: the user docs still describe a batch driver agent

**Where:** `docs/tutorial.md` step 7 ("hands the batch brief to one fresh agent, the batch's driver", "The driver
gives the task its worktree", "The driver stops here"), and `docs/working-with-claude.md` "Building a batch" ("one
fresh agent, the driver"). Since 0.52.4 a batch runs as the `workflows/batch.js` workflow, and the driver is only the
fallback (`skills/building-a-batch/SKILL.md` step 2). The brief's path is still `.shop/worktrees/batch-1-driver/`.

**Fix:** describe the workflow (a runner, an implementer per task, a fresh reviewer) and mention the driver once, as
the fallback when the Workflow tool is missing.

### 7. Low: the retired capability (0.55.0) promises "what replaced it" but nothing writes it

**Where:** CHANGELOG 0.55.0's headline says "with why and what replaced it". `shop work retire capability --help` has
no `--replaced-by`, so `replaced_by:` can only be written by hand, against the plugin's own rule. The usage line also
shows `[--design-decision DECISION]` as optional, but the command refuses without it.
`docs/reference/capability-file.md` doesn't document `status:`, `retired_by:` or `replaced_by:`. The same frontmatter
can now hold `retired: [r12]` (gone ids) and `status: retired` (a gone capability), and no page tells them apart.

**Fix:** add `--replaced-by <capability>` (repeatable), mark `--design-decision` as required in argparse, and add a
"Retiring a capability" section to the capability file reference. Add both meanings of "retired" to the glossary.

### 8. Low: the session is told to repeat titles, against the display hook's first-mention rule

**Where:** the SessionStart names table (`conversation_hook names`): "tell the person each by its name beside its id
(b3 "Fix the parser"), never by its id alone." b1169 cut the display down to the first mention. The session, though,
is still told to write the title at every mention, so the long status lines come back from the session itself.

**Fix:** change the instruction to "by its name beside its id at its first mention in a message", which matches the
hook.

### 9. Low: "for this week" never ends, and a sample directive grants merge rights

**Where:** `work directive`, and Working with the session's sample directive. "For this week, don't touch the CLI
adapter" stays live until the 7-day review offers to drop it. Nothing records the week. The doc's example directive is
"From now on, merge when the checks pass.", while tutorial step 8 says the merge "is always yours".

**Fix:** have `writing-a-directive` record an end date when the words give one ("for this week", "for today"), and
have the hook stop showing it after that date. Then either replace the merge example or say in the batch docs what a
merge directive changes.

### 10. Low: the tutorial still has a hand-edited file and an unexplained choice of pack

**Where:** `docs/tutorial.md` step 3: "No command writes these two fields, so the session writes the file,
`spec/index.md`". The person is asked to say "nothing of the base pack" without being told what a pack is or what
`base` holds.

**Fix:** let `migrate init` take `--title` and `--imports`, or add a small `shop spec index` command. In the
tutorial, keep the default imports unless there's a reason to drop one, and say what each pack adds.

### 11. Nits

- The nine `remedy:` lines of a fresh `spec check` all start "expected in a new bounded context". One summary line
  ("all 9 warnings are expected in a new context") would do. The `w_unreached_sub` remedy just restates the warning.
- Titles are cut mid-word (`…preposition word r…`, `…(verb, actio…`). Cut at the last space instead. A requirement's
  group title isn't cut at 60 (`items#r113` showed 82 characters). The batch label repeats ids just shown with their
  titles.
- A requirement id like `notes#r2` gets no title while its item is still unmerged, which is exactly when it's
  discussed most. Read the group title from the item too.
- b1143's refusal doesn't say where the entry goes. For an actor, add "on the item, with `work line <item> --shared
  --term`".
- `work line --shared` twice says "the shared vocabulary has the term the person already". It's the item that has
  it, and the word order reads oddly.

## One change before the next announcement

Make two people in one repository work on day one (problem 1). At minimum, never hand out the same item id twice.
Then add a page that says plainly what a team should expect from directives and protected branches. Everything else
here is polish. A merge conflict in `.shop/backlog/b2.md` in a team's first week is when the plugin gets uninstalled.
