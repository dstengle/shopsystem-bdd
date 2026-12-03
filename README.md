# shopsystem-bdd

This repository is a shop of one bounded context, shopfloor, which builds the Claude Code plugin shopsystem-bdd: a
workflow for building software from what you say you want, kept as requirement lines that tools parse and check,
turned into Gherkin scenarios and built in reviewed batches.

- [`shopfloor/plugin/`](shopfloor/plugin/README.md): the plugin, what an installed copy holds and nothing else. Its
  README says what it does and how to install it; its [docs](shopfloor/plugin/docs/index.md) are the user's guide.
- [`shopfloor/`](shopfloor/spec/index.md): the bounded context that develops the plugin, with its spec, features,
  tests and backlog (`.shop/`).
- [`shop.toml`](shop.toml) lists the shop's bounded contexts, and
  [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) offers the plugin from `./shopfloor/plugin`.

Install it in Claude Code:

```console
/plugin marketplace add dstengle/shopsystem-bdd
/plugin install shopsystem-bdd@shopsystem-bdd
```

To work on the plugin, run its commands and tests in `shopfloor/`: `python3 plugin/scripts/shop tools install`, then
`python3 -m pytest`.

Licensed under the terms in [LICENSE](LICENSE).
