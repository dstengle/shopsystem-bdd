"""The `spec` command's contract, the epilog of its help."""

CONTRACT = """\
contract:
  - It reads, under --root (default: the current directory):
    spec/index.md, whose frontmatter `id` names the bounded-context, written
    bounded-context/<domain>/<path>, its context path being <domain>/<path>:
    the domain may be dotted, the path is the product's name and the
    context's. Its `imports:` lists the packs the context's words start
    from, each spec/packs/<name>.md or the plugin's grammar/packs/<name>.md,
    and its `## Upstreams` the contexts it asks things of. One whose
    frontmatter says `kind: adapter` is an adapter spec's, kept at
    adapters/<name>/spec/index.md: its id is its context's
    followed by /adapter/<name>, and its `realises:` and `providers:` are checked;
    spec/modules/*.md, the domain model, one file a module or driven port
    (frontmatter id, kind `module` or `port`, imports), whose one fenced
    `model` block declares its objects, with their attributes, lifecycles
    and relations, its aggregates, its services with their operations, its
    use cases, its events and its actors (domain_model; the plugin's
    docs/reference/domain-model.md has the syntax);
    spec/vocabulary/*.md, the words of one module each (frontmatter
    `module:`, else the file's name), and shared.md, the words every module
    reads. Each bullet names one element of the model:
    `- **<term>** (<part of speech>) → <element>. <gloss>`, then fields
    (Forms:, Plural:, Not:, This:, Redefines:, Frame: last); an entry that
    names no element is v_t18, one whose element the model does not declare
    v_t19 (spec_vocabulary). A module reads its own words, those of the
    modules its file imports, and the shared ones. A term is
    term/<context path>/<term lowercased, spaces as hyphens> (an attribute
    with no gloss is `<term> of <kind>`, a word given in a second category
    `<term> <category>`, a value `<value> of <kind>`). A verb's part of
    speech names its aspect, `(verb, state)` or `(verb, action)` (v_t14 when
    it names neither); its entry may give several `Frame:` fields (one
    meaning), and two entries of one verb are two senses, which their kinds
    tell apart (v_t15 when their frames overlap in every slot), and so are
    two entries of one attribute word each of other kinds;
    spec/capabilities/*.md, each a capability with frontmatter (id, kind,
    title, narrator, group, module, language, rests_on, retired) and a
    `## Behaviour` section; a `formulated_as` key is a file problem. A
    codified one, `language: codified-2` in its own frontmatter, has in its
    Behaviour groups `### [g<n>] <title>`, each with an optional
    `serves: <job>, ...` line (the jobs of the product it serves), an
    optional `Restates: r<n>@0.29, <cap>#r<n>@0.29.` line,
    `- [r<n>] <statement>` bullets (a port line's followed by
    `Relied on by: <cap>#r<n>, ...`) and an optional fenced `given` block of
    example data, or, in no group, requirements `### [r<n>] <title>`, the
    line a paragraph below, each a member of itself, never both forms (a
    file problem); its `## Dropped` lists the 0.29 ids no group restates. A
    capability file or spec/universal.md that does not say
    `language: codified-2` is not read: it is v_p0, which `migrate upgrade`
    converts, as is a spec/index.md that names no codified language;
    spec/universal.md, the universal conditions `- [U<n>] <statement>`;
    spec/adapters/cli.toml, the CLI adapter's contract, the command and the
    options of each operation of the model (adapter_cli; v_a1-v_a6);
    spec/restated.json, the 0.29 ids `<cap>#r<n>` with their text, and
    spec/moves.json, the ids moved to another capability;
    features/**/*.feature, the containers of scenarios, a capability
    <name>'s being features/<name>.feature; any other feature file is a file
    problem;
    spec/decisions/*.md but index.md and README.md, one design-decision each
    (frontmatter id, summary, status, supersedes, source, revisit_when,
    revisit_signal, tier, audience, enforced_by, verified_by, rests_on) with
    a `## Decision` section;
    .shop/requests/q<n>.md, one request each (a file not of the form
    `work request` writes is a file problem); plugin 0.30's queue is frozen,
    read only for the observations its initiatives' and requests' `source`
    cite (cited), and a reference to one of its kinds (initiative,
    work-item, proposal) is history, never resolved;
    .shop/records/observations.md (one `## <id>` heading an observation) and
    any other Markdown under .shop/records/ whose frontmatter has an `id`
    and a `kind`, but what a record's folder holds in folders of its own;
    .shop/backlog/b<n>.md, the items, for the records their `source:` cites,
    and the rule and construct catalogues a context keeps (grammar/rules.md,
    grammar/constructs.md);
    .shop/product/product.toml, the product file: the product's actors and
    jobs, its subdomains and the bounded contexts of its domain map, with
    the jobs assigned to each and the actors each maps (product_store; one
    not of the product form is w_unformed_product). It is written by
    product, actor, job, subdomain, context, assign, reassign, plays,
    unassign and drop, each in one commit;
    .shop/modules.toml, the Python files of each module, a table `[<module>]`
    with `files`, read by coupling.
    The frontmatter of each file but a record's is held to its file form
    (forms --json): a kind it does not name, an id of another type or a
    missing field is a file problem. spec/decisions.md and a decisions/,
    work/ or records/ directory at the root are each a file problem naming
    scripts/migrate, which moves them.
  - Ids are type-first: a node's id is <kind>/<context path>/<name>, with
    the design model's kind name and <name> matching [a-z0-9]+(-[a-z0-9]+)*;
    an id in any other form is a file problem. A capability's id is
    capability/<context path>/<its file name>. A reference may be written in
    full, in short as <kind>/<name> (in this context), or as the bare <name>
    in a field that fixes the kind (rests_on, supersedes, serves, and the
    capability of a requirement reference). The forms
    <context name>/<name>, decision/<name> and obs/<name> name nothing.
  - A requirement is <capability>#r<n>, a group <capability>#g<n>, a
    universal condition universal-condition/<context path>/u<n>. A
    requirement of a codified file is a member of its group (member_of; the
    capability's has_req is derived); a statement with no [r<n>] has no id
    (v15a), and one whose id came before is a second id (v15b), each beside
    its file problem. `retired: [r4, g2, ...]`
    lists ids the capability used and retired. A reference is written
    <capability>#r<n>; <capability>#r<n>@0.29 names a 0.29 id: it is
    history, never read against the live spec.
  - Every statement of a codified file and of spec/universal.md is parsed in
    grammar 4 (spec_language): parsed, unparsed (v_p1) or ambiguous (v_p2);
    a given line is example data, `the <words> <name> holds:` with a docstring
    or table under it or `the <words> <name> holds` and one code span or
    quoted string (v15m). A scenario of a codified capability names its
    requirement by a tag @r<n> (generates). A scenario tagged @deprecated is no
    scenario; one tagged @holding is a file problem.
  - facts prints the facts it read, one a line, in clingo's syntax, under
    model.lp's relation names. A term gives node(T, "term"),
    term_of(T, <bounded-context>), glossary_entry(T, <entry number>, <word>),
    category(T, <category>), linearises(T, <text>), avoid(T, <word>) for each
    word after the `Not:` of a noun, a proper noun or a verb, and
    value_of(V, K, A) for each value V of an attribute A of a kind K; a
    requirement that does not parse, and a scenario of no codified
    capability's feature file, gives mentions(X, <word>) for each term or
    avoided word it contains, as a whole word in any case, with a plural "s"
    allowed (a parsed statement and a generated scenario use lexicon words,
    so give none). A codified statement needs the grammar tools
    (`tools install`).
  - Every rule of model.lp has one plain label, label("<code>", "<label>"),
    written beside it. check prints `<code>  <label>  (<count>)` above each
    non-empty v_ relation's rows, and `warning <code>  <label>  (<count>)`
    above each w_ relation's; `rules` prints every `<code>  <label>`,
    in the order model.lp gives them, and exits 0; check --json adds "labels",
    {code: label} for the codes it prints.
  - check solves the facts with model.lp (beside this script) and prints every
    non-empty v_ relation, then the w_ relations with their counts and rows, then the
    references that name nothing and the file problems (a missing id, a
    status not in a lifecycle, a block it cannot read, a kind, an id type or a
    missing field its file form does not allow). It exits 1 when any
    v_ relation is non-empty, any reference names nothing or any file has a
    problem, 0 otherwise. It needs the clingo package. When the
    interpreter that runs it lacks clingo, check runs again, once, under the
    first of $SHOPSYSTEM_MODEL_PYTHON, each python3 on PATH outside the
    active virtualenv's bin/, /usr/local/bin/python3 and /usr/bin/python3
    whose `-c "import clingo"` succeeds; when none does, it says so with the
    command that installs clingo and each interpreter it tried on stderr,
    and exits 2, a check that could not run: its outcome is refused, not
    failed, as with a grammar tool (gf, gf-rgl or pgf) missing, which is
    named.
  - check --item b<n> and trace <job> --item b<n> read the whole context as
    it reads once the item b<n>'s lines are laid, as parse --item does, on a
    copy of spec/ and grammar/ beside the context's other files, so a group
    the item dedicates to a job serves it there (spec_preview); an item with
    no file is refused, naming it.
  - A decision's tier is check, requirement or judgement; enforced_by lists
    pytest node ids (<path>.py[::<name>...]) for a check decision and
    requirement ids (<capability>#r<n>) for a requirement decision, and a
    judgement decision has none; any other tier or entry is a file problem.
    w_untiered names a decision in force (not superseded or rejected, or with
    no status) that gives no tier; v_d6 a check decision with no test, v_d7 a
    requirement decision with no requirement, v_d8 an accepted decision that
    supersedes one still accepted. verified_by lists a decision's
    verification routes (scenario, check, judgement or monitor; v_d9 names
    any other), and rests_on the universal conditions it rests on (a bare
    name is read as one; v_d10 names an id of anything else); w_unrouted names a universal condition that no
    decision in force rests on with a route.
  - decisions writes spec/decisions/index.md, the generated index of
    spec/decisions/, each row linked to its file, and nothing else; --check
    writes nothing and says whether the file on disk is what it would
    write, then runs the tests of each check decision in force (one pytest
    run a decision under the project's interpreter, the repository's addopts
    cleared, no cache or bytecode of its own written; what the tests write is
    theirs) and prints `holds` or `failing` with each decision's path and id,
    then the count; a skipped, xfailed, xpassed or deselected test, or an
    entry that is not a test of the repository, is failing; it exits 1 when
    the index is stale or any decision fails, and is refused, naming the
    interpreter, when it has no pytest.
  - rules --json prints one object, "rules", each {"code", "label",
    "kind": "violation" or "warning"}.
  - rules --write writes the rule catalogue grammar/rules.md under --root
    (model_rules): each rule's code, label, severity, where it is
    implemented, the lines citing it, a failing and a passing example, each
    example run first; rules --check writes nothing and exits 1 when the
    file is not what --write would write.
  - constructs --write writes the construct catalogue grammar/constructs.md
    under --root (model_constructs): each construct's code, label, form,
    functions, the lines citing it, and an example with its reading, each
    example parsed in grammar/corpus/constructs/ first; constructs --check
    writes nothing and exits 1 when the file is not what --write would write.
  - shipped graph <service>.<operation> --write writes the graph the plugin
    ships for the operation, graphs/<service>.<operation>.json, from the
    graph the specification under --root declares for it; --check writes
    nothing and fails, naming the file, when it holds another graph.
  - parse <line> | --file F prints the line's tree in grammar 4 (spec_language)
    as a requirement and exits 0; a refused line prints the refusal (the
    token and its position, or the reading rule), the longest prefix that
    parsed, the lexicon words nearest the refused token and the terms that
    may follow, and exits 1. A file's lines are numbered `<n>: `, a refused
    requirement of a capability file named `<capability>#r<n>`. A relative F
    is read under --root, an absolute one as given; an F that does not exist,
    is a folder or is no text is refused, naming it, with --item too. parse
    is refused, naming the tool, when the grammar cannot be built, as logic is
    without a grammar tool; it exits 2 in a context whose spec/index.md
    does not say `language: codified-2`, naming `migrate upgrade`.
  - parse --form prints, in place of a line's tree, its logical form
    (spec_lf): its modality and the referents no part introduces, each
    with its origin, then its Where, While, trigger and response, each a box
    of referents, atoms and boxes.
  - parse --item b<n> reads the line (or a --file F of the specification)
    as it reads once the terms, relation rows, lines and model lines the
    item b<n> holds are laid on a copy of spec/, as the readiness bar lays
    them (spec_preview); an item with no file is refused, naming it.
  - lexicon lists the terms by category; lexicon --check prints v_t4-v_t17
    (`<code>  <term>  <message>`) and exits 1 when there is any: v_t4 a
    term that names no part of speech, a kind that is no kind or an
    attribute with no values, v_t5 a value of two attributes, v_t6 two
    terms that read alike, v_t7 a gloss of more than one sentence, v_t8 a
    relation given as an entry (a relation is declared by the model), v_t9 a
    meaning given as a field rather than a sentence,
    v_t10 two relations of one (from, word, to), spec_frames'
    v_t11-v_t15, and spec_packs' v_t16 (a term a pack defines too, its
    entry not marked `Redefines:`) and v_t17 (an import of no pack).
  - logic [--json] [<capability> | <capability>#r<n>] runs the temporal check
    (spec_solve; L7, a "shall not" line that forbids what a "may" line
    permits), the entailment check (spec_entail: L8, a requirement each
    of whose Thens other requirements entail) and the check of a thing
    related to itself or a value compared with itself (spec_solve_self: L9,
    with the words, a warning) and prints its report, with its exit code; given a requirement's id, the findings that name it.
  - explain <capability>#r<n> prints the requirement's id and line, then
    under "which also means:" each response other requirements force where
    its trigger, state and responses hold, with its premise (a universal
    condition, a requirement, or an imported pack's definition of refuse),
    and under "taking precedence over it" each If requirement of its trigger
    (when it is of another form), and exits 0; an id no capability holds is
    refused, naming it, with exit 1 and nothing written (model_explain).
  - forms [--json | --check] prints one line for each file form a bounded context
    keeps: its name, its path pattern and the command that writes it (or
    the plugin's item that will give it one, or "by hand"), and exits 0;
    --json prints {"forms": [{"name", "path", "writer", "kind"}],
    "frontmatter": [{"form", "kinds", "required"}]}, each form's kind the kind
    of its writer (command, item or hand), and of each form with frontmatter
    its kinds, the type of id of each, and its required fields; --check prints
    nothing and exits 0 unless a form is written by hand, which it names,
    exiting 1.
  - annotate [<adapter contract> ...] [--check] writes under each operation
    of each adapter contract the requirements that govern it; --check writes
    nothing and exits 1 naming each stale contract (adapter_annotate).
  - catalogue entry <rules|constructs>#<code> [--purpose P] [--item b<n>]
    writes the entry's table in grammar/catalogue-entries.toml under --root
    (its purpose; the item it came by, or, once it has one, an item that
    changed it) and its lines in the catalogue file when it holds the entry
    (model_catalogue_write); an entry of no rule of model.lp or spec lexicon
    --check, or of no construct, is refused, naming it.
  - prepare --contract <version> prints this bounded context's contract at
    the version, in the contract form (contract.toml: its objects, its
    operations with their parameters, outcomes, reasons, governing
    requirements and properties, its events with their properties), writes
    nothing and exits 0 (contract_form).
  - publish [--version <version>] keeps this bounded context's contract at
    the version (by default the published one's last number one more, past
    each version kept, else 1.0.0) as .shop/contracts/<version>/contract.toml,
    published, and sets every contract published before it superseded, in one commit; a
    version kept already, or a requirement that does not conform to the
    language reference, is refused, naming it (contract_publish).
  - fetch [--version <version>] prints the contract kept as published, or the
    one kept at the version, writing nothing; a version no contract is kept
    at is refused, naming it (contract_publish).
  - obtain <bounded context> [--version <version>] keeps the upstream's
    contract kept as published (or the one at the version), read off its
    folder of the same shop, else its GitHub repository (its `github:` under
    ## Upstreams), registered with
    the contract registry for each adapter spec whose providers: name it
    (at the version it pins the provider at, when it pins one), which the
    shop-folder adapter keeps as adapters/<name>/provider/<upstream's id
    path>/<version>/contract.toml, a commit each, keeping no context
    request; an upstream with no contract, or that no adapter spec has as
    its provider, is refused, naming it, and a registration the registry
    refuses names the adapter spec (contract_obtain).
  - coupling prints each coupling between the modules of the domain model,
    most first: the module depended on and the module that depends on it, the
    counts of the first one's words the other's vocabulary borrows, of the
    elements its model refers to, of the requirements that use its words and of the imports of its Python
    files by the other's (the modules' files declared in .shop/modules.toml),
    and each of them; --json gives them as the envelope's content
    {"couplings": [{"module", "by", "words", "elements", "requirements",
    "imports", "homonyms"}]}, a homonym a word both define for an element of
    their own, counted in none (spec_coupling, spec_coupling_imports).
  - derive <aggregate> prints each requirement the structure of the aggregate
    gives, by name, basis and text, and derive --use-case <service>.<operation>
    each the use case gives; one the domain model does not declare is refused,
    naming it (spec_derive, spec_derive_cli).
  - compose <line form> prints the requirement the form's slots (JSON) give
    and its logical form, writing nothing; a slot that holds nothing it
    accepts is refused, naming it and every element it accepts (spec_compose).
  - slots <line form> lists each slot of the form (JSON, {} for an empty one)
    with whether it is optional or required and every element it accepts, a
    slot the form fills narrowing those after it, a response's service to the
    verbs of its own operations and of none (spec_compose_slots).
  - restates [--json] [<capability>] exits 0 when every 0.29 id (of the
    capability, or of every one) is restated by a group, dropped, or moved
    (a move into a codified capability must be restated there; one into an
    uncodified capability is pending), and 1 otherwise, printing each id that
    is missing or pending.
"""
