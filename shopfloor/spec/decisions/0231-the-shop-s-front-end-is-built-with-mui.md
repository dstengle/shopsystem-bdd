---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-shop-s-front-end-is-built-with-mui
kind: design-decision
summary: "The shop's pages become a front-end app in React and TypeScript, built with Vite from MUI's components as installed, its look a MUI theme; no component code is copied in and no layer of our own is put over MUI."
date: 2026-12-22
status: accepted
tier: judgement
verified_by: [judgement]
source: [quote-446, quote-445, quote-444]
by: "the person, 2026-12-22"
---

# 0231. The shop's front end is built with MUI, React and TypeScript

## Context

The person asked that the front end look as a front-end developer would expect, that nothing be started from first principles without need, and, after the work page was built with its real data in shadcn/ui, MUI and Mantine, chose MUI: component code kept in the repository is easier for agents to edit at first, and its upkeep grows over time.

## Decision

The front end of the shop's pages is an app in React and TypeScript, built with Vite. Its components are MUI's, used as the package gives them and kept current by updating the package; MUI's component code is not copied into the repository. The look the person chose (colours, type, spacing, corners) is one MUI theme, and a page states no colour of its own. A component of our own is written only for a thing of the shop's that several pages show, such as a status or an item's card, and is made of MUI's; MUI is not wrapped as a whole. The app gets its data from the shop as JSON and holds no rule of the domain. The ecosystem's own tools check it: the TypeScript compiler, ESLint, Vitest with Testing Library, Playwright and axe-core. The plugin ships the app built, so a user of the plugin needs no Node; Node is a tool of those who change the front end. What the person decided of a page's arrangement (decision 0224) holds as before. Pages move over one at a time, the work page first, the others staying as they are until then.

## Alternatives

shadcn/ui: its component code is ours to keep, about 2,100 lines for the parts one page used. Mantine: grey text under the contrast needed in its default theme, and less used. The pages kept as HTML that Python writes: not what a front-end developer expects, and each part made by hand.
