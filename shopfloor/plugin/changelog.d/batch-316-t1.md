- **A graph run's `batches.finish` and `batches.park` nodes spell the commands the CLI accepts** (i1335, batches r298,
  r299, graph-runner r11): cli.toml binds `work batch done` with its batch and task and `work batch park` with its
  batch, item and `--question`, and a node reached from a refused node run takes the refusal's reason as its
  question, so a park after a third refused finish names the reason instead of failing as bad usage.
