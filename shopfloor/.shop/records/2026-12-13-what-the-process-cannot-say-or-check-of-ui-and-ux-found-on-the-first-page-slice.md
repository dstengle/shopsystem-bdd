---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-what-the-process-cannot-say-or-check-of-ui-and-ux-found-on-the-first-page-slice
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# What the process cannot say or check of UI and UX, found on the first page slice

The first page work put through the usual process (quote-294, quote-295), to find what it lacks for UI and UX. Two shapers wrote the lines of the first slice (i1555 the front page, i1556 a capability's page) and were asked for what they could not say. Their lists are below in their words; this part is the session's reading of them.

## What a line can say, and what it cannot

Thirteen lines were written. They say what is there: a page that holds a product's purpose, a link for each ready item, a mark on a requirement that is not built. None can say where, how prominent, how it reads, or whether a person can use it. Every line can pass while a person is still lost, which is what the personas found of the pages as they were: every one of their requirements was built.

## Four kinds of statement, by what can check them

| Statement | Example | Checked by | Has a place today |
|---|---|---|---|
| What is there | the front page links each started epic | a scenario | yes, a line |
| How it is arranged | the purpose stands before the details; the mark stands beside its requirement; the details are folded | a scenario over the page's outline | no: a page holds a set of things, with no sections, order or 'beside' |
| How it holds up when drawn | no word broken at 1280 or 420 wide; the purpose seen without scrolling; contrast, keyboard | a browser measuring the page | no: no browser in the tests, no word for a width |
| What a person can do | given only the address, find what is not built | a persona doing the task in a browser, then the person | no: only an item's note |

Look and feel beyond these (calm, trustworthy) stays a judgement, held by a design-decision and pictures compared by a reviewer.

## Gaps of the process

- Shaping: nothing asks for a sketch, an outline or a task. An item that changes a page is ready with all of that unchecked.
- Building: the implementer is not told to look at the page and has no browser.
- Review: the reviewer reads the change and never sees the page.
- After: no step returns the page to the personas and compares with the round before.
- Routes of a page (the front page is /) have no adapter contract; only the CLI has one.
- Two items of one slice, shaped together, cannot share a new word, and chose two words for one fact ('unbuilt line', 'progress').

## What is proposed, to try on the next rounds before it is made a rule

1. The persona's task is the acceptance of a slice, written before its lines: who, where they start, what they must find, when it fails.
2. An item that changes a page carries a 'look' part, each entry naming its check: outline, browser or persona.
3. The checks a browser can make are context-wide, written once for every page, not a line a page.
4. Sections, order and 'beside' in the language wait until the rounds show which are needed often.

## What i1555's shaper could not say

1. Order on the page: the newcomer's part (product, jobs) first, the owner's (capabilities, in flight) after.
   - What stopped me: "ordered by" sorts things of one kind by an attribute. `precedes` is a relation each object must declare, and a page has no parts to put in order. I did not add any.
   - Form it might take: a model object for a section of a page, with an order, so a line can say "the section of the product precedes the section of the capabilities". Checkable from the order of the HTML.

2. Grouping: which things belong together, and under what heading. r16 returns a link and two numbers, but nothing says the numbers stand beside that link.
   - What stopped me: `marks` says "beside" only for a passage or a job statement, and needs a new row for each pair.
   - Form: the same section object, or one general "beside" relation between parts of a page.

3. Prominence: the purpose is the largest text after the product's name.
   - What stopped me: no word for size, weight or rank on a page, and the scenarios read the JSON response, where nothing has a size.
   - Form: a page outline kept with the capability (a ranked list of parts), checked by a rendered-page check that compares computed font sizes.

4. Wording of a count: "8 of 8 built", never a bare list.
   - What stopped me: our rules keep printed layout and exact words out of lines. A line can require the numbers, not how they read.
   - Form: a content pattern per kind of value, kept in a presentation contract for the web pages, as spec/adapters/cli.toml is for commands.

5. Look: calm pages, plain HTML and CSS, no script.
   - What stopped me: "calm" is a judgement with no check. "No script" is checkable, but it is a technical constraint, not a behaviour.
   - Form: a design-decision of tier `check` for no script, and one of tier `judgement`, with reference screenshots a reviewer compares, for the look.

6. What a person must understand or be able to do: given only the address, learn what the product is and reach any part of it without knowing a name.
   - What stopped me: a line obliges a service to respond; no construct states a person's result. It lives only in the note's "After this slice" and "Wrong if".
   - Form: a task attached to the item or the job (persona, starting point, goal, pass condition), run by a persona agent in a browser and recorded as a verdict. This is the largest gap: all eight lines can pass while this fails.

7. Navigation: any artifact within so many clicks of the front page, and a way back to the front page from every page.
   - What stopped me: a line covers one request and its response; nothing spans several. "A link for the front page" on every page could be a line, but it is in neither item, and links are declared only for named artifacts. Reachability over a path has no construct.
   - Form: a universal condition over the links of pages, checked by a crawler.

8. The address: the front page is the server's `/`.
   - What stopped me: addresses belong to an adapter, and the only adapter contract is the CLI's. The `work open` table cannot say `/`, so this stays in the note.
   - Form: a web adapter contract listing each operation with its route.

9. Volume: how the page stays readable with many capabilities or ready items (folding, a limit, a "show all").
   - What stopped me: a line can bound a count, but not say "folded" or "still readable".
   - Form: a word for a folded section, plus a rendered check on a large example shop.

10. Reading widths, contrast, keyboard use and screen readers. The item's note does not mention them; I would want them fixed for a page like this.
   - What stopped me: no words for a viewport or an accessibility rule, and no check that renders a page.
   - Form: one context-wide rendered-page check (widths, an accessibility audit) that every page passes, not a line per page.

Process gaps met on the way:
- The phrase "opens the front page" took three tries. A verb's fixed words may not contain a kind, and `page` is one; the refusal named "batch" as the object it expected, not the cause.
- Nothing in the item form asks for a sketch or a page outline, so the builder has only the note for everything above.

## What i1556's shaper could not say

Tried and refused:
1. A count as a part of the page. 'a page that holds the number of requirements of the capability' does not parse: refused at 'of', after 'holds the number'. r16 therefore says the service returns the two numbers, not that the page holds them. Form: allow 'the number of Ks' as the object of 'holds' in a relative clause.

Not tried as lines; my judgement from the model, the vocabulary and the brief:
2. How the count reads ('6 of 8 built', never a bare list or 'unbuilt []'). r16 gives two numbers and nothing ties them into one phrase. A layout is not a line's to say. Form: a display form the page conforms to, as a comment conforms to the comment form, or sample text in a page sketch.
3. Purpose first, details after. The model's page holds things as a set; it has no parts and no order between them. A scenario could check this on the HTML. Form: an object 'page section' with a relation 'precedes', or an ordered list of sections in a page layout file that the page conforms to.
4. Details folded. There is no word for a part that is there but closed until the person opens it, nor for the act of opening it. Checkable in the HTML as a closed details element. Form: an attribute of a page section, 'disclosure: open | folded'.
5. The mark beside its requirement's line, the job's statement beside its name. 'for' says what a mark is about, not where it stands; 'marks' says beside, but only of a link and a passage. r14 would pass with every mark at the foot of the page. r17 says the statement only, not its nearness to the name. Form: a relation 'stands beside' between parts of a page, checked as the same HTML element.
6. No label broken inside a word at 1280 or 420 wide; nothing cut off at 420. There is no word for a width or a rendered view, and the HTML alone cannot show it: it needs a browser. Form: a universal condition over every page at named widths, checked by a browser measuring overflow and broken words, kept as a UI adapter contract beside cli.toml.
7. The details table not filling the first screen. Same obstacle, plus no word for the first screen. Form: a budget in that UI contract, such as 'the purpose is visible without scrolling at 1280 by 800'.
8. Prominence and look: which text is largest, how strong the mark is, calm pages. No word, and only partly measurable. Form: named style tokens and text roles in a design file pages conform to, with a screenshot review for the rest.
9. One click from the capability to any requirement. r13 gives the link, but a line covers one request and its response, not a path across pages, nor that the link lands on a page worth reaching (that is i1557). Form: a journey, a start page, a goal and a most number of clicks, checked by walking the links.
10. What the person must understand: that they can tell what is built and why the capability exists. A line obliges a service, not a person's understanding. Form: a task for a persona with its expected answer and a 'wrong if', kept on the item and run as an evaluation after the build.

Process gap: 'Look, not said by any line' lives only in the item's note. Nothing in work ready asked for it or tied it to a check, so the item is ready with those points unchecked. Form: a 'look' section of an item, each entry naming its check (HTML, browser at a width, or a persona's task), which the bar requires of an item that changes a page and the batch review reads.
