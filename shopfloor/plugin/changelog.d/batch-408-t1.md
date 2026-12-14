- **An aggregate's structural rules are read as requirements** (i1599). `shop spec derive <aggregate>` prints each
  requirement the domain model's structure gives for a use case: a part refers only to what the aggregate holds, has what
  its relation requires, has its form, and is there to be removed and linked to by nothing. The model's syntax gains the
  cardinality `one or more` and an object's form (`object job statement kind of text in the job statement form`). `shop
  spec check` fails an aggregate named after no object (`v_aggregate_rootless`) and a requirement that restates a derived
  one (`v_restates_derived`). `docs/reference/domain-model.md` has the table of them.
