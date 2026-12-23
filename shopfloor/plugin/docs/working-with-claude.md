# Working with the session

This page is for the person who works through a Claude Code session: you type what you want in your own words, and
Claude does the rest. It covers what to type, what Claude replies, what changes, and the few things you're asked to do.
You don't need to run the plugin's tools: the session works out what to run, and [the tour of the
internals](internals-tour.md) shows the commands.

## What you type, and what follows

| you type | the skill that takes it | you're asked to |
|---|---|---|
| "Set up this repository for the plugin." | [shaping-items](../skills/shaping-items/SKILL.md) | give the context's id, and a GitHub repository |
| "I have an idea, I'm not sure what I want yet." | [brainstorming](../skills/brainstorming/SKILL.md), then [shaping-items](../skills/shaping-items/SKILL.md) | answer one question at a time |
| "I want an app that keeps my notes." | [shaping-items](../skills/shaping-items/SKILL.md), then [building-a-batch](../skills/building-a-batch/SKILL.md) | answer a question or two, merge the pull request |
| "I'd like `shop work show` to print the status too." | [shaping-items](../skills/shaping-items/SKILL.md), then [building-a-batch](../skills/building-a-batch/SKILL.md) | merge the pull request |
| "It's for a writer, who wants to note a thought down and find it later." | [shaping-items](../skills/shaping-items/SKILL.md) ([your product and its jobs](#your-product-and-its-jobs)) | tell it who it's for and what they want done |
| "Build what's ready." | [building-a-batch](../skills/building-a-batch/SKILL.md) | merge the pull request |
| "Check your requests." | [taking-in-a-request](../skills/taking-in-a-request/SKILL.md) | accept a request |
| "Ask the payments context for refunds." | [raising-a-request](../skills/raising-a-request/SKILL.md) | read the proposed lines |
| "From now on, merge when the checks pass." | [writing-a-directive](../skills/writing-a-directive/SKILL.md) | nothing ([directives](#directives)) |
| "I'm going to restart." | [handing-off](../skills/handing-off/SKILL.md) | restart once it says so |
| "Review my directives." | [reviewing-directives](../skills/reviewing-directives/SKILL.md) | say which to promote, keep or drop |
| "What did that batch cost?" | [analyzing-a-batch](../skills/analyzing-a-batch/SKILL.md) | nothing |

A skill is the set of instructions Claude follows for one kind of work. The links show exactly what Claude is told.

Take the fourth row. You tell Claude you'd like `shop work show` to print an item's status. Claude makes an item (a
piece of work in the backlog) and writes what you asked for as a requirement line, one sentence the plugin can parse:

```requirement
When the person shows an item, the backlog service shall return the status of the item.
```

Claude checks the line, readies the item and builds it in a batch. The next thing you see is a pull request,
reviewed and ready to merge. [The tour of the internals](internals-tour.md) follows this exact feature underneath,
with every command the session runs.

## Each skill, in plain words

**Brainstorming.** You bring an idea, or a problem and no idea yet. Claude reads what the project already says, then
asks what you want and why, one question a message, and plays back each part as it understands it, your words apart
from its own proposals. This is refinement: it ends when someone who never saw your conversation could write the
item's requirement lines from the item and the spec alone. Then it marks the item refined (`shop work refine`), says
what it's about to shape and shapes it, with no document for you to approve. Type "just go ahead" at any point and it stops asking, tells you the calls it
makes and shapes. If you only want to think, tell it so: it keeps the open question as an idea in the backlog and builds
nothing. If you've already typed everything, there's no conversation at all.

**Shaping items.** You describe behaviour you want. Once the item is refined, shaping only translates it into
requirement lines, adding nothing of its own, and checks them against the readiness bar: every line parses to one
meaning, the logic check finds no clash, and the lines generate scenarios. Then it readies the item. If shaping finds
something only you can answer, it never guesses: it sends the item back to refinement with the question on it
(`shop work send-back`), and Claude asks you; with your answer the item is refined and shaped again. If you're
mid-[brainstorm](../skills/brainstorming/SKILL.md), that conversation ends here, in items with lines, not a long
design document.

**Building a batch.** A batch builds several ready items together, like a sprint, on one branch. Claude hands the
batch to one fresh agent, the driver, which builds each item in parallel and opens one pull request. The pull
request is reviewed and fixed before you see it. You read it and merge it; Claude then marks the items delivered,
measures the batch and starts the next one if anything else is ready.

**Taking in a request.** Another context (another team's repository, or the product) asks this one for something,
on a GitHub issue. Claude offers what it already has, then judges each line the asker proposes: accept it into a
capability, refuse it with a reason, or propose a better wording. Claude never accepts a request on its own. When
the lines are settled it tells you, and the request waits for your word.

**Raising a request.** It's the other way round: you want something of another context. Claude opens a request on
that context's repository in your words, waits for its offer, then writes lines in *its* vocabulary, not ours. It
shows you each line beside your English, with what it means. The lines are yours to change.

**Writing a directive.** You set a standing direction in your own words: "from now on ...", "until I say otherwise
...", "I'm going offline, keep ...". Claude keeps it as a directive, your words exactly as you typed them, and
tells you so in one line with its id. Every session that starts afterwards follows it. A request for this turn alone
is just done, and a piece of work you want built goes into the backlog as an idea, not a directive.

**Reviewing directives.** Type "Review my directives" and Claude lists the live ones, groups those that say the same
or that a later one replaced, and proposes for each to make it a backlog item or a lasting rule, keep it, or drop it.
Nothing changes until you say which.

**Handing off.** Say you will restart, or ask for a handoff, and Claude writes what the next session cannot read
anywhere else: what it was doing, what you settled in conversation, its next step and what it asked you. `shop work
handoff` keeps that with what is in flight, and Claude tells you to restart. The next session starts from it, tells you
so, and once it has acted on it takes it up with `shop work handoff --taken`, so later sessions are not shown it again.
Nothing is kept in Claude Code's memory.

**Analyzing a batch.** After a batch closes, Claude reads its measurement (wall time, tokens and cost by role,
review findings, defects) and compares it with the batch before. It writes a short report with at most three things
to try, each with the figure that would show it worked. You don't need to do anything with it.

## What Claude won't ask you

**To approve the lines.** The readiness bar is the check, and it's stricter than a skim: a line that could mean two
things, or that clashes with another line, is refused before anyone builds it. Claude tells you afterwards which
items are ready and what their lines say. You can read them in the item's file (`.shop/backlog/b<n>.md`) and again in
the pull request, and change them there.

**To start a batch.** What is built is yours to say: give a ready item the go-ahead ("go ahead with i3"), and with
no batch building or in review Claude starts one. `shop work batch start` leaves out and names each ready item with none. Nothing waits on you between the start of a batch and its reviewed pull request.

What it will ask: to merge a pull request, to accept a request, and to upgrade the repository when the plugin is
newer (see below). Those are yours.

## Your product and its jobs

A bounded context is built for a product: the people it serves and the jobs they want done. You tell Claude that in your
own words, once, and whenever it changes. Claude keeps it in the shop's product file, `.shop/product/product.toml`, and
from then on can tell you which requirements do each job.

This section follows one such conversation, on the notes tool that
[`docs/examples/notes-cli/`](examples/notes-cli/README.md) keeps: what you type, what Claude replies and what changes.
Claude words its replies afresh each time; what they report here is what a real run gave. The example folder is where
the conversation **ends**. The tour of the internals has
[every command of it](internals-tour.md#the-product-walk-from-what-you-type-to-each-jobs-trace), and how to replay it
from its start.

### Who it's for and what they want done

**You type:**

> The notes tool is for a writer. When a thought comes up, they want to note it down so they can find it later.
> When they sit down to write, they want to see every note they kept. And they clear out the notes they're done with.

**Claude replies:**

> I've declared the product `example.org/notes`, "Keep a writer's passing thoughts at hand", with one actor, the
> writer, and three jobs: keeping notes, finding them and clearing them out. Finding and clearing make no sense before
> notes are kept, so both need `keep-notes`. All three are assigned to this bounded context, where the model already
> calls the writer "the person".

**What changes:** the product file. Each thing the writer wants done is a **job**, its statement in the one form
`When <situation>, <actor> wants <motivation>, so they can <outcome>.`:

```toml
[jobs."keep-notes"]
actors = ["the writer"]
statement = "When a thought comes up, the writer wants to note it down, so they can find it later."
needs = []

[jobs."find-notes"]
actors = ["the writer"]
statement = "When the writer sits down to write, the writer wants to see every note they kept, so they can pick one up."
needs = ["keep-notes"]
```

Beside the jobs, the file holds the product's domain map: one core subdomain, `note-keeping`, that serves the three
jobs; this bounded context, which addresses it and has each job assigned to it; and the writer mapped to the person.
Each declaration is one commit of the file. If what you typed leaves a gap (a job's situation, say, or who does it),
Claude asks before it declares the job.

A few things to know about the product file:

- **The ids have fixed forms.** The product's id is a dotted domain and a path (`example.org/notes`); a
  job's and a subdomain's are lower-case words joined by hyphens (`keep-notes`, `note-keeping`); a bounded
  context's is `bounded-context/<domain>/<path>`, exactly as the repository was set up with it. Any other form is
  refused.
- **Who plays an actor waits for the first batch.** The writer can be mapped to the person because the notes context's
  domain model already has "the person". In a new context the actor arrives with the first batch, so the mapping waits
  until that batch is merged; until then it is refused, saying the model holds no such actor.
- **Nothing is edited by hand.** If a declaration is wrong, tell Claude: it takes the declaration back and makes it
  again. Taking one back is refused while something still refers to it, naming all of it at once. A job that moves to
  another bounded context is no wrong declaration: Claude moves it, and the earlier assignment is kept.

### What nothing does yet

**You type:**

> Does anything do those jobs yet?

**Claude replies:**

> Not yet. The check finds no violations and ten warnings: none of the three jobs is served by a requirement, the
> notes capability serves no job, no job reaches the subdomain it belongs to, and the writer triggers no line of any
> of them.

**What changes:** nothing; Claude only looked. The warnings aren't errors: they say what is still to do, and they all
go once each job has the requirements that do it.

### Each requirement to the job it does

**You type:**

> Then match what's there to those jobs. And a note that's already removed can't be removed again.

**Claude replies:**

> I've made one item of it, b1 "The notes serve the writer's jobs". Adding a note and refusing one without a title
> both do `keep-notes`, listing does `find-notes`, removing does `clear-notes`. Your new rule is a fifth requirement,
> which does `clear-notes` too.

**What changes:** the item, `.shop/backlog/b1.md`. It holds the job of each requirement (r1 to r5) and the new line, r5:

<!-- docs: context docs/examples/notes-cli -->
```requirement
If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
```

A job the product doesn't hold is refused, so a typo in a job's id can't slip through. Adding behaviour isn't
required: an item that only says which job each requirement does, with no new line, is ready to build too.

### The trace, before anything is built

**You type:**

> What will clearing notes rest on?

**Claude replies:**

> Four requirements. Two do the job itself: removing a note sets its status to `removed` (r4), and a removed note
> can't be removed again (r5, the new one). Two come with `keep-notes`, which it needs: adding a note keeps it under
> its tag (r1), and a note without a title is refused (r2). With b1 applied, the check has no warnings left.

**What changes:** nothing yet. The jobs of the requirements are on the item and not in `spec/`, so until b1 is built nothing
in the spec itself serves the job. Claude reads the trace and runs the check on a copy with the item applied. Ten
warnings went down to none: every job is served, every actor's job is triggered by a line, and the capability does a
job.

A job's **trace** holds the lines of the requirements that serve it, then those of each job it needs, each with why it's
there.

### The outcome: each job traced to its requirements

**Claude tells you:**

> b1 "The notes serve the writer's jobs" is ready, so I've started batch-1 with it. I'll tell you when its pull
> request is reviewed.

**You do:** read the pull request and merge it, as for any other item.

**What changes:** the capability file, in the pull request. The batch writes each requirement's job as its `serves:`
line, and r5 under a heading of its own, with its scenario in `features/notes.feature`:

<!-- docs: context docs/examples/notes-cli -->
```markdown
### [r4] Removing a note sets its status to removed
When the person removes a note, the notes service shall set the status of the note to `removed`.
serves: clear-notes

### [r5] A removed note is not removed again
If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
serves: clear-notes
```

Once it's merged, the answers come from the spec as it stands:

**You type:**

> What does finding notes rest on?

**Claude replies:**

> Three requirements. Listing the notes returns every note (r3) does the job itself; r1 and r2 come with `keep-notes`,
> which it needs.

The trace is never written down: it is derived from the `serves:` lines and the jobs' needs each time, so it can't
drift from the spec. When a line changes or a requirement's job does, the next trace says so.
[Concepts](concepts.md#product-job-and-trace) has the product's words, and
[the commands](reference/commands.md#shop-spec-product) every option Claude has.

## What you see when a session starts

Hooks run as a session starts. Each prints nothing when there's nothing to say; these are the ones you'll notice.

**A pending upgrade.** You see this only when the repository is behind the plugin:

```text
This repository is on plugin version 0.37.0 and the plugin is on 0.38.0. Offer the person the upgrade from 0.37.0 to 0.38.0, which applies:
  0.38.0 "the domain contract": scaffold the domain model, the vocabulary and the CLI contract from the glossary, the relations and the commands the lines run, import the request pack, and name by file and id each line a session rewords in the request's words
Run `migrate upgrade` (python3 .../scripts/migrate upgrade) only on the person's yes.
```

Claude offers the upgrade and runs it only when you type yes. [Upgrading](upgrading.md) walks through it.

**The names table.** Every item and batch with its name, so Claude says `b7 "Close the generator gaps in
spec_steps"`, never a bare `b7`:

```text
The names of this repository's items and batches: tell the person each by its name beside its id (b3 "Fix the parser"), never by its id alone.
| id | name | status |
|---|---|---|
| b1 | Requests between repositories over GitHub issues | withdrawn |
| b2 | Request lines into an upstream in the downstream's own terms | idea |
...
```

**Your live directives.** Their words, and how many are live, for Claude to tell you in its first reply; see
[directives](#directives).

**Requests waiting on the other side.** One line for each, and a note telling Claude to watch for the answer:

```text
q15 awaiting-upstream: Refunds for a cancelled order (https://github.com/ex/payments/issues/7)
A request waits on the other side: start `work watch --forward` with the Monitor tool, and run `work sync` when it wakes.
```

Claude then watches the issue and picks the conversation up as soon as the other side posts.

## Directives

A directive is a short-term direction you give a session, meant to hold beyond the turn you said it in: how to work,
what to do while you're away, what to leave alone for now. Claude keeps it in the repository, under
`.shop/directives/`, with your words kept as a quote, and never in Claude Code's memory. Every session that starts while
it is live is shown it and follows it, and passes it on to every agent it starts.

**Words that make one.** "From now on ...", "for this week ...", "until I say otherwise ...", "I'm going offline,
keep ...". Claude writes it with your exact words ([writing-a-directive](../skills/writing-a-directive/SKILL.md)) and
tells you in one line:

> Kept as directive-4: "From now on, merge when the checks pass." Every session will follow it until it is reviewed.

What isn't one: a request for this turn alone ("run the tests") is just done, and a piece of work you want built ("the
report should print the date too") becomes an idea in the backlog.

**Seeing them.** Ask "What are my directives?" and Claude lists the live ones, each with its id, date, age and your
words.

**The count at session start.** When any directive is live, a session starts with their words and a line such as
`3 directives are live: tell the person this number in your first reply.`, so Claude's first reply tells you how many
are live. When more than ten are live, or one is older than 7 days, it also offers you a review, once a day at most. An
answer in a conversation with the shop offers it only when your message asks about your directives.

**Tidying them.** Type "Review my directives" ([reviewing-directives](../skills/reviewing-directives/SKILL.md)). Claude
proposes for each to promote it (to a backlog item, a design-decision or `CLAUDE.md`), keep it live, or drop it with a
reason, and acts only on your word. A promoted or dropped directive is no longer shown to sessions.

## Why your words are kept

When an item rests on something you typed, Claude keeps your exact words as a quote: a small file under
`.shop/quotes/` with your message and the turns around it, committed with everything else. Months later, anyone can
see why an item exists, in your words rather than a summary of them.

**You type:**

> I'm going offline. Please take care of pull requests and getting to 4.0.
>
> Once 4.0 is done, take a new backlog item to make some nice user documentation for the plugin and then get to work
> on the backlog item. I trust you to make some delightful docs.

**What changes:** `.shop/quotes/20.md`, which keeps the words the item rests on and the conversation they came from,
with its date. That's the quote these docs were written from. Ask "why does this item exist?" and Claude shows you the
quote; [the tour of the internals](internals-tour.md#a-quote-read-back) shows it read back.

## The agents

- [`batch-implementer`](../agents/batch-implementer.md) builds one task of a batch, one item, in its own worktree;
  a batch's driver dispatches it, and you don't start it yourself.
- [`question-settler`](../agents/question-settler.md) settles a question a task of a batch, or the correction of a
  review finding, stopped on, correcting the item where the answer changes it; a batch's run dispatches it, and you don't start it yourself.
- [`item-shaper`](../agents/item-shaper.md) shapes one item of a wave, its lines and its readiness, while others
  shape the wave's other items; the shaping workflow dispatches it, and you don't start it yourself.
- [`transaction-designer`](../agents/transaction-designer.md) makes the design call for a transaction your bounded
  context received and keeps it as a design-decision; a context's run dispatches it, and you don't start it yourself.
- [`transaction-shaper`](../agents/transaction-shaper.md) writes, shapes and readies the items that serve that
  transaction, from the design-decision; a context's run dispatches it, and you don't start it yourself.
- [`slice-designer`](../agents/slice-designer.md) decides what a slice's entry use case does when you leave the slice
  run delegated, and keeps that call as a design-decision; a slice run dispatches it, and you don't start it yourself.
- [`shop-agent`](../agents/shop-agent.md) answers a message you write in a conversation with the shop, acting on the
  shop as it asks, or shapes the items the message is about; `work converse` dispatches it for messaging, and you don't start it yourself.
- [`shop-conversant`](../agents/shop-conversant.md) answers such a message on a route that reads the shop or keeps
  your words, editing no file and running only the shop commands its route permits; `work converse` dispatches it, and
  you don't start it yourself.
- [`message-router`](../agents/message-router.md) names the route such a message takes, as a question about the shop's
  state or an idea to keep, where no rule settles it; `work converse` dispatches it, and you don't start it yourself.
- [`item-picker`](../agents/item-picker.md) names the items such a message asks to be built, or asks you which, changing
  nothing; `work converse` dispatches it, and you don't start it yourself.
- [`pr-reviewer`](../agents/pr-reviewer.md) reviews a batch's pull request once, adversarially, and fresh each time;
  what it finds is fixed before the pull request reaches you.
- [`architecture-reviewer`](../agents/architecture-reviewer.md) checks the code's shape against the repository's
  `CLAUDE.md`, and runs only when you ask for one.
- [`trial-runner`](../agents/trial-runner.md) runs one trial of a plugin command on a real repository or a fixture
  and records what it measured.
- [`interface-persona`](../agents/interface-persona.md) stands in for one person using an interface and does that
  person's tasks with a browser alone; a persona round dispatches it, and you don't start it yourself.

## Redirecting, or telling it to stop

You can redirect Claude any time: type it in plain words. Inside a batch there's a better channel too. When a task,
or the correction of a review finding, can't go on without an answer, another agent tries to settle the question first,
and the work carries on with its answer.
When the answer is yours to give, or something outside the item must change first, the item is parked with the question
and leaves the batch as `needs-input`; the rest of the batch carries on. Parked items have a heading of their own in
the backlog, each with its question.

**Claude tells you:**

> b7 "Close the generator gaps in spec_steps" is parked with a question: its lines fail the suite as applied, before
> any code. How are the gloss and r20 reworded?

**You type:**

> Reword the gloss as one sentence and give g20 its own trigger; retire readiness#r12; yes, change the three asserts.

**What changes:** the item goes back to `shaped`, the question and your answer kept on it, and it's shaped and readied
again. [The tour of the internals](internals-tour.md#when-an-item-is-parked) shows the same item underneath.

To stop work you don't want, tell Claude: Claude withdraws an item or abandons a batch. [Recipes](recipes.md) has the
steps.

Next: [the tour of the internals](internals-tour.md) · [recipes](recipes.md) · [concepts](concepts.md)
