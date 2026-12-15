- **`shop spec check` accepts a request taken in from another context** (i1633): a request `shop work sync` takes in,
  naming the issue it was asked on and no `source`, `part_of` or `raised_for`, cites that thread as its origin, so
  `v17` no longer fails the check on it.
