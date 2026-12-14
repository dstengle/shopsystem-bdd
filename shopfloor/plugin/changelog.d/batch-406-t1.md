- **The domain model declares aggregates and use cases** (i1598). In a module's model block, `aggregate <object>` with a
  `holds: <element>; <element>` line declares a thing changed and saved as one with its parts, and
  `use case <service>.<operation>: adds <element>` (or `removes <element>`) what carries out an operation. `shop spec
  check` fails an aggregate that holds an element no domain model holds (`v_aggregate_undeclared`), an element two
  aggregates hold (`v_aggregate_shared`), a use case of an operation no service declares (`v_use_case_no_operation`),
  two use cases of one operation (`v_use_case_twice`) and a use case that adds or removes an element no aggregate holds
  (`v_use_case_adds_unheld`, `v_use_case_removes_unheld`). [The domain model](docs/reference/domain-model.md) has the
  syntax.
