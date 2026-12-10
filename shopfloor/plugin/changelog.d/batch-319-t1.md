- **A requirement names its things by two whose clauses joined by and** (i1344, parsing r52, r53, consistency r60,
  graphs r65, graph-runner r16, r17): "every review finding whose triage is `fix now` and whose status is `open`"
  parses (the construct `rc-whose-and`), its logical form keeps both clauses as the fan-out's restrictions, `spec
  logic` translates it, `spec compile --target graph` gives each transition its `fan-outs`, each with its
  `restrictions`, and a run requests the node only for a thing that meets both.
