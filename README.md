# shopsystem-bdd

**Looking for the plugin?** It is [shopfloor](https://github.com/dstengle/shopfloor): requirements in a controlled
language that tools parse and logic-check, turned into Gherkin scenarios and built in reviewed batches. Install it in
Claude Code:

```console
/plugin marketplace add dstengle/shopfloor
/plugin install shopfloor@shopfloor
```

This repository is where shopfloor is developed. It is a shop of one bounded context, shopfloor
(decision 0171): each release publishes the folder [`shopfloor/plugin/`](shopfloor/plugin/README.md) as the repository
dstengle/shopfloor.

- [`shopfloor/plugin/`](shopfloor/plugin/README.md): the plugin, what an installed copy holds and nothing else.
- [`shopfloor/`](shopfloor/spec/index.md): the bounded context that develops it, with its spec, features, tests and
  backlog (`.shop/`).
- [`shop.toml`](shop.toml) lists the shop's bounded contexts, and
  [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) offers the development copy from
  `./shopfloor/plugin`.

To work on the plugin, run its commands and tests in `shopfloor/`: `python3 plugin/scripts/shop tools install`, then
`python3 -m pytest`.

Licensed under the terms in [LICENSE](LICENSE).
