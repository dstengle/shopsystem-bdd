- **An aggregate's structural rules are tested with no requirement written for them** (i1600). `shop features generate`
  writes a scenario for each requirement an aggregate's structure gives, into the feature of the capability that specifies
  the operation, tagged with its name (`@product/presence/product.drop-job`), and `shop spec annotate` lists it under its
  operation. `shop spec check` fails one that does not parse (`v_derived_unparsed`), and a refusal reason one states needs
  no line of its own. A part linked to its own kind (`job needs → job`) now gives requirements too.
