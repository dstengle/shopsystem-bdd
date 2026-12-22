---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-three-design-systems-on-the-shop-s-work-page
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# Three design systems on the shop's work page

## Question

Which existing design system the shop's front end is built from, how far such systems can be swapped for each other, with a front end a front-end developer would recognise (quote-444, quote-445).

## What was done

The shop's work page, with its real items, batches and goals of 2026-12-22, was built three times in React 19 and TypeScript with Vite: in shadcn/ui 4.24.1 (Base UI, Tailwind 4), MUI 9.6 and Mantine 9.9. Each has the menu, a filter, tabs, a table, a side panel, a form in a dialog and a dark mode, and the shop's blue. Each was drawn in Chromium and checked with axe-core 4.14.1 in four states. The pictures and the three pages' sources are in this record's folder.

## Found

| | shadcn/ui | MUI | Mantine |
|---|---|---|---|
| where a component's code is | copied into the repository (2,092 lines for 17 files) | installed package | installed package |
| weekly npm downloads | 18.8 million (its installer) | 15.9 million | 4.6 million |
| script and style sent, compressed | 169 kB | 163 kB | 189 kB |
| serious accessibility faults | none | none | grey text under the contrast needed: 5 places on the page, 23 in dark mode |
| moderate ones | part of the page outside a landmark | the same | two banners when a panel is open |
| the panel closes on Escape and gives focus back | yes | yes | yes |
| what had to be put right by hand | content running out of a card, three tries | the panel's name | labels cut short in a table |

The first moderate fault and the things put right by hand are of the trial's own code as much as of the libraries.

## Swapping

The data and the logic (shop.ts) were the same file in all three. Of the page's own lines 4 or 5 were the same between any two: a page written straight in a library's components is written again for another. Colours carry over as a few settings. shadcn/ui alone lets the behaviour layer under its components be chosen (Base UI, Radix or React Aria).

## Seen beside

The work page as it is today draws the title column of the batch being built about two letters wide at a window of 1360 pixels; no check of the interfaces context finds it.
