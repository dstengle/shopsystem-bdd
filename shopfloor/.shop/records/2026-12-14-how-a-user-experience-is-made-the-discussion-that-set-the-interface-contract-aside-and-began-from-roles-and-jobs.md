---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-14-how-a-user-experience-is-made-the-discussion-that-set-the-interface-contract-aside-and-began-from-roles-and-jobs
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-14
---

# How a user experience is made: the discussion that set the interface contract aside and began from roles and jobs

The discussion of 2026-12-14 on how a user experience is made, kept at the person's request. It follows the research on
specifying UI and UX (i1592) and the first draft of roles and jobs, both records of their own.

## What the person said

On the research's recommendation of an interface contract, `web.toml` (quote-298):

> I think a web.toml is going to be a limited abstraction. Think of how websites and applications get built. There are
> screens that fit flows and an information architecture. A page is usually made of modules that pull from several
> different bounded contexts. Amazon and the sub-parts of the page being full product teams is the classic example.

On design (quote-303):

> There is also the design aspect. An application is usually designed in wireframes and then implemented in the UI. All
> sorts of layout, color, typeface and other decisions get made here.

On behaviour (quote-302):

> Then there is the behavior in the user experience. How do ui elements interact? How does a screen move? How are errors
> represented? How does the user interact with textual data?

On accessibility (quote-304):

> Another aspect is accessibility. Does the application work well in screen readers? Does it meet accessibility
> standards?

On the way forward (quote-299, quote-300):

> There is a lot to this, so it is part of an epic or even series of epics.
>
> Take the different personas involved in making the user experience and figure out what their jobs are. If we figure out
> the jobs to be done, we can start coming up with requirements. And then we can start building slices and see if we're
> getting it right. I have plenty of ideas about implementation architecture, but lets start back at the beginning.

They settled two things: a task belongs to the product, and all pages should be in this model (quote-301).

## What the session answered

**The interface contract is set aside.** It described one screen over one bounded context; its trial never had a page of
modules from several.

**Why the stand-ins' results prove little, and why that is no contradiction.** A stand-in that gets stuck points at
something particular that can be checked. A stand-in that succeeds shows little, because it gets through screens that
stop people: in one small study the AI finished every task where people finished 88%, and met 0.6 problems a run against
7.5 a person. So "4 of 5" says that at least one problem was found, not that 80% of people would manage.

**What "stop a batch" meant.** A failed test or a serious review finding keeps a batch from merging until it is fixed.
Checks of an interface are of two kinds. A repeatable one, such as contrast, gives the same answer each time and can
safely block. A judgement, such as a stand-in trying a task, can change from run to run: if it blocks, noise may be paid
for; if it does not, a real problem may ship and wait in the backlog. Left open until the jobs are known.

**The roles and what each is trying to get done**, in short:

| Role | What they are trying to get done |
|---|---|
| Person using the product | Find my way, do what I came for and recover from mistakes, in the way I work, screen reader included |
| Product owner | See which user goals are served badly, to choose what is next |
| User researcher | Learn what people need and where they get stuck, and keep the evidence |
| Information architect | Decide what things are called, how they are grouped and how people move between them |
| Interaction designer | Work out the flow, and how each screen responds, waits, fails and recovers; try rough wireframes while change is cheap |
| Visual designer | Set layout, type, colour and emphasis, so people see first what matters |
| Content designer | Choose words people know, above all in errors |
| Accessibility specialist | Know who a design shuts out, and fix it before it reaches them |
| Design system keeper | Give teams shared parts with look, behaviour and accessibility already settled |
| Page owner | Make modules from several teams into one coherent page |
| Module team | Build and release their part without waiting on the page or breaking it |
| Front-end developer | Know every state, size and behaviour, and what data feeds it, without guessing |
| Tester | Know whether a screen still does, looks and behaves as decided |

**What stood out:** most of these roles decide something others rely on, and the system keeps only the domain's
decisions; a page belongs to no single bounded context; and design may be a domain of its own, since designers create,
name and revise flows and wireframes (a guess to test).

**Asked of the person:** who wears these hats for someone using shopfloor?

## The person's answer (quote-305)

> Shopfloor is currently for a single user to be able to create products as a product owner, so they must be supported
> in taking care of these concerns.

## What follows from it, the session's reading

The thirteen roles are concerns and not users. There is one actor, the product owner. For each concern the system does
the specialist's work, shows the product owner what they need to judge it, and keeps what they decide.

| Concern | What the system does | What stays the product owner's |
|---|---|---|
| People and their goals | drafts who they are and their tasks, and says what is only assumed | who the product is for; what they have learned from real people |
| Structure and flow | proposes names, grouping and flows as wireframes to try | which flow fits; what feels wrong |
| Look | proposes a direction and applies it everywhere | the character of the product; a choice between directions |
| Words | writes them from the product's language | the voice; a word that is wrong for their readers |
| Behaviour, waiting and errors | covers every state and proposes each response | the cases where the response is a business choice |
| Accessibility | designs for it, checks what a machine can, and says what is unproven | the standard to meet; having real people try it |
| Pages made of modules | keeps each module with its bounded context and the page whole | what a page is for and what gives way when room is short |
| Still as decided | checks each change against what was decided | whether a difference is a fault or a better idea |

Drafted as jobs of the one actor:

1. When I have an idea for a product, I want to see and try how a person would move through it before it is built, so I
   can change my mind while that is cheap.
2. When a choice needs a skill I do not have, I want sound options with their reasons, so I can decide without being a
   designer.
3. When something looks or feels wrong to me, I want to say so in my own words and have it put right everywhere it
   applies, so I do not say it twice.
4. When there is a concern I would not think to raise, such as how a screen reader reads a page, I want it taken care
   of and to be told what is not proven, so nobody is shut out without my knowing.
5. When the product grows, I want new screens to belong with the old, so it stays one product.
6. When people use it, I want to learn where they get stuck, so I can choose what to do next.

The module team's wish to release alone matters less with one product owner, but the boundary between a module and the
page it stands on remains, since each module speaks its own bounded context's language.
