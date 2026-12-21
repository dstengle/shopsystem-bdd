- **A test that broke is still known after a later run passes** (b1196): `shop work batch done` and `shop work batch
  review` keep each failed test with its first error line and commit, and `shop measure list failures` lists them with
  where each passed later: on the same commit (a flaky test), only on another, or on none.
