---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-installed-plugin-is-a-folder-of-shopfloor-holding-only-what-it-runs-and-no-context-sits-at-the-shop-s-root
kind: design-decision
summary: "Every context, shopfloor too, is a folder of the shop with its own spec, code, tests, backlog and batches; the plugin installed is shopfloor/plugin/, only what runs, and the root holds the shop file and the marketplace file."
date: 2026-12-03
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/each-bounded-context-of-a-shop-is-a-project-of-its-own-with-its-own-backlog-and-batches-and-no-context-sits-at-the-shop-s-root]
source: [quote-160, quote-154, quote-155]
---

# 0170. The installed plugin is a folder of shopfloor holding only what it runs, and no context sits at the shop's root

## Context

0165 kept the plugin's packaging at the shop's root, so the plugin installed would still be the whole repository, spec, tests and backlog included (the marketplace source is ./ today). The person (quote-160): the plugin is an end-user experience, so it deploys only what is necessary to run.

## Decision

Each bounded context of a shop is a folder of its own, shopfloor included: its spec, features, code, tests and its own .shop (backlog, batches, records, quotes and directives of its work). A batch belongs to one context and runs in that context's project; batches of different contexts run at the same time. An item that needs another context's change depends on that context's item, named across backlogs. The plugin finds every file of a context from the context's configuration, never from a path fixed in the code.

The plugin a person installs holds only what it needs to run: the folder `shopfloor/plugin/`, with `.claude-plugin/plugin.json`, skills, agents, hooks, scripts, grammar, docs, README, CHANGELOG, LICENSE and THIRD_PARTY_NOTICES. Shopfloor's spec, features, tests, backlog and records sit beside it in `shopfloor/` and are never installed; shopfloor's layout file names `plugin/scripts` as its code. The shop's root holds no context: the shop file `shop.toml`, the marketplace file `.claude-plugin/marketplace.json` whose source is `./shopfloor/plugin`, CLAUDE.md, a README and a LICENSE.

## Alternatives

The packaging at the root and the scripts under shopfloor/ (0165 as written): the whole repository is still installed, and every skill and hook points into shopfloor/scripts. The marketplace source shopfloor/: it installs shopfloor's spec, tests and backlog.
