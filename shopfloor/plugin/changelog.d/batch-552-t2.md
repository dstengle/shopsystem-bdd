- **The requirements of a read are derived from its operation** (i1884). A domain model may declare a query, `use case
  <service>.<operation>: reads <element>`, and `shop spec derive --use-case <service>.<operation>` prints what its operation
  gives: the thing returned whole, a part of it returned, and each thing or part that is not there refused by its name. They
  get no scenario, `shop spec annotate` lists them in the adapter contract, and a requirement that restates one fails
  `shop spec check` (`v_restates_derived`).
