# Where UI and UX belong in Domain-Driven Design

Marks: **[S]** read only as a search excerpt or someone's notes, not the source; **[I]** my inference. Nothing is stated from memory.

## Short answer

DDD's founders say where the UI is *not* (the domain layer) and little about how to specify it. Four kinds of statement get confused:

1. what a person is trying to do: the product's job;
2. what can be asked, refused or known: the context's operations and read models, in domain words;
3. how it is shown and reached: the adapter's spec, in its own words;
4. how a journey crosses contexts: a composition with one owner.

"Browsable pages" splits cleanly into 2 and 3. Pages are domain only where users *author* them.

## 1. The founders

- **Evans** asks to "eliminate any dependency on infrastructure, user interface, or even application logic that is not business logic" ([DDD Reference, p. 10](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf)). Yet he also wants the model users *see* to be the one that runs: Internet Explorer showed Favorites as a list of URLs but stored files, so a name with a colon failed confusingly ([notes on ch. 3](https://tonytvo.github.io/domain-driven-design-summary) [S]). So the domain never names the UI, but the UI should speak the domain. *Trade-off:* read literally, this yields object-shaped, not task-shaped, screens [I].
- **Cockburn**: a GUI is an adapter. Use cases that know the technology outside the ports are "long, hard-to-read, boring, brittle"; write them "at the application boundary (the inner hexagon)" ([Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture)). And "highlight the actor's intention, not the user interface details" ([draft of *Writing Effective Use Cases*](https://courses.cs.duke.edu/compsci308/spring23/readings/cockburn_use_cases.pdf)). *Trade-off:* nothing then says where the UI *is* specified.
- **Vernon**: screens often render several aggregates, and may compose several contexts' models; the UI "should not be aware that it is composing multiple models", so the application layer does it ([IDDD ch. 14](https://www.oreilly.com/library/view/implementing-domain-driven-design/9780133039900/ch14lev1sec3.html) [S]).
- **Fowler**: a Presentation Model holds the view's state and behaviour, independent of GUI controls ([Presentation Model](https://martinfowler.com/eaaDev/PresentationModel.html)).
- **Khononov**: CQRS represents the same data in multiple models; read models must not change data; commands may return results and validation errors ([2017](https://vladikk.com/2017/03/20/tackling-complexity-in-cqrs/)). I found no accessible statement from him on UI language.
- **Brandolini**: a read model is the data a person needs to decide; notes on his book warn against "superimposing what we need to see on the screen on the internal structure of our model" ([notes](https://leomax.fyi/blog/book-notes-and-main-takeaways-event-storming-by-alberto-brandolini/) [S]).

**Language in the UI is disputed.** "The language of the business is not the same as the language of the user" ([Needham, 2009](https://markhneedham.com/blog/2009/01/10/how-does-the-user-language-fit-in-with-the-ubiquitous-language)). A checked label-to-term map is the practical compromise [I].

## 2. The read side

- **Dahan**: the domain model "isn't used to serve queries"; keep "one table for each view" ([Clarified CQRS](https://udidahan.com/2009/12/09/clarified-cqrs/)).
- **Young**: CQRS does *not* need a task-based UI, but DDD does; without one, "there would be no verbs in our ubiquitous language except for 'Create', 'Delete', and 'Change'" ([2010, copy](https://gist.github.com/meigwilym/025f08208b5640ad26bc410c8a83b10f)). A task the UI cannot express is a verb the domain loses [I].

*Domain, application or adapter?* Sources differ: Dahan shapes it by screen, Brandolini by decision, and one writer keeps read models inside the model and its language ([Xebia](https://xebia.com/blog/domain-driven-design-part-3-read-models/) [S]). My reading: the *question and the facts of its answer* are an application-level contract in domain words; *grouping, order on screen and wording* are the adapter's. This split needs no separate store.

## 3. Event Modeling

**Dymitruk**: a timeline with wireframes above, commands and views between, events below. Each Given/When/Then "is tied to exactly one command or view"; views "cannot reject an event". The completeness check: "All information has to have an origin and a destination" ([What is Event Modeling](https://eventmodeling.org/posts/what-is-event-modeling/)).

**Event Storming** starts from decisions: an actor needs information, captured in a green query model ([glossary](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet)). A UI sticky is used only when a read model isn't enough ([guide](https://www.qlerify.com/post/event-storming-the-complete-guide) [S]). It discovers; Event Modeling specifies [I].

**Fit for a text spec with machine checks:**

- *Good:* completeness is a graph check and needs no drawing. A textual form exists: a 2022 paper describes a YAML notation whose `page` entries generate clickable mockups ([Copei et al.](https://dl.gi.de/server/api/core/bitstreams/b99fce69-a5c4-475a-949b-efde07dc0e6d/content)). Its evidence is mostly two university courses.
- *Current:* in a 2026 vendor post agents build screens from the model; each declares its information's source, and looks come from a style guide ([eventmodelers.ai](https://eventmodelers.ai/docs/blog/agentic-ui-building-ui-from-event-models)).
- *Weak:* a practitioner reports no standard place for business rules and overload at hundreds of slices ([2025](https://dev.to/maksim_matlakhov/event-modeling-visible-issues-and-my-vision-34en)). Miller is "extremely dubious" of generating code beyond the happy path and values executable specifications more ([2026](https://jeremydmiller.com/2026/11/11/what-i-think-so-far-about-spec-driven-development/)).
- *Silent* on navigation, empty and error states, accessibility and findability [I].

**Take the completeness check and one-scenario-per-operation-or-view; leave the timeline and event vocabulary** unless the domain is event-shaped.

## 4. Across contexts

| Position | Argument | Trade-off |
|---|---|---|
| **Dahan**: the UI is a composite; each widget belongs to one service ([InfoQ](https://www.infoq.com/news/2015/02/service-boundaries-healthcare)); "the thing that owns the visual layout and styling" is the **Branding service** ([comment, 2015](https://udidahan.com/2014/03/31/on-that-microservices-thing/)) | Boundaries hold through to the screen | Nobody is named for the journey [I] |
| **Servienti**: either Branding owns the UI contract and others fill it, or the page's logical owner (e.g. catalogue) places regions others fill ([talk](https://particular.net/videos/designing-a-ui-for-microservices)) | Explicit spectrum | Branding is "a source of coupling"; composition makes consistency harder |
| **Micro frontends and BFFs**: teams own pages end to end; shared components hold "only UI logic" ([Fowler's site](https://martinfowler.com/articles/micro-frontends.html)); "one experience, one BFF", kept by the UI's team ([Newman](https://samnewman.io/patterns/architectural/bff/)) | Autonomy | Duplicated payload and code, operational complexity |
| **Team Topologies**: stream-aligned teams are full-stack, including UX ([Fowler](https://martinfowler.com/bliki/TeamTopologies.html)); a stream may be a user journey ([Atlassian](https://www.atlassian.com/devops/frameworks/team-topologies) [S]) | Short feedback | A journey-stream and a capability-stream can overlap [I] |
| **Journey practice**: one named accountable person, since "when everyone owns the map, no one does" ([Smaply](https://www.smaply.com/blog/journey-map-ownership)) | Accountability | Vendor source |

**Is "Experience" a context?** The Bounded Context Canvas allows a context to own UI, with "direct user interaction" as a collaborator ([canvas](https://github.com/ddd-crew/bounded-context-canvas)). I found no authority endorsing a general Experience context. The risk is a layer posing as a context, changing whenever any context does. Make one only if it has its own language, rules and state (saved views, reading progress); otherwise composition is an adapter over several contexts' published reads [I].

**Domain Storytelling** tells who does what with which work object, people and systems being actors ([InfoQ](https://www.infoq.com/podcasts/domain-storytelling/) [S]); it can state a cross-context journey without screens [I].

## 5. DDD meeting UX

- **OOUX** (Prater): start from user-facing objects, relationships, calls to action and attributes; keep a glossary; "the philosophy is so similar to domain-driven" design ([InfoQ podcast](https://www.infoq.com/podcasts/object-oriented-ux-sophia-prater/)). I found no rigorous comparison with aggregates. Mine [I]: an aggregate is a *consistency* boundary, an OOUX object a *recognition* boundary; one object may join several aggregates. Map object to read model and call to action to operation; never require object = aggregate.
- **UX-first** (Esposito's UXDD): start from wireframes; each user task gets an application-layer entry point ([2016](https://learn.microsoft.com/en-us/archive/msdn-magazine/2016/february/cutting-edge-architecture-spinoffs-of-uxdd)). *Trade-off:* rules no screen shows are missed [I].
- **Concept design** (Daniel Jackson): the conceptual model is inseparable from the mechanism, and UX designers help create it; focusing on the UI hides wrong concepts ([2025 slides](https://essenceofsoftware.com/workshops/autodesk-online/pdfs/workshop-a.pdf)). This opposes "UX is an adapter concern".
- **JTBD and subdomains**: thin. Capital One pairs JTBD with Event Storming, with no mapping to subdomains ([2022](https://www.capitalone.com/tech/software-engineering/leveraging-jtbd/)).
- **Starter Modelling Process**: lists user journey and story mapping as discovery tools; designers go unmentioned ([process](https://github.com/ddd-crew/ddd-starter-modelling-process)).
- **2023–2026**: I found mainly tool and vendor posts, no empirical study of DDD with UX.

## 6. When interface concepts are domain concepts

Evidence is thin. The nearest is CMS practice: Optimizely has a Page type, content with its own URL, yet warns against "modeling content based on visual designs or website layouts" ([guide](https://docs.optimizely.com/cms-saas/docs/content-modeling-saas)). There *Page* is a domain word; a layout is not.

Tests [I]; a word is domain if most answers are yes:

1. **Substitution:** replace the web pages with a command line or voice. Does the statement still make sense?
2. **Authorship:** do users create, name, version or refuse the thing?
3. **Rule:** does a business rule or refusal mention it?
4. **Persistence:** does it outlive the visit with an identity others cite?

A browser's *tab*, a design tool's *frame* and a CMS's *page* pass. In a context showing its own artifacts, *page*, *link* and *search box* fail; *artifact*, *cites*, *find by words* and *what depends on this* pass. In documentation, an authored, versioned page passes; one generated from artifacts is a rendering.

## 7. Decision rule

Take the first row that fits [I].

| Question | Home | Example |
|---|---|---|
| Why someone comes, or what success is, whatever the system? | **Product**: actor, job | "Judge whether a change is safe" |
| A rule or refusal that holds with no interface? | **Core domain** line | "A retired requirement is not edited" |
| Does it need two contexts' facts or a hand-off? | **Composition**, one named owner | "From a request to the batch that delivered it" |
| What can be asked, and which facts come back? | **Application/read side**, domain words | "The dependants of a requirement, each with its state" |
| How it is presented, reached, worded, recovered from? | **Adapter spec**, own vocabulary, citing the lines it relies on | "From a requirement's page, each dependant is one link away" |

Look and feel is a shared design system for adapters, without domain logic.

**For a capability that is an interface:** keep a small read side in the parent ("what is known of an artifact, what cites it, finding one") and move every page, link and search box into the nested adapter spec, as *its* language.

**Against a split experience:** give each job one walkthrough naming its tasks in order and the adapter serving each; the job's owner owns it.

### Machine checks

Extends Event Modeling's origin/destination rule; no source offers the set [I].

1. **Job → task → operation:** every job has a task; every task names existing operations or reads.
2. **Operation → task:** every operation meant for a person is reached by some task, or marked machine-only.
3. **Datum has a source:** every shown item names a field of a declared response.
4. **Field has a destination:** every response field has a consumer, or is flagged (warning only).
5. **Input has an origin:** every operation input is entered, carried from a prior view, or derived.
6. **Refusal is shown:** every refusal has a presentation and a next step in each adapter offering the operation.
7. **States covered:** each view states empty, loading/stale if asynchronous, not-found and too-many.
8. **No interface word in a core line:** a deny-list, except glossary terms that pass section 6.
9. **No undeclared rule in an adapter line:** flag must-not/only-if phrasing that cites no parent line.
10. **Label map:** each label names its term; one label for two terms, or the reverse, is reported.
11. **Reachability:** every view is reachable from an entry point and every link resolves.
12. **Dependency direction and staleness:** adapters cite parents, never the reverse; retiring a line flags adapter lines and walkthroughs citing it.
13. **One owner** per cross-context walkthrough, using only published reads.

Machines cannot judge whether a task is *easy*, a label understood, or a concept right. Those need persona or user review against the job, and its findings must be able to reopen domain lines, not only adapter lines.

## Disagreements and thin evidence

- **Which comes first:** Esposito and Dymitruk put screens at or near the start; Cockburn and Evans keep them out of the core. Compatible if screens are discovery input, not core statement [I].
- **Is UX only an adapter?** Jackson, and Evans's Favorites example, say no: presentation is, the conceptual model is not.
- **Who owns the page:** Branding, the page's main context, or the UI team; no comparative evidence.
- Most sources are practitioner opinion. I could not open the full books of Evans, Vernon, Khononov or Brandolini.
