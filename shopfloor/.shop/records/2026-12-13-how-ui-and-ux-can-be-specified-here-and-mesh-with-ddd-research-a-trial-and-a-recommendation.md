---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-how-ui-and-ux-can-be-specified-here-and-mesh-with-ddd-research-a-trial-and-a-recommendation
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# How UI and UX can be specified here and mesh with DDD: research, a trial and a recommendation

Research for i1592, asked for in quote-297: how UI and UX can be specified so that it fits this system and meshes with
DDD. It ends in a recommendation and three decisions for the person; nothing is built. Two agents read the outside
sources; their reports, with a link for each claim, are beside this record (`methods.md`, `ddd.md`), as is the trial
(`trial/`). It replaces the proposal of earlier today where they differ, as said below.

## Recommendation

**State each fact about an interface in the layer that owns it, and check the layers against each other.** No new
sentence forms in the language, and no new bounded context.

| What is stated | Where it lives | In whose words | Checked by |
|---|---|---|---|
| Why someone comes: the job | the product, as today | the product's | `spec check`, as today |
| What they set out to do: a **task** | the product, under its job | the product's | every task uses operations that exist; a stand-in's review |
| What can be asked, known and refused | the bounded context's requirement lines | the domain's | scenarios, as today |
| What a **place** (a screen or page) is for, shows, offers, leads to and says in each state | an interface contract beside `cli.toml`, for example `web.toml` | the interface's | against the model and the product; then in a browser |
| Arrangement: before, beside, in view at a width | the same contract, a few entries a place | the interface's | a browser, by position |
| Look and standing quality (contrast, no overflow, every link opens) | once for the product | design tokens and fixed rules | a browser, on every place |
| Whether it is understood | no statement proves it | | a person; a stand-in finds problems only |

A place entry, from the trial:

```toml
[places.notes]
job = "find-notes"
purpose = "where the writer finds every note kept"
reads = ["notes.list"]
shows = ["note.title", "note.tag", "note.status"]
offers = ["notes.add", "notes.remove"]
states.empty = "says no note is kept yet, and offers adding one"
arrange = ["note.title before note.tag", "notes.add in view at 320"]
```

## How it meshes with DDD

- **An interface is an adapter.** Evans keeps the domain free of the user interface and Cockburn calls a GUI an adapter.
  Decision 0098 already says so of the command line, and `cli.toml` is already a contract checked both ways against the
  model. An interface contract is the same thing for a screen.
- **The interface speaks the domain's language, never the reverse.** A place shows `note.title` and offers `notes.add`:
  names the model holds. No requirement line says page, link or button.
- **What is asked and answered is domain; how it is shown is not.** "The items that brought a requirement" is a fact the
  context can be asked for by any interface. That it is a link, and stands second, is the web's.
- **A journey across bounded contexts is the product's.** A task names operations of several contexts; each context
  keeps its own lines. The product already owns jobs and the domain map, so a journey has an owner without an
  "experience" context, for which the agent found no authority.
- **A usability finding may change the domain.** If people do not understand a word or an act, the model may be wrong
  and not only the screen. Such a finding must be able to open a requirement item, not only an interface one.
- **A word can be both.** In a publishing product a page its users write is a domain object. The test: do users create
  or name it, and does a rule mention it?

## What our own pages show

The `pages` capability breaks this rule. It put `page`, `link`, `link back`, `search box`, `unbuilt mark` and `front
page` into the specification's domain model, and 43 of its 47 live requirements use an interface word in what is
returned (counted by a word match). Universal conditions U21 and U22, moved today, say page and link too.

Fourteen of its lines, reworded without the interface word, all parse in today's grammar. For example "return a link for
the capability" becomes "return the capability". Parsing is not the whole test: one of them, r5, then says something
false. "A name of nothing is no link" is truly about the interface, since the page still shows the name. So most lines
split into a domain fact and a way of showing it, and a few belong wholly to the contract. I did not sort all 47.

## The trial

A throwaway script of 57 lines read two contracts, for the notes example and for our pages, against the domain model,
the requirement lines and the product. It is evidence that the checks are possible, not that they are finished.

- **Seeded faults:** an operation that does not exist, a shown attribute with no source and a place nobody reaches were
  all reported.
- **Real gaps, not looked for:** the notes example refuses removing a removed note (notes r5) while its model declares
  no refusal of that operation; and this shop declares no product, so our own tasks have no job to stand under.
- **Noise:** two reports were wrong, from names I wrote differently and from a crude match of verbs. "Empty" was asked of
  a place that is never empty, so a place must be able to say a state does not apply.
- **Not tried:** the browser half (arrangement, states, quality), an agent building from a contract, and a journey over
  two bounded contexts.

## What the outside reading changes

- **Specify to check, not to generate.** Tools that generated interfaces from models gave worse ones than people built.
- **Stand-ins lean towards success.** In one small study GPT-4 finished every task where people finished 88%, and met
  0.6 failures a run against their 7.5. So the 4 of 5 and 4 of 6 of our own third round do not show that the pages are
  usable; the failures they found are the useful part.
- **No source tests which form of UI specification serves an AI builder best.** The table above is a judgement from
  parts that each have some support. Arrangement has the least.

Left out on purpose: task trees, statecharts for every screen, wireframes as the norm, pixel positions, an event
timeline, and scores of a persona's opinion.

## What changes from the earlier proposal

The Look part of an item gives way to the interface contract: a Look note ends with its item, while a contract says what
holds now and can be checked after every later change. An item then carries changes to the contract as it carries lines.
Tasks under jobs, the standing browser checks and no words for layout in the language all stand.

## Decisions for the person

1. **Is a task the product's or one interface's?** Recommended: the product's, with no mention of a screen. The route
   through places, and in how many steps, is the interface's.
2. **What stops a batch?** Recommended: the checks a machine makes stop it. A stand-in's review does not: each task it
   fails becomes an item.
3. **Do our own pages move to this?** Recommended: yes, as the proving case after the first slice. It retires and
   replaces most of the 47 lines and takes the interface words out of the domain model. The cheaper choice is to hold
   only new work to the rule, which leaves the plugin's own example breaking it.

## The order I would build it in

1. The interface contract (places, what they show, offer and lead to, and their states), checked against the model, on
   the notes example.
2. Tasks under jobs, and this shop's product declared (b867 is shaped for that).
3. The browser half: the standing checks on every place, then arrangement and states.
4. Our pages moved over, and the skill `reviewing-an-interface` reading its tasks from the product.
