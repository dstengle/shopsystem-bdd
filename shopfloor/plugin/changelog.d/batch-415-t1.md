- **The product declares its features, and an item names the feature it moves forward** (i1611): `shop spec feature
  <id> --job <job> [--use-case <name> ...] [--query <name> ...]` keeps a product feature in the product file, with the
  jobs it serves and the use cases and queries it is made of, refused with no job, a job the product does not hold, or
  neither a use case nor a query; `shop spec drop feature <id>` takes it out, and a job a feature serves is not
  dropped. `shop work feature <item> --under <feature>` writes `feature: <id>` in the item, in place of any feature it
  named before, refused for a feature the product does not hold.
