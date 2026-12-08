---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-292/review-1
kind: review
batch: batch-292
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/314
head: 555d236ca780be2737f34c6daf52418b8f32bdf4
range: 93991d8fd9fd7b4970bf6be033c8e63148acaf9e..555d236ca780be2737f34c6daf52418b8f32bdf4
result: fix-now
---

# batch-292 review 1

## Verdict

The batch builds graphs r27-r33 for i1244. One finding must be fixed now: a While clause that compares an attribute is neither checked against the read bindings when the program is compiled nor evaluated when it runs. That leaves r35 unbuilt and r34 only partly built. Four observations follow.

## Findings

### f1 Important fix now: a While clause that compares an attribute is neither checked for a read binding (r35) nor evaluated (r34)
- item: i1244
- where: shopfloor/plugin/scripts/spec_program.py:99
`refers` reads only three kinds of atom: `attr`, `state` and `rel`. The logical form also writes a comparison of a model attribute as a `cmp` atom. spec_lf_order.py:100 and :108 build `Atom("cmp", (r[0], t.term, op, value))`, where `r[0]` is the object's Ref and `t.term` is the attribute. `refers` skips that atom, so a precondition that compares a model attribute no read binding supplies is not refused. The compile returns a program, which breaks r35 ("refuse the request and name the model attribute").

The runtime has the same gap. `atom` in shopfloor/plugin/scripts/spec_program_runtime.py:108 raises `ValueError("the program cannot evaluate cmp")`. So the program crashes on that edge at run time, when it should evaluate the clause's logical form (r34). That is a crash where the compiler should either refuse or build a working edge.

I checked where `Atom("cmp", ...)` is built in plugin/scripts/ (spec_lf_order.py, spec_lf_time.py). `refers` and `atom` handle only `attr`, `state` and `rel`.

Fix:
- In `refers`, give `<kind>.<attribute>` for a `cmp` atom whose first argument is a Ref.
- In `atom`, evaluate `cmp` with the comparison operators the logical form writes.
- Add a runtime test and a refusal case for an unsupplied compared attribute.

### f2 Minor observation: the compiler also refuses unbound nodes that no member line requests
- item: i1244
- where: shopfloor/plugin/scripts/spec_program.py:55
`unbound` refuses for every graph node other than the entry that has no binding, including a node that only a trigger replies to and that no line requests. It also adds those operations to the names. r33 covers only an operation that a requirement requests.

The refusal does prevent a crash: without it, `held["nodes"][n["operation"]]` at spec_program.py:146 would raise a KeyError. Even so, it is a refusal no line names. Another option is to give such a node `invokes: None`, since it is unreachable anyway, or to write a line for the case.

### f3 Minor observation: a condition is true if any object makes it true, whatever the run is about
- item: i1244
- where: shopfloor/plugin/scripts/spec_program_runtime.py:133
`holds` binds the While box's referents to any object of their kind that a read binding returns. It does not tie them to what the run is acting on, such as the batch the trigger names. A clause like "while the batch is `in-review`" therefore holds if any batch is `in-review`. No line of the batch pins down how referents are bound, so this is hardening for the next item that runs a real graph.

### f4 Minor observation: a malformed graph.toml crashes the compile instead of being refused
- item: i1244
- where: shopfloor/plugin/scripts/spec_program.py:41
`tomllib.loads(path.read_text())` raises `TOMLDecodeError` on a malformed contract, and the command exits 1. Reproduction: write `[nodes."a` into spec/adapters/graph.toml and run `shop spec compile --target langgraph --operation <declared op>`. No line covers this input.

### f5 Minor observation: the change is over the size limit
- item: i1244
- where: -
The change touches 17 files with +1181 -33 lines, over the limit of 1000 changed lines. All of it is i1244's: the new spec_program*.py modules, the program scenarios and their handler, the graphs corpus entries, and the renumbering of `refer` senses in items.md.
