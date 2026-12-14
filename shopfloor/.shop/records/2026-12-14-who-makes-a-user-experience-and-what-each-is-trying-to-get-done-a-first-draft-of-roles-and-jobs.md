---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-14-who-makes-a-user-experience-and-what-each-is-trying-to-get-done-a-first-draft-of-roles-and-jobs
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-14
---

# Who makes a user experience and what each is trying to get done: a first draft of roles and jobs

The person asked to start at the beginning (quote-300): who takes part in making a user experience, and what is each
trying to get done. This is a first draft by the session, from general knowledge of how such work is done and the
reading for i1592. No such person was asked. Each role is a hat: one person may wear several, and an agent may do a
role's work.

It sets aside the interface contract (`web.toml`) that the research of 2026-12-13 recommended. That trial had one page
over one bounded context, while a page is usually made of modules from several (quote-298).

## The roles and their jobs

| Role | Job |
|---|---|
| The person using the product | When I come to get something done, I want to find my way, do it and recover from a mistake, in the way I work (a small screen, a keyboard, a screen reader), so I can get on with my day. |
| Product owner | When there is more to improve than we can build, I want to see which user goals are served badly, so I can choose what to build next. |
| User researcher | When we are guessing what people need or why they get stuck, I want to watch them try and keep what I learned with its evidence, so later choices rest on it. |
| Information architect | When a product holds more than fits on one screen, I want to decide what things are called, how they are grouped and how people get between them, so anyone can find what they came for. |
| Interaction designer | When a person has a goal, I want to work out the flow of screens and how each one responds, waits, fails and recovers, so they finish without having to think about the tool. |
| Interaction designer | When an idea is still cheap to change, I want to try rough wireframes with people, so we drop the wrong ones before they are built. |
| Visual designer | When a flow is settled, I want to set layout, type, colour and emphasis, so people see first what matters and know whose product it is. |
| Content designer | When a screen must tell or ask something, I want to choose words the reader knows, errors above all, so they know what happened and what to do next. |
| Accessibility specialist | When we design or change anything, I want to know who it shuts out and what standard it misses, so it is put right before it reaches them. |
| Design system keeper | When several teams build similar things, I want to give them shared parts with the look, behaviour and accessibility already settled, so the product stays one product and nobody solves it twice. |
| Page owner | When a page is made of modules from several teams, I want to say what the page is for, what goes where and what gives way, so the user gets one page and not a stack of parts. |
| Module team | When my part of the domain shows up on someone's page, I want to build, release and improve my module on its own, so I do not wait on the page or break it. |
| Front-end developer | When I am handed a design, I want to know every state, size and behaviour it must have and what data feeds it, so I build what was meant without guessing. |
| Tester | When a screen is built or changed, I want to know whether it still does, looks and behaves as was decided, so a fault is found by us and not by the user. |

## What the jobs show when read together

1. **Most of the design roles decide something that others then rely on**: a name, a flow, a layout, a standard, a part. Today the system can
   keep none of those decisions. It keeps the domain's rules.
2. **Work passes between roles many times**, and that is where meaning is lost: research to flow, flow to wireframe,
   wireframe to look, look to code, module to page.
3. **Deciding and checking are different jobs.** A wireframe is tried to learn whether the idea is right; a built screen
   is tested to learn whether it is what was decided. The first changes the decision and the second changes the code.
4. **Page owner and module team pull against each other**: one wants a whole, the other wants to move alone. A page is
   therefore owned by neither a bounded context nor an adapter of one.
5. **Screens may be domain objects here after all.** The research's own test is whether users create, name and version
   the thing. For a designer using this system, a flow, a wireframe and a part of the design system pass it. So
   designing an experience may be a subdomain of shopfloor's own product, with its own language, and not only an adapter
   of the context a screen shows. This is a guess to test against the jobs.

## A possible series of epics

By which jobs belong together, not yet by what is built first:

1. Knowing the people and what they come to do: researcher, product owner.
2. Structure and flow: information architect, interaction designer, content designer.
3. Look and shared parts: visual designer, design system keeper.
4. Pages made of modules: page owner, module team, front-end developer.
5. Knowing it works for everyone: accessibility specialist, tester.

Accessibility runs through all of them; standing last in a list must not make it a last step.

## Settled so far

- A task belongs to the product and not to one interface.
- Every page moves to the model once there is one (quote-301), this shop's own pages among them.

## Open

Who wears these hats for the people who will use shopfloor: one person with agents doing most of the roles, or teams
with designers and their own tools? It decides which jobs the system does, which it only hands over, and which handovers
matter.
