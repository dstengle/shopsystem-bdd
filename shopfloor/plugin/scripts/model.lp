% model.lp: the graph of design model v5, in clingo; docs/reference/design-model.md explains its kinds, edges and rules.
%
% v5 is v4 fitted to the domain model; the changes from v4 are the GF conversion design's §7.1 (C1-C32) and its rule
% codes §7.2, each with one meaning. "C<n>" below names the change a clause makes. Facts come from `model facts`, which
% reads a repository's files. Every v_ relation must be empty; w_ relations are warnings.
% Each shown relation has one plain label, label("<code>", "<label>"), written beside its rule and only here;
% `model check` and `model rules` read them from the solve (design-model-check r2, r65).
% Below each label, `% fail <code>: <facts>` gives facts the rule fires on and `% pass <code>: <facts>` facts it
% does not: `model rules --write` solves each pair and writes them into the rule catalogue grammar/rules.md.
% The requirement language (GF parse, `model logic`) is outside this file: it joins the graph by the facts parsed/unparsed/
% ambiguous, member_of, in(G, C), generates and restates (C29). Rules over facts the codified reader emits are
% `#defined` and silent until it emits them. A file without `language: codified-1` or `codified-2` is not read: it is v_p0,
% and so is a capability file in `codified-1`, the old language (b160).

% ---------------------------------------------------------------- inputs
#defined node/2.      #defined narrator/2.   #defined group/2.     #defined external/1.
#defined status/2.    #defined ikind/2.      #defined wkind/2.     #defined priority/2.
#defined summary/2.   #defined revisit_signal/2.   #defined fileset/2.   #defined escalation/2.
#defined req_id/3.    #defined retired_id/2.
#defined orders/2.    #defined in/2.         #defined seam/3.      #defined pattern/2.
#defined pins/3.      #defined has_req/2.    #defined rests_on/2.
#defined supersedes/2.   #defined serves/2.  #defined using/3.     #defined source/2.
#defined part_of/2.   #defined of_job/2.     #defined enters/2.    #defined crosses/2.
#defined resolution/2.   #defined at/2.
#defined argues/2.    #defined adds/2.       #defined changes/2.   #defined removes/2.
#defined under/2.     #defined for/2.        #defined accepts/2.   #defined check/2.
#defined blocked_by/2.   #defined wi_depends/2.   #defined about/2.
#defined asker/2.     #defined req_part_of/2.   #defined req_source/2.  #defined fulfils/2.
#defined date/2.      #defined foreign/1.   #defined cited/1.
#defined req_thread/1.   #defined req_raised_for/2.   #defined req_issue/1.
#defined upstream/2.  #defined line/3.       #defined outcome/3.   #defined resolution_of_line/2.   % a request (C20)
#defined authored_depends_on/2.   % the parse of "CAP depends on X" (v4)
#defined age/2.                   % days since an initiative or a request was dated
#defined tier/2.   #defined enforced_test/2.   #defined enforced_req/2.   % a decision's tier (decision-tiers D2)
#defined route/2.  #defined decision_rests_on/2.   % a decision's verified_by and the ids it rests on (decision-tiers r11, r12)
% the glossary: terms of spec/index.md and of each capability's Terms (C8, C27)
#defined term_of/2.               % term_of(T, Ctx): term T is a term of bounded-context Ctx
#defined avoid/2.                 % avoid(T, W): term T's entry lists word W after `Not:`
#defined glossary_entry/3.        % glossary_entry(T, N, W): glossary bullet N writes term T as word W
#defined mentions/2.              % mentions(X, W): X (prose, a requirement or a scenario) contains W
#defined typed/1.                 % typed(Ctx): Ctx's index is codified, so its glossary is typed
#defined category/2.              % category(T, Cat): actor, kind, attribute, value, relation, event, resource, condition
#defined value_of/3.              % value_of(V, K, A): value V belongs to attribute A of kind K
#defined linearises/2.            % linearises(T, Words): term T is written Words in the grammar
#defined frameless/1.             % frameless(T): verb T's entry gives no frame that reads (spec_frames)
#defined relational/1.            % relational(T): condition T's definition names another kind with `the`
% the domain contract: the domain model, the vocabulary naming its elements, the records policy (model_domain)
#defined model_problem/2.         % model_problem(S, Why): the domain model breaks its own rules at S (domain_model_check)
#defined row_twice/2.             % row_twice(S, Why): an object of the domain model declares one relation row twice at S
#defined elementless/2.  #defined unresolved/2.  #defined named_twice/2.  #defined retired_import/2.  #defined misfit/2.
#defined unnamed_object/2.  #defined location_definition/2.  #defined unseen_id_form/2.  #defined unrevised_term/2.   % spec_term_drift (i1682)
#defined interface_word/2.  #defined specifies_pages/1.   % interface_word(Q, W): Q uses the interface word W, which spells no element of the domain model; specifies_pages(C): C specifies the pages service (spec_interface_words, i1803)
#defined foreign_term/3.          % foreign_term(Q, W, Why): Q uses W, a word of no vocabulary layer its module reads
#defined adapter_problem/3.       % adapter_problem(Code, S, Why): the CLI contract breaks Code at S (adapter_cli_check)
#defined contract_op/2.  #defined op_holds/3.   % an adapter contract C holds the operation O, which holds the requirement Q (adapter_annotate)
% the lines against the model (model_domain_lines; v_m2-v_m7, v_m9)
#defined operation/1.  #defined op_param/2.  #defined valued/2.  #defined param_value/3.  #defined op_by/2.
#defined actor_kind/2.  #defined op_reason/2.  #defined lifecycle/2.  #defined transition/4.  #defined op_module/2.  #defined obj_module/2.
#defined requester/3.  #defined req_param/3.  #defined req_value/4.  #defined states_reason/3.
#defined sets/5.  #defined sets_from_any/4.
#defined asks/3.  #defined op_object/2.  #defined on_refusal/2.     % a response's request (b543)
% the bound check (model_bound; v_pb1-v_pb4, b549)
% the graph declarations (model_graphs; v_graph_undeclared, v_graph_twice, v_graph_no_operation, i1260)
#defined graph_decl/2.  #defined joins/2.  #defined node_binding/2.    % graph_decl(D, O): D declares O's graph; joins(G, O): G's graph: line names O
#defined run_ending/2.  #defined ending_rationale/2.  #defined on_any_refusal/2.  #defined on_refused_thing/3.    % run_ending(B, R): the node binding B names the refusal reason R as one that ends the run, ending_rationale(B, R): with why; on_any_refusal(Q, O): Q is on every refusal of O, on_refused_thing(Q, O, R): on its refusal with the thing R (model_bound)
% the aggregates and the use cases (domain_model_aggregates; v_aggregate_*, v_use_case_*, i1598): A holds the element E; U carries out O
#defined aggregate_holds/2.  #defined use_case/2.  #defined use_case_adds/2.  #defined use_case_removes/2.  #defined use_case_reads/2.  #defined model_element/1.
% aggregate_root(A, R): A is named after R; says_derived(Q, D): Q has the logical form of the derived requirement D (spec_derive, i1599)
#defined aggregate_root/2.  #defined says_derived/2.
% derived_for(D, O): the derived requirement D is of the operation O; derived_unparsed(D, Why): D has no parse (i1600)
#defined derived_for/2.  #defined derived_unparsed/2.
#defined derives/2.               % derives(D, S): scenario S is that of the derived requirement D, in its capability's feature (i1607)
#defined port_op/1.  #defined outcome/3.  #defined outcome_reason/2.  #defined port_line/1.  #defined core_line/1.
#defined on_outcome/3.  #defined denies/3.  #defined supports/2.  #defined on_reply/3.  #defined on_reason/3.
% the product check (model_product, b643): the product file's jobs, actors, subdomains and contexts, and each job's trace
#defined pjob/1.  #defined pjob_actor/2.  #defined pneeds/2.  #defined held_by/2.  #defined here/1.  #defined psub/1.
#defined psub_serves/2.  #defined psub_type/2.  #defined hosted/1.  #defined addresses/2.  #defined plays/2.  #defined triggers_as/2.  #defined served_here/1.
#defined job_reaches/2.  #defined job_reaches_context/2.
#defined cites_record/2.          % cites_record(I, R): item I's source: names the record R
#defined new_item/1.              % new_item(I): item I came after the records policy
#defined held/1.                  % held(X): X is an item or a batch whose file this repository holds (shop_ids)
#defined old_initiative/1.        % old_initiative(X): X is the id of an initiative of the old system's frozen queue
% the codified spec (C3, C5-C7, C26, C28)
#defined member_of/2.             % member_of(Q, Q): requirement Q stands under its own heading
#defined generates/2.             % generates(Q, S): scenario S is generated from requirement Q
#defined restates/2.              % restates(Q, Old): Q replaces the 0.29 id Old, written <cap>#r<n>@0.29
#defined u_id/2.                  % u_id(U, N): universal condition U is [U<n>]
#defined codified/1.              % codified(C): C's file is language: codified-1
#defined uncodified/1.            % uncodified(F): spec file F has no language: codified-1 or codified-2
#defined logic_only/1.            % logic_only(Q): Q has no Steps linearisation, so no scenario
#defined parsed/1.  #defined unparsed/2.  #defined ambiguous/1.
#defined given_unparsed/2.        % given_unparsed(Q, Line): a line of Q's given block does not parse in Steps
#defined given_condition/2.       % given_condition(Q, Line): a line of Q's given block that is not example data
#defined old_ref/1.               % old_ref(R): R is a 0.29 id <cap>#r<n>@0.29, resolved through spec/restated.json

% ---------------------------------------------------------------- §1 kinds (C1, C3, C7, C8, C10, C21, C23)
standing("product-vision").  standing("job").  standing("bounded-context").  standing("context-seam").
standing("capability").  standing("requirement").  standing("scenario").
standing("design-decision").  standing("term").  standing("universal-condition").
root_kind("initiative").  root_kind("job-thread").                                         % C23
part("job-proposal").  part("map-proposal").  part("vision-proposal").  part("map-escalation").
part("capability-proposal").  part("glossary-proposal").  part("work-item").
proposal("capability-proposal").  proposal("glossary-proposal").                          % C10: proposal's sorts
record("observation").  record("measurement").  record("review-finding").
record("decision-argument").  record("initiative-archive").  record("design").  record("analysis").   % C21
origin("observation").  origin("measurement").  origin("review-finding").

% ---------------------------------------------------------------- §3 derivations
unit(Q)               :- member_of(Q, Q).                  % a requirement, a member of itself (i1759)
unit_of(Q, C)         :- member_of(Q, Q), in(Q, C).
has_req(C, Q)         :- member_of(Q, G), in(G, C), unit(G).                               % C5
depends_on(C, D)      :- using(C, _, D).
cap_of_wi(W, C)       :- under(W, C).
cap_of_wi(W, C)       :- for(W, W2), cap_of_wi(W2, C).
top(P, I)             :- part_of(P, I), node(I, K), root_kind(K).
top(P, I)             :- part_of(P, P2), top(P2, I).
root(P, I)            :- top(P, I), node(I, "initiative").
% A capability-proposal is closed at `formulated`, a glossary-proposal at `approved` (r123), any part at
% `withdrawn` (r58); `merged` closes only the product proposals (C11).
closed(P)             :- status(P, S), S = ("merged"; "built"; "delivered"; "ruled"; "green"; "refused"), not node(P, "capability-proposal").
closed(P)             :- status(P, "formulated").
closed(P)             :- status(P, "approved"), node(P, "glossary-proposal").
closed(P)             :- status(P, "withdrawn").

has_part_of(P)  :- part_of(P, _).        has_top(P)     :- top(P, _).
has_about(R)    :- about(R, _).          has_narrator(C) :- narrator(C, _).
has_cap(W)      :- cap_of_wi(W, _).      has_check(W)   :- check(W, _).
has_accepts(W)  :- accepts(W, _).        % C17: a requirement
has_summary(D)  :- summary(D, _).        has_req_id(Q)  :- req_id(Q, _, _).
generated(S)    :- generates(_, S).      has_scenario(G) :- generates(G, _).
standing_alone(Q) :- member_of(Q, _).
has_u_id(U)    :- u_id(U, _).
has_category(T) :- category(T, _).       has_value_of(V) :- value_of(V, _, _).
pinned(X, Y)    :- pins(X, Y, _).        using_any(C, D) :- using(C, _, D).
is_standing(X)  :- node(X, K), standing(K).
nonstanding(X)  :- node(X, _), not is_standing(X).
nonorigin(X)    :- node(X, K), not origin(K).

% ---------------------------------------------------------------- §4 integrity constraints
% 1 (needs) is retired in v4 (C22).
% 2. standing edges only between standing artifacts, one clause per relation
label("v2", "a standing edge touches something that is not standing").
% fail v2: node("c","capability"). node("i","initiative"). serves("c","i").
% pass v2: node("c","capability"). node("j","job"). serves("c","j").
v2(C, J) :- serves(C, J),       nonstanding(C).    v2(C, J) :- serves(C, J),       nonstanding(J).
v2(C, D) :- using(C, _, D),     nonstanding(C).    v2(C, D) :- using(C, _, D),     nonstanding(D).
v2(C, D) :- rests_on(C, D),     nonstanding(C).    v2(C, D) :- rests_on(C, D),     nonstanding(D).
v2(C, Q) :- has_req(C, Q),      nonstanding(C).    v2(C, Q) :- has_req(C, Q),      nonstanding(Q).
v2(Q, G) :- member_of(Q, G),    nonstanding(Q).    v2(Q, G) :- member_of(Q, G),    nonstanding(G).
v2(G, S) :- generates(G, S),    nonstanding(G).    v2(G, S) :- generates(G, S),    nonstanding(S).
v2(A, B) :- supersedes(A, B),   nonstanding(A).    v2(A, B) :- supersedes(A, B),   nonstanding(B).
v2(A, B) :- pins(A, B, _),      nonstanding(A).    v2(A, B) :- pins(A, B, _),      nonstanding(B).
v2(V, J) :- orders(V, J),       nonstanding(V).    v2(V, J) :- orders(V, J),       nonstanding(J).
v2(C, X) :- in(C, X),           nonstanding(C).    v2(C, X) :- in(C, X),           nonstanding(X).
v2(R, X) :- seam(R, X, _),      nonstanding(R).    v2(R, X) :- seam(R, X, _),      nonstanding(X).
v2(R, X) :- seam(R, _, X),      nonstanding(X).

% 3. a resolution names a requirement (never a scenario), and the spec has it (§7.2: v4's and the live clause, one rule)
label("v3", "a request's resolution names something that is not a requirement of the spec").
% fail v3: node("q","request"). resolution("q","s"). node("s","scenario").
% pass v3: node("q","request"). resolution("q","r"). node("r","requirement").
v3(Q, R) :- resolution(Q, R), not node(R, "requirement"), not old_ref(R).      % a 0.29 id is history (§13.4)

label("v4", "a depends_on that no using gives").
% fail v4: authored_depends_on("c","d").
% pass v4: authored_depends_on("c","d"). using("c","i","d").
v4(C, D) :- authored_depends_on(C, D), not using_any(C, D).
label("v5", "a using against the pin").
% fail v5: using("c","i","d"). in("c","x"). in("d","y").
% pass v5: using("c","i","d"). in("c","x"). in("d","y"). pins("x","y","1.0").
v5(C, D) :- using(C, _, D), in(C, X), in(D, Y), X != Y, not pinned(X, Y).
label("v6", "a crossing names no seam").
% fail v6: crosses("t","m").
% pass v6: crosses("t","m"). node("m","context-seam").
v6(T, R)  :- crosses(T, R), not node(R, "context-seam").
label("v6b", "a job-thread is mapped with a crossing that names no seam").
% fail v6b: status("t","mapped"). crosses("t","m").
% pass v6b: status("t","mapped"). crosses("t","m"). node("m","context-seam").
v6b(T)    :- status(T, "mapped"), crosses(T, R), not node(R, "context-seam").

% 7. a request between two contexts is across a seam between them (§7.2: v4's); judged once the repository maps
% seams, as w_unserved_cap is once it maps jobs. upstream names no client (v7c).
label("v7", "a request between two contexts is across no seam between them").
% fail v7: node("m","context-seam"). asker("q","a"). upstream("q","b").
% pass v7: node("m","context-seam"). seam("m","a","b"). asker("q","a"). upstream("q","b").
maps_seams :- node(_, "context-seam").
across_seam(X, Y) :- seam(_, X, Y).     across_seam(X, Y) :- seam(_, Y, X).
v7(Q) :- asker(Q, X), upstream(Q, Y), X != Y, X != "internal", not product_asker(Q), not across_seam(X, Y), maps_seams.
product_asker(Q) :- asker(Q, X), X = "product".
product_asker(Q) :- asker(Q, X), X >= "product/", X < "product0".   % "product/<path>"
standing_edge(U, D) :- using(U, _, D).
label("v7c", "an upstream names a downstream client").
% fail v7c: in("u","x"). in("d","y"). pins("y","x","1.0"). using("u","i","d").
% pass v7c: in("u","x"). in("d","y"). pins("x","y","1.0"). using("u","i","d").
v7c(U, D) :- in(U, X), in(D, Y), pins(Y, X, _), standing_edge(U, D).


label("v10a", "a source that is not an origin").
% fail v10a: source("i","j"). node("j","job").
% pass v10a: source("i","o"). node("o","observation").
v10a(I, R) :- source(I, R), nonorigin(R).
v10a(I, R) :- source(I, R), not node(R, _).          % a source naming nothing is not an origin
label("v10b", "a record is about nothing").
% fail v10b: node("r","design").
% pass v10b: node("r","design"). about("r","c"). node("c","capability").
v10b(R)    :- node(R, K), record(K), not has_about(R).
label("v10c", "a record is about something that is not standing").
% fail v10c: about("r","b9").
% fail v10c: about("r","q"). node("q","request").
% pass v10c: about("r","c"). node("c","capability").
% pass v10c: about("r","b3"). held("b3").
% pass v10c: about("r","i1"). old_initiative("i1").
v10c(R)    :- about(R, A), not is_standing(A), not held(A), not old_initiative(A).   % checking r222, r223 (i1667)

label("v11", "a capability without exactly one narrator").
% fail v11: node("c","capability").
% pass v11: node("c","capability"). narrator("c","a client").
v11(C) :- node(C, "capability"), not has_narrator(C).
v11(C) :- narrator(C, N1), narrator(C, N2), N1 != N2.

label("v12a", "a decision has no summary").
% fail v12a: node("d","design-decision").
% pass v12a: node("d","design-decision"). summary("d","s").
v12a(D) :- node(D, "design-decision"), not has_summary(D).
sup_tc(A, B) :- supersedes(A, B).
sup_tc(A, C) :- sup_tc(A, B), supersedes(B, C).
label("v12b", "a supersedes cycle").
% fail v12b: supersedes("a","b"). supersedes("b","a").
% pass v12b: supersedes("a","b").
v12b(D) :- sup_tc(D, D).

label("v13", "a revisit signal no one reads").
% fail v13: revisit_signal("d","m").
% pass v13: revisit_signal("d","m"). node("m","measurement").
v13(D) :- revisit_signal(D, Sig), Sig != "requests", not node(Sig, "measurement").

% 15. ids: present, unique within the capability, never reused (C26)
label("v15a", "a requirement has no id").
% fail v15a: node("q","requirement").
% pass v15a: node("q","requirement"). req_id("q","c",1).
v15a(Q)     :- node(Q, "requirement"), not has_req_id(Q).
label("v15b", "two requirements share an id").
% fail v15b: req_id("q1","c",1). req_id("q2","c",1).
% pass v15b: req_id("q1","c",1). req_id("q2","c",2).
v15b(Q1,Q2) :- req_id(Q1, C, N), req_id(Q2, C, N), Q1 < Q2.
label("v15c", "a retired id is used again").
% fail v15c: req_id("q","c",1). retired_id("c",1).
% pass v15c: req_id("q","c",2). retired_id("c",1).
v15c(Q)     :- req_id(Q, C, N), retired_id(C, N).
label("v15d", "a requirement id outside its capability").
% fail v15d: req_id("q","c",1).
% pass v15d: req_id("q","c",1). member_of("q","q"). in("q","c").
v15d(Q, C)  :- req_id(Q, C, _), not has_req(C, Q).
label("v15h", "a universal condition has no id, or shares one").
% fail v15h: node("u","universal-condition").
% pass v15h: node("u","universal-condition"). u_id("u",1).
v15h(U)     :- node(U, "universal-condition"), not has_u_id(U).
v15h(U)     :- u_id(U, N), u_id(U2, N), U != U2.
label("v15i", "an id is used again: retired, or added though live").
% fail v15i: adds("p","q"). status("p","drafted"). member_of("q","q"). in("q","c"). codified("c").
% pass v15i: adds("p","q"). status("p","formulated"). member_of("q","q"). in("q","c"). codified("c").
v15i(X)     :- adds(P, X), status(P, S), S = ("drafted"; "awaiting-answer"), member_of(X, X), in(X, C), codified(C).
label("v15m", "a given line is not example data").
% fail v15m: given_condition("q","a work-item that is drafted").
% pass v15m: req_id("q","c",1).
v15m(G, L)  :- given_condition(G, L).

% scenarios: one per requirement, generated (C4, C6, C28)
label("v_s1", "a scenario names no requirement and no derived requirement").
% fail v_s1: node("s","scenario").
% pass v_s1: node("s","scenario"). generates("q","s").
v_s1(S) :- node(S, "scenario"), not generated(S), not derives(_, S).
label("v_s2", "a scenario is generated from more than one requirement").
% fail v_s2: generates("q1","s"). generates("q2","s").
% pass v_s2: generates("q1","s").
v_s2(S) :- generates(G1, S), generates(G2, S), G1 != G2.
label("v_s3", "a requirement has no scenario").
% fail v_s3: member_of("q","q"). in("q","c").
% pass v_s3: member_of("q","q"). in("q","c"). generates("q","s").
v_s3(Q) :- unit(Q), in(Q, C), not has_scenario(Q), not logic_only(Q), not group(C, "guarantees").
label("v_s4", "a requirement of a codified capability stands under no heading of its own, or under two").
% fail v_s4: req_id("q","c",1). codified("c").
% pass v_s4: req_id("q","c",1). codified("c"). member_of("q","q").
v_s4(Q) :- req_id(Q, C, _), codified(C), not standing_alone(Q).
v_s4(Q) :- member_of(Q, G1), member_of(Q, G2), G1 != G2.

% 19. done-ness of a job-thread and a request (the initiatives' rules went with the frozen queue: plan 9, D16)
label("v_d2", "a built job-thread has a request not delivered").                            % §7.2: v4's
% fail v_d2: node("t","job-thread"). status("t","built"). node("q","request"). req_part_of("q","t").
% pass v_d2: node("t","job-thread"). status("t","built"). node("q","request"). req_part_of("q","t"). status("q","delivered").
v_d2(T) :- status(T, "built"), node(T, "job-thread"), req_part_of(Q, T), node(Q, "request"), not status(Q, "delivered").
label("v_d4", "a delivered request has an accepted line its resolution does not name").
% fail v_d4: status("q","delivered"). outcome("q",1,"accepted"). line("q",1,"x").
% pass v_d4: status("q","delivered"). outcome("q",1,"accepted"). line("q",1,"x"). resolution_of_line("q",1).
v_d4(Q, N) :- status(Q, "delivered"), outcome(Q, N, "accepted"), line(Q, N, _), not resolution_of_line(Q, N).

% decision tiers (decision-tiers r2, r3, r6; plan 6 D4): a check decision names a test, a requirement decision a
% requirement, and an accepted decision supersedes none still accepted. A proposed superseder fires nothing.
has_test(D) :- enforced_test(D, _).
has_req_entry(D) :- enforced_req(D, _).
label("v_d6", "a check decision names no test").
% fail v_d6: tier("d","check").
% pass v_d6: tier("d","check"). enforced_test("d","tests/scripts/test_x.py").
v_d6(D) :- tier(D, "check"), not has_test(D).
label("v_d7", "a requirement decision names no requirement").
% fail v_d7: tier("d","requirement").
% pass v_d7: tier("d","requirement"). enforced_req("d","c#r1").
v_d7(D) :- tier(D, "requirement"), not has_req_entry(D).
label("v_d8", "an accepted decision supersedes one still accepted").
% fail v_d8: supersedes("n","o"). status("n","accepted"). status("o","accepted").
% pass v_d8: supersedes("n","o"). status("n","accepted"). status("o","superseded").
v_d8(Old, New) :- supersedes(New, Old), status(New, "accepted"), status(Old, "accepted").

% verification routes (decision-tiers r11, r12; b129): a decision's verified_by names scenario, check, judgement or
% monitor, and a decision in force that rests on a universal condition with one of them routes it.
route_name("scenario"). route_name("check"). route_name("judgement"). route_name("monitor").
label("v_d9", "a decision names a verification route outside the four").
% fail v_d9: route("d","sampling").
% pass v_d9: route("d","check").
v_d9(D, R) :- route(D, R), not route_name(R).
routed(U) :- decision_rests_on(D, U), route(D, R), route_name(R), not status(D, "superseded"), not status(D, "rejected").
% a decision rests only on universal conditions (decisions r31, b172): an id of a node of another kind under rests_on
label("v_d10", "a decision rests on what is no universal condition").
% fail v_d10: decision_rests_on("d","e"). node("e","design-decision").
% pass v_d10: decision_rests_on("d","u"). node("u","universal-condition").
v_d10(D, F) :- decision_rests_on(D, F), node(F, K), K != "universal-condition".

% 16-18. requests (r113, r115, r117, r121).
label("v17", "a request that is part of no job-thread, cites no origin and is raised for no request").
% fail v17: node("q","request").
% pass v17: node("q","request"). req_source("q","o"). node("o","observation").
in_thread(Q)    :- req_part_of(Q, T), node(T, "job-thread").
in_thread(Q)    :- req_thread(Q).
cites_origin(Q) :- req_source(Q, O), node(O, K), origin(K).
% a request another context asked of this one on its thread cites the thread as its origin (checking r218)
cites_origin(Q) :- req_issue(Q).
raises_a_request(Q) :- req_raised_for(Q, _).
v17(Q) :- node(Q, "request"), not in_thread(Q), not cites_origin(Q), not raises_a_request(Q).
label("v18d", "an id of a kind kept in .shop/work/ with another context's path, other than the request a request is raised for").
% fail v18d: foreign("request/a/b/c/q1").
% pass v18d: foreign("request/a/b/c/q1"). req_raised_for("q","request/a/b/c/q1").
raised_for_any(R) :- req_raised_for(_, R).
v18d(X) :- foreign(X), not raised_for_any(X).

% ---------------------------------------------------------------- terms (C8, C27)
% A requirement is in its capability's context; a scenario in its requirement's. A scenario that names
% neither (one of a derived requirement, or one v_s1 reports) is read in the repository's own, the one bounded-context.
ctx_of(Q, X) :- has_req(C, Q), in(C, X).
ctx_of(S, X) :- generates(G, S), in(G, C), in(C, X).
ctx_of(S, X) :- node(S, "scenario"), not generated(S), node(X, "bounded-context").
label("v_t1", "a word the glossary avoids").
% fail v_t1: node("s","scenario"). node("x","bounded-context"). term_of("t","x"). avoid("t","job"). mentions("s","job").
% pass v_t1: node("s","scenario"). node("x","bounded-context"). term_of("t","x"). avoid("t","job"). mentions("s","work-item").
v_t1(X, W, T) :- mentions(X, W), avoid(T, W), term_of(T, Ctx), ctx_of(X, Ctx).
label("v_t2", "a term has two entries, other than the senses of one verb or of one attribute word").
% fail v_t2: glossary_entry("t",1,"thing"). glossary_entry("t",2,"thing"). senses("u").
% pass v_t2: glossary_entry("t",1,"thing"). glossary_entry("t",2,"thing"). senses("t").
v_t2(T)       :- glossary_entry(T, N1, _), glossary_entry(T, N2, _), N1 < N2, not senses(T).   % a verb's senses (v_t15), an attribute's of other kinds (b538)
label("v_t3", "an avoided word is a term").
% fail v_t3: term_of("t","x"). avoid("t","job"). term_of("t2","x"). glossary_entry("t2",3,"job").
% pass v_t3: term_of("t","x"). avoid("t","job"). term_of("t2","x"). glossary_entry("t2",3,"task").
v_t3(W)       :- avoid(T, W), term_of(T, Ctx), glossary_entry(T2, _, W), term_of(T2, Ctx).
label("v_t4", "a term of a typed glossary does not name its part of speech").
% fail v_t4: node("t","term"). term_of("t","x"). typed("x").
% pass v_t4: node("t","term"). term_of("t","x"). typed("x"). category("t","kind").
v_t4(T)       :- node(T, "term"), term_of(T, Ctx), typed(Ctx), not has_category(T).
label("v_t5", "a value names no attribute, or more than one").
% fail v_t5: node("v","term"). category("v","value").
% pass v_t5: node("v","term"). category("v","value"). value_of("v","k","a").
v_t5(V)       :- category(V, "value"), not has_value_of(V).
v_t5(V)       :- value_of(V, K1, A1), value_of(V, K2, A2), (K1, A1) < (K2, A2).
label("v_t6", "a term is written as another term is, or as a word the grammar spells itself").
% fail v_t6: linearises("t1","x y"). linearises("t2","x y").
% pass v_t6: linearises("t1","x y"). linearises("t2","x z").
v_t6(T1, T2)  :- linearises(T1, L), linearises(T2, L), T1 < T2.
v_t6(T, "the grammar spells it itself") :- spelled(T).     % a pack's verb no entry keeps beside its own (b847)
label("v_t10", "two relation rows give one (from, word, to)").
% fail v_t10: row_twice("mailbox.holds","the relation row conversation in mailbox is declared 2 times").
% pass v_t10: typed("ctx").
v_t10(S, Why) :- row_twice(S, Why).     % a model object's row declared twice (domain_model_check, i1701)
label("v_t11", "a verb's entry gives no frame: the kinds of its subject and object, or that it takes no object").
% fail v_t11: frameless("write").
% pass v_t11: category("write","event").
v_t11(T)      :- frameless(T).
label("v_t12", "a condition names another kind with `the`: a relation between two kinds is a verb").
% fail v_t12: relational("owned").
% pass v_t12: category("owned","condition").
v_t12(T)      :- relational(T).
label("v_t13", "a verb's Frame: does not read as its subject, the verb and the kinds it takes").
% fail v_t13: misframed("write","the object stage is no kind").
% pass v_t13: category("write","event").
v_t13(T, Why) :- misframed(T, Why).
label("v_t14", "a verb's entry says neither state nor action").
% fail v_t14: aspectless("write").
% pass v_t14: category("write","event").
v_t14(T)      :- aspectless(T).
label("v_t15", "two senses of one verb, two entries or an entry and a pack's it redefines, take in every slot the same kind or one kind under the other").
% fail v_t15: senses("name"). overlapping("name").
% pass v_t15: senses("name").
v_t15(T, "two entries")  :- overlapping(T).
v_t15(T, P)   :- overlaps_pack(T, P).     % a verb kept beside the pack P's sense of it (b847)
label("v_t16", "a term an imported pack defines too has no `Redefines:` naming the pack").
% fail v_t16: unmarked("t1","cli").
% pass v_t16: category("t1","kind").
v_t16(T, P)   :- unmarked(T, P).
label("w_value_kind", "an attribute does not say whether its values are adjectives or nouns (Values (adjective): or Values (noun):)").
% fail w_value_kind: undeclared_values("status").
% pass w_value_kind: category("status","attribute").
w_value_kind(T) :- undeclared_values(T).
label("v_t17", "`spec/index.md` imports a pack that neither the plugin nor the bounded context has").
% fail v_t17: misimported("ctx","p1").
% pass v_t17: typed("ctx").
v_t17(C, P)   :- misimported(C, P).
label("v_t18", "a vocabulary entry names no element of the domain model").
% fail v_t18: elementless("note","spec/vocabulary/notes.md: no element").
% pass v_t18: category("note","kind").
v_t18(T, Why) :- elementless(T, Why).
label("v_t19", "a vocabulary entry names an element the domain model does not declare").
% fail v_t19: unresolved("shelf","spec/vocabulary/notes.md: object shelf").
% pass v_t19: category("shelf","kind").
v_t19(T, Why) :- unresolved(T, Why).
label("v_t20", "two entries of one vocabulary layer name one element, and neither is a form of the other").
% fail v_t20: named_twice("memo","spec/vocabulary/notes.md: note and memo both name object note").
% pass v_t20: category("memo","kind").
v_t20(T, Why) :- named_twice(T, Why).
label("v_t21", "a context with a domain model imports the retired pack cli: run `migrate upgrade`").
% fail v_t21: retired_import("ctx","cli").
% pass v_t21: typed("ctx").
v_t21(C, P)   :- retired_import(C, P).
label("v_t22", "a vocabulary entry's part of speech does not fit the element it names").
% fail v_t22: misfit("personal","spec/vocabulary/notes.md: the entry is an adjective, which names a value, not actor the person").
% pass v_t22: category("personal","condition").
v_t22(T, Why) :- misfit(T, Why).
label("w_unnamed_relation", "a relation of the domain model whose phrase stands for no preposition and that no vocabulary entry means").
% fail w_unnamed_relation: unnamed_relation("notes.note.counters","spec/modules/notes.md: the relation counters of note stands for no preposition and no vocabulary entry means it").
% pass w_unnamed_relation: category("counters","event").
w_unnamed_relation(R, Why) :- unnamed_relation(R, Why).
% drift between the vocabulary and the rest of the spec (spec_term_drift; checking r227-r230, i1682, i1699)
label("w_unnamed_object", "an object of the domain model that no noun or proper noun entry of the vocabulary and no imported pack's noun means").
% fail w_unnamed_object: unnamed_object("shelf","spec/modules/notes.md: the object shelf of the domain model has no noun or proper noun entry in the vocabulary and no imported pack's noun names it").
% pass w_unnamed_object: category("shelf","kind").
w_unnamed_object(O, Why) :- unnamed_object(O, Why).
label("w_location_definition", "a vocabulary entry whose definition says only where a file lives, nothing of what the thing is").
% fail w_location_definition: location_definition("shelf","spec/vocabulary/notes.md: the definition of shelf says only where a file lives, nothing of what shelf is").
% pass w_location_definition: category("shelf","kind").
w_location_definition(T, Why) :- location_definition(T, Why).
label("w_unseen_id_form", "a vocabulary entry whose definition names an id form that no id of the context follows").
% fail w_unseen_id_form: unseen_id_form("shelf","spec/vocabulary/notes.md: the definition of shelf names the id form z<n>, which no id follows").
% pass w_unseen_id_form: category("shelf","kind").
w_unseen_id_form(T, Why) :- unseen_id_form(T, Why).
label("w_unrevised_term", "a term a design-decision revises whose vocabulary entry was last written before the design-decision").
% fail w_unrevised_term: unrevised_term("shelf","spec/vocabulary/notes.md: the entry of shelf predates the design-decision 0001-shelves, which revises it").
% pass w_unrevised_term: category("shelf","kind").
w_unrevised_term(T, Why) :- unrevised_term(T, Why).
% the interface words of a requirement (spec_interface_words; checking r258-r260, i1803, i1837)
label("w_interface_word", "a requirement uses an interface word, a word that names a part of an interface or an act on one").
% fail w_interface_word: in("c#r1","c"). interface_word("c#r1","page").
% pass w_interface_word: in("c#r1","c"). interface_word("c#r1","page"). specifies_pages("c").
w_interface_word(Q, W) :- interface_word(Q, W), in(Q, C), not specifies_pages(C).
label("w_pages_interface_words", "a capability that specifies the pages service has requirements that use an interface word, given as their number").
% fail w_pages_interface_words: in("c#r1","c"). interface_word("c#r1","page"). specifies_pages("c").
% pass w_pages_interface_words: in("c#r1","c"). interface_word("c#r1","page").
w_pages_interface_words(C, N) :- specifies_pages(C), N = #count { Q : interface_word(Q, _), in(Q, C) }, N > 0.

% ---------------------------------------------------------------- the domain model (the domain contract, §5.5)
label("v_m1", "a requirement uses a word that names no element through the vocabulary its capability's module reads").
% fail v_m1: foreign_term("c#r1","finding","finding is a word of analysis, which the module notes does not read").
% pass v_m1: parsed("c#r1").
v_m1(Q, W, Why) :- foreign_term(Q, W, Why).
label("v_m8", "the domain model breaks its own rules: a relation to an undeclared object, a transition over an undeclared value, two operations of one name in a service, an event raised by no operation, a property that refers to an undeclared parameter, operation or event").
% fail v_m8: model_problem("note.carries","the relation carries of note names tag, which the model does not declare").
% pass v_m8: typed("ctx").
v_m8(S, Why)  :- model_problem(S, Why).
% the CLI contract spec/adapters/cli.toml checked both ways (scripts/adapter_cli_check.py; the domain contract, §6.1)
label("v_a1", "an operation of the domain model has no table in the CLI contract and is not unexposed").
% fail v_a1: adapter_problem("v_a1","notes.list","the operation notes.list has no table in spec/adapters/cli.toml").
% pass v_a1: typed("ctx").
v_a1(S, Why)  :- adapter_problem("v_a1", S, Why).
label("v_a2", "the CLI contract names an operation the model does not declare, or a parameter its operation does not declare").
% fail v_a2: adapter_problem("v_a2","notes.lists","spec/adapters/cli.toml names the operation notes.lists").
% pass v_a2: typed("ctx").
v_a2(S, Why)  :- adapter_problem("v_a2", S, Why).
label("v_a3", "the CLI contract names a command or an option the program's argparse lacks").
% fail v_a3: adapter_problem("v_a3","notes add --urgency","notes add has no option --urgency").
% pass v_a3: typed("ctx").
v_a3(S, Why)  :- adapter_problem("v_a3", S, Why).
label("v_a4", "a command or an option of the program's argparse is named by no table of the CLI contract and is not cli-only").
% fail v_a4: adapter_problem("v_a4","notes export","no operation of spec/adapters/cli.toml names the command 'notes export'").
% pass v_a4: typed("ctx").
v_a4(S, Why)  :- adapter_problem("v_a4", S, Why).
% each operation of an adapter contract holds the requirements that govern it, those whose trigger requests it
% (scripts/adapter_annotate.py; `spec annotate` writes them, checking r48-r51)
label("v_a5", "an operation of an adapter contract does not hold a requirement that governs it: run spec annotate").
% fail v_a5: contract_op("spec/adapters/cli.toml","notes.add"). requester("c#r1","notes.add","the person").
% pass v_a5: contract_op("spec/adapters/cli.toml","notes.add"). requester("c#r1","notes.add","the person"). op_holds("spec/adapters/cli.toml","notes.add","c#r1").
v_a5(O, Q)    :- contract_op(C, O), requester(Q, O, _), not op_holds(C, O, Q).
v_a5(O, D)    :- contract_op(C, O), derived_for(D, O), not op_holds(C, O, D).   % by its own name (i1600)
label("v_a6", "an operation of an adapter contract holds a requirement that does not govern it: run spec annotate").
% fail v_a6: op_holds("spec/adapters/cli.toml","notes.add","c#r1"). requester("c#r1","notes.list","the person").
% pass v_a6: op_holds("spec/adapters/cli.toml","notes.add","c#r1"). requester("c#r1","notes.add","the person").
v_a6(O, Q)    :- op_holds(_, O, Q), not requester(Q, O, _), not derived_for(Q, O).
% the catalogues as specification artifacts (scripts/model_catalogue.py, b370): a requirement names a rule by an
% entry of the rule catalogue, and each entry of the rule and the construct catalogues says what it is for and the
% delivered items it came by and was changed by
label("v_c1", "a requirement names a rule the rule catalogue has no entry of").
% fail v_c1: rule_catalogue("grammar/rules.md"). catalogued_rule("v2"). cites_rule("c#r1","v_zz").
% pass v_c1: rule_catalogue("grammar/rules.md"). catalogued_rule("v2"). cites_rule("c#r1","v2").
v_c1(Q, C)    :- cites_rule(Q, C), rule_catalogue(_), not catalogued_rule(C).
label("v_c2", "a catalogue entry has no purpose").
% fail v_c2: node("grammar/rules.md#v2","catalogue-entry").
% pass v_c2: node("grammar/rules.md#v2","catalogue-entry"). purpose("grammar/rules.md#v2").
v_c2(E)       :- node(E, "catalogue-entry"), not purpose(E).
label("v_c3", "a catalogue entry mentions no item and no release: no Since: or Changed: names an item or a section of CHANGELOG.md").
% fail v_c3: node("grammar/rules.md#v2","catalogue-entry").
% pass v_c3: node("grammar/rules.md#v2","catalogue-entry"). entry_release("grammar/rules.md#v2","0.31.0").
v_c3(E)       :- node(E, "catalogue-entry"), not entry_item(E, _), not entry_release(E, _).
label("v_c4", "a catalogue entry mentions an item that is neither delivered nor in a batch").
% fail v_c4: entry_item("grammar/rules.md#v2","item/x/b1"). item_status("item/x/b1","ready").
% pass v_c4: entry_item("grammar/rules.md#v2","item/x/b1"). item_status("item/x/b1","in-batch").
v_c4(E, I)    :- entry_item(E, I), item_status(I, S), S != "delivered", S != "in-batch".
% the lines against the model (scripts/model_domain_lines.py): a request's operation O, parameters and requester, a
% refusal's stated reasons, a set of a lifecycle's attribute
label("v_m2", "a request names a parameter its operation does not declare, or a value outside the parameter's values").
% fail v_m2: requester("c#r1","notes.add","the person"). req_param("c#r1","notes.add","colour"). op_param("notes.add","text").
% pass v_m2: requester("c#r1","notes.add","the person"). req_param("c#r1","notes.add","text"). op_param("notes.add","text").
v_m2(Q, P)    :- req_param(Q, O, P), not op_param(O, P).
v_m2(Q, P)    :- req_value(Q, O, P, V), valued(O, P), not param_value(O, P, V).
label("v_m3", "a requester the operation's actors do not include").
% fail v_m3: requester("c#r1","decisions.enter","the upstream"). op_by("decisions.enter","the person").
% pass v_m3: requester("c#r1","decisions.enter","the person"). op_by("decisions.enter","the person").
allowed(O, A) :- requester(_, O, A), op_by(O, A).
allowed(O, A) :- requester(_, O, A), op_by(O, K), actor_kind(A, K).
v_m3(Q, A)    :- requester(Q, O, A), op_by(O, _), not allowed(O, A).
label("v_m4", "an operation declares a refusal reason that no line states and no port line excludes").
% fail v_m4: op_reason("notes.add","no text").
% pass v_m4: op_reason("notes.add","no text"). states_reason("c#r4","notes.add","no text").
% pass v_m4: op_reason("stock.reserve","no stock"). outcome("stock.reserve","stock.reserve refused: no stock","refused"). outcome_reason("stock.reserve refused: no stock","no stock"). denies("p#r1","stock.reserve","refused"). port_line("p#r1").
reason_stated(O, R) :- states_reason(_, O, R).
reason_stated(O, R) :- op_reason(O, R), asks(_, O, _), op_object(O, Obj), on_refusal(_, Obj).
reason_stated(O, R) :- op_reason(O, R), outcome(O, X, "refused"), outcome_reason(X, R), excluded(X).   % b549
reason_stated(O, R) :- op_reason(O, R), on_reply(Q, "refused", O), core_line(Q).   % a refusal of O's request (b724)
reason_stated(O, R) :- op_reason(O, R), on_reason(Q, O, R), core_line(Q).   % its refusal for reason R (i1229)
v_m4(O, R)    :- op_reason(O, R), not reason_stated(O, R).
label("w_m5", "a lifecycle transition no line causes").
% fail w_m5: transition("note","status","draft","active").
% pass w_m5: transition("note","status","draft","active"). sets("c#r1","note","status","draft","active").
caused(Obj, T, F, To) :- sets(_, Obj, T, F, To).
caused(Obj, T, F, To) :- sets_from_any(_, Obj, T, To), transition(Obj, T, F, To).
w_m5(Obj, T, F, To) :- transition(Obj, T, F, To), not caused(Obj, T, F, To).
label("v_m6", "a line sets a status by a transition its lifecycle does not allow").
% fail v_m6: lifecycle("note","status"). transition("note","status","draft","active"). sets("c#r1","note","status","active","draft").
% pass v_m6: lifecycle("note","status"). transition("note","status","draft","active"). sets("c#r1","note","status","draft","active").
entered(Obj, T, To) :- transition(Obj, T, _, To).
v_m6(Q, T, F, To) :- sets(Q, Obj, T, F, To), lifecycle(Obj, T), F != To, not transition(Obj, T, F, To).
v_m6(Q, T, none, To) :- sets_from_any(Q, Obj, T, To), lifecycle(Obj, T), not entered(Obj, T, To).
label("v_m9", "a lifecycle transition an operation of another module performs").
% fail v_m9: transition("item","status","ready","in-batch"). obj_module("item","tracking"). sets("c#r1","item","status","ready","in-batch"). requester("c#r1","batches.start","the person"). op_module("batches.start","execution").
% pass v_m9: transition("item","status","ready","in-batch"). obj_module("item","tracking"). sets("c#r1","item","status","ready","in-batch"). requester("c#r1","items.allocate","the person"). op_module("items.allocate","tracking").
v_m9(Obj, T, F, To) :- transition(Obj, T, F, To), obj_module(Obj, A), sets(Q, Obj, T, F, To), requester(Q, O, _), op_module(O, B), A != B.
v_m9(Obj, T, F, To) :- transition(Obj, T, F, To), obj_module(Obj, A), sets_from_any(Q, Obj, T, To), requester(Q, O, _), op_module(O, B), A != B.
label("v_m7", "an operation no line requests").
% fail v_m7: operation("notes.add").
% pass v_m7: operation("notes.add"). requester("c#r1","notes.add","the person").
% pass v_m7: operation("notes.read"). use_case("m.md:3: use case notes.read","notes.read"). use_case_reads("m.md:3: use case notes.read","note").
requested(O)  :- requester(_, O, _).
requested(O)  :- asks(_, O, _).
requested(O)  :- use_case(U, O), use_case_reads(U, _).   % a query's derived requirements request it (i1884)
v_m7(O)       :- operation(O), not requested(O).

% ---------------------------------------------------------------- the bound check (b549; decisions 0116, 0126, 0127)
% scripts/model_bound.py: a driven port's operations and every operation's outcomes, a line a port line or a core
% line, the outcome kinds a line's trigger is on and those its response says the service never gives.
core_asks(O)  :- asks(Q, O, _), core_line(Q).
governs(P, O) :- requester(P, O, _), port_line(P).
handled(X)    :- outcome(O, X, K), on_outcome(Q, K, Obj), core_line(Q), op_object(O, Obj).
handled(X)    :- outcome(O, X, K), on_reply(Q, K, O), core_line(Q).     % a reply to O's request (reply-trigger, b724)
handled(X)    :- outcome(O, X, "refused"), outcome_reason(X, R), on_reason(Q, O, R), core_line(Q).   % i1229
excluded(X)   :- outcome(O, X, K), denies(P, O, K), port_line(P).
label("v_graph_undeclared", "a requirement joins an operation that has no graph declaration").
% fail v_graph_undeclared: joins("c#r1","queue.start").
% pass v_graph_undeclared: joins("c#r1","queue.start"). graph_decl("m.md:3: graph queue.start","queue.start").
graph_for(O)   :- graph_decl(_, O).
v_graph_undeclared(G, O) :- joins(G, O), not graph_for(O).
label("v_graph_twice", "two graph declarations of one operation").
% fail v_graph_twice: graph_decl("m.md:3: graph queue.start","queue.start"). graph_decl("m.md:4: graph queue.start","queue.start").
% pass v_graph_twice: graph_decl("m.md:3: graph queue.start","queue.start").
v_graph_twice(O) :- graph_decl(D, O), graph_decl(E, O), D != E.
label("v_graph_no_operation", "a graph declaration of an operation no service of the domain model declares").
% fail v_graph_no_operation: graph_decl("m.md:3: graph queue.start","queue.start").
% pass v_graph_no_operation: graph_decl("m.md:3: graph queue.start","queue.start"). operation("queue.start").
v_graph_no_operation(D, O) :- graph_decl(D, O), not operation(O).
% the graph adapter contract's node bindings (model_graphs; v_graph_unbound, v_graph_binding_*, i1413)
graph_member(E, Q)   :- graph_decl(_, E), joins(G, E), member_of(Q, G).
graph_runs(E, O)  :- graph_member(E, Q), requester(Q, O, _).
graph_runs(E, O)  :- graph_member(E, Q), asks(Q, O, _).
graph_requests(O) :- graph_runs(_, O).
node_bound(O)  :- node_binding(_, O).
label("v_graph_unbound", "an operation a graph declaration's requirement requests has no graph declaration and no node binding").
% fail v_graph_unbound: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service").
% pass v_graph_unbound: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim").
v_graph_unbound(O) :- graph_requests(O), not graph_for(O), not node_bound(O).
label("v_graph_binding_no_operation", "a node binding of the graph adapter contract is for an operation no service of the domain model declares").
% fail v_graph_binding_no_operation: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim").
% pass v_graph_binding_no_operation: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). operation("queue.claim").
v_graph_binding_no_operation(B, O) :- node_binding(B, O), not operation(O).
label("v_graph_binding_unrequested", "a node binding of the graph adapter contract is for an operation no graph declaration's requirement requests").
% fail v_graph_binding_unrequested: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim").
% pass v_graph_binding_unrequested: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service").
v_graph_binding_unrequested(B) :- node_binding(B, O), not graph_requests(O).
% the refusal reasons a graph routes and the run endings of its node bindings (model_graphs; i1841): a requirement takes
% a refusal's reason where it handles the refusal with that reason, said as a code or as the thing it refuses with, or
% with none and with no While clause, and requests an operation or ends the graph's own request (`asks`): one that only
% keeps something, as a count of the refusals, gives no next request
graph_routing(E, Q)   :- graph_member(E, Q), asks(Q, _, _).
graph_routes(E, O, R) :- graph_routing(E, Q), on_reason(Q, O, R).
graph_routes(E, O, R) :- graph_routing(E, Q), on_refused_thing(Q, O, R).
graph_routes(E, O, R) :- graph_routing(E, Q), on_any_refusal(Q, O), op_reason(O, R).
ends_run(O, R) :- node_binding(B, O), run_ending(B, R).
label("v_graph_reason_unrouted", "an operation a graph's node runs can refuse with a reason that no routing decision of the graph takes and no run ending names").
% fail v_graph_reason_unrouted: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). op_reason("queue.claim","no item").
% pass v_graph_reason_unrouted: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). op_reason("queue.claim","no item"). on_reason("c#r1","queue.claim","no item").
% fail v_graph_reason_unrouted: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). joins("c#r2","queue.start"). member_of("c#r1","c#r1"). member_of("c#r2","c#r2"). asks("c#r1","queue.claim","the queue service"). on_any_refusal("c#r2","queue.claim"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). op_reason("queue.claim","no item").
% pass v_graph_reason_unrouted: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). joins("c#r2","queue.start"). member_of("c#r1","c#r1"). member_of("c#r2","c#r2"). asks("c#r1","queue.claim","the queue service"). on_any_refusal("c#r2","queue.claim"). asks("c#r2","queue.start","entry"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). op_reason("queue.claim","no item").
% pass v_graph_reason_unrouted: graph_decl("m.md:3: graph queue.start","queue.start"). joins("c#r1","queue.start"). member_of("c#r1","c#r1"). asks("c#r1","queue.claim","the queue service"). node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). op_reason("queue.claim","no item"). run_ending("spec/adapters/graph.toml:1: node queue.claim","no item"). ending_rationale("spec/adapters/graph.toml:1: node queue.claim","no item").
v_graph_reason_unrouted(O, R, E) :- graph_runs(E, O), node_bound(O), op_reason(O, R), not graph_routes(E, O, R), not ends_run(O, R).
label("v_graph_ending_unexplained", "a run ending of the graph adapter contract does not say why its refusal reason ends the run").
% fail v_graph_ending_unexplained: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). run_ending("spec/adapters/graph.toml:1: node queue.claim","no item").
% pass v_graph_ending_unexplained: node_binding("spec/adapters/graph.toml:1: node queue.claim","queue.claim"). run_ending("spec/adapters/graph.toml:1: node queue.claim","no item"). ending_rationale("spec/adapters/graph.toml:1: node queue.claim","no item").
v_graph_ending_unexplained(O, R) :- node_binding(B, O), run_ending(B, R), not ending_rationale(B, R).
% the aggregates and the use cases of the domain model (domain_model_aggregates, i1598; decisions 0207, 0208)
label("v_aggregate_undeclared", "an aggregate holds an element that no domain model holds").
% fail v_aggregate_undeclared: aggregate_holds("m.md:3: aggregate queue","entry").
% pass v_aggregate_undeclared: aggregate_holds("m.md:3: aggregate queue","entry"). model_element("entry").
v_aggregate_undeclared(A, E) :- aggregate_holds(A, E), not model_element(E).
label("v_aggregate_rootless", "an aggregate is named after no object of the domain model").
% fail v_aggregate_rootless: aggregate_root("m.md:3: aggregate quue","quue").
% pass v_aggregate_rootless: aggregate_root("m.md:3: aggregate queue","queue"). obj_module("queue","tracking").
v_aggregate_rootless(A) :- aggregate_root(A, R), not obj_module(R, _).
label("v_aggregate_shared", "two aggregates hold one element").
% fail v_aggregate_shared: aggregate_holds("m.md:3: aggregate queue","entry"). aggregate_holds("m.md:5: aggregate shelf","entry"). model_element("entry").
% pass v_aggregate_shared: aggregate_holds("m.md:3: aggregate queue","entry"). model_element("entry").
v_aggregate_shared(E) :- aggregate_holds(A, E), aggregate_holds(B, E), A != B.
label("v_use_case_no_operation", "a use case of an operation no service of the domain model declares").
% fail v_use_case_no_operation: use_case("m.md:3: use case queue.start","queue.start").
% pass v_use_case_no_operation: use_case("m.md:3: use case queue.start","queue.start"). operation("queue.start").
v_use_case_no_operation(U, O) :- use_case(U, O), not operation(O).
label("v_use_case_twice", "two use cases of one operation").
% fail v_use_case_twice: use_case("m.md:3: use case queue.start","queue.start"). use_case("m.md:4: use case queue.start","queue.start").
% pass v_use_case_twice: use_case("m.md:3: use case queue.start","queue.start").
v_use_case_twice(O) :- use_case(U, O), use_case(V, O), U != V.
aggregated(E)  :- aggregate_holds(_, E).
label("v_use_case_adds_unheld", "a use case adds an element that no aggregate holds").
% fail v_use_case_adds_unheld: use_case_adds("m.md:3: use case queue.start","entry").
% pass v_use_case_adds_unheld: use_case_adds("m.md:3: use case queue.start","entry"). aggregate_holds("m.md:4: aggregate queue","entry").
v_use_case_adds_unheld(U, E) :- use_case_adds(U, E), not aggregated(E).
label("v_use_case_removes_unheld", "a use case removes an element that no aggregate holds").
% fail v_use_case_removes_unheld: use_case_removes("m.md:3: use case queue.drop","entry").
% pass v_use_case_removes_unheld: use_case_removes("m.md:3: use case queue.drop","entry"). aggregate_holds("m.md:4: aggregate queue","entry").
v_use_case_removes_unheld(U, E) :- use_case_removes(U, E), not aggregated(E).
label("v_restates_derived", "a requirement restates one the structure of an aggregate gives").
% fail v_restates_derived: says_derived("c#r1","queue/presence/queue.drop").
% pass v_restates_derived: aggregate_root("m.md:3: aggregate queue","queue").
v_restates_derived(Q, D) :- says_derived(Q, D).
label("v_derived_unparsed", "a requirement the structure of an aggregate gives does not parse").
% fail v_derived_unparsed: derived_unparsed("queue/presence/queue.drop","does not parse at entry").
% pass v_derived_unparsed: derived_for("queue/presence/queue.drop","queue.drop").
v_derived_unparsed(D, W) :- derived_unparsed(D, W).
label("v_pb1", "a driven port holds an operation that no core line requests in its response").
% fail v_pb1: port_op("stock.reserve").
% pass v_pb1: port_op("stock.reserve"). asks("c#r1","stock.reserve","the notes service"). core_line("c#r1").
v_pb1(O)       :- port_op(O), not core_asks(O).
label("v_pb2", "an outcome of a driven port's operation that no core line handles and no port line excludes").
% fail v_pb2: port_op("stock.reserve"). outcome("stock.reserve","stock.reserve done","done").
% pass v_pb2: port_op("stock.reserve"). outcome("stock.reserve","stock.reserve done","done"). op_object("stock.reserve","reservation"). on_outcome("c#r2","done","reservation"). core_line("c#r2").
% pass v_pb2: port_op("stock.reserve"). outcome("stock.reserve","stock.reserve refused: no stock","refused"). outcome_reason("stock.reserve refused: no stock","no stock"). on_reason("c#r2","stock.reserve","no stock"). core_line("c#r2").
v_pb2(X)       :- port_op(O), outcome(O, X, _), not handled(X), not excluded(X).
label("v_pb3", "a port line's `Relied on by:` names a requirement that is no core line requesting the operation the port line governs").
% fail v_pb3: requester("p#r1","stock.reserve","the notes service"). port_line("p#r1"). supports("p#r1","c#r2").
% pass v_pb3: requester("p#r1","stock.reserve","the notes service"). port_line("p#r1"). supports("p#r1","c#r2"). asks("c#r2","stock.reserve","the notes service"). core_line("c#r2").
asked_by(Q, O) :- asks(Q, O, _), core_line(Q).
v_pb3(P, Q)    :- governs(P, O), supports(P, Q), not asked_by(Q, O).
label("v_pb4", "a port line that no core line relies on: its `Relied on by:` names no core line, and it excludes no outcome that no core line handles of an operation a core line requests").
% fail v_pb4: requester("p#r1","stock.reserve","the notes service"). port_line("p#r1").
% pass v_pb4: requester("p#r1","stock.reserve","the notes service"). port_line("p#r1"). supports("p#r1","c#r2"). core_line("c#r2").
relied(P)     :- port_line(P), supports(P, Q), core_line(Q).
relied(P)     :- governs(P, O), core_asks(O), denies(P, O, K), outcome(O, X, K), not handled(X).
v_pb4(P)       :- governs(P, _), not relied(P).

% ---------------------------------------------------------------- records (the domain contract, §8)
label("v_r1", "an item cites a record in its `source:`: an item's provenance cites quotes, requests and decisions, never a record").
% fail v_r1: cites_record("b400","record/x/y/z/2026-11-19-plan"). new_item("b400").
% pass v_r1: cites_record("b300","record/x/y/z/2026-11-19-plan").
v_r1(I, R)    :- cites_record(I, R), new_item(I).
label("w_r1", "an item older than the records policy cites a record in its `source:` (history, kept as it is)").
% fail w_r1: cites_record("b300","record/x/y/z/2026-11-19-plan").
% pass w_r1: cites_record("b400","record/x/y/z/2026-11-19-plan"). new_item("b400").
w_r1(I, R)    :- cites_record(I, R), not new_item(I).

% ---------------------------------------------------------------- the parse (C2, C25)
% Every file of the spec is codified (§13.4): the 0.29 reader is gone, so `migrate upgrade` converts one that is not.
label("v_p0", "a spec file is not codified (no `language: codified-2`, or a capability in `codified-1`): recodify a capability in an item (`work line <item> --recodify <capability>`), else run `migrate upgrade`").
% fail v_p0: uncodified("spec/index.md").
% pass v_p0: codified("c").
v_p0(F)      :- uncodified(F).
% `model` parses every statement of a codified capability and of spec/universal.md in the context's grammar.
label("v_p1", "a requirement does not parse").
% fail v_p1: unparsed("q","token 3").
% pass v_p1: parsed("q").
v_p1(Q, Why) :- unparsed(Q, Why).
label("v_p2", "a requirement parses to more than one tree").
% fail v_p2: ambiguous("q").
% pass v_p2: parsed("q").
v_p2(Q)      :- ambiguous(Q).
label("v_p3", "a line of a requirement's given block does not parse in the step grammar").
% fail v_p3: given_unparsed("q","a thing w1").
% pass v_p3: req_id("q","c",1).
v_p3(G, L)   :- given_unparsed(G, L).

% ---------------------------------------------------------------- warnings
label("w_unserved_cap", "a capability serves no job").
% fail w_unserved_cap: node("c","capability"). node("j","job").
% pass w_unserved_cap: node("c","capability"). node("j","job"). member_of("q","q"). in("q","c"). serves("q","j").
cap_serves(C)      :- serves(C, _), node(C, "capability").
cap_serves(C)      :- serves(Q, _), unit_of(Q, C).         % a requirement serves a job (decision 0140, b641)
cap_serves(C)      :- job_reaches(_, Q), req_id(Q, C, _).   % a participant: a job's trace reaches it (decision 0144, b643)
cap_serves(C)      :- port_line(Q), req_id(Q, C, _).        % a port: it specifies a driven port
cap_serves(C)      :- group(C, "guarantees"), serves(_, _). % a guarantees capability constrains the jobs' lines
w_unserved_cap(C)  :- node(C, "capability"), not cap_serves(C), node(_, "job").
label("w_unserved_job", "a job nothing serves").
% fail w_unserved_job: node("j","job").
% pass w_unserved_job: node("j","job"). serves("c","j").
w_unserved_job(J)  :- node(J, "job"), not serves(_, J), not of_job(_, J).
seam_used(R)       :- seam(R, Up, Down), in(C, Down), in(D, Up), depends_on(C, D).
% the product check (b643; decisions 0140-0144): the product file against this bounded context and the jobs' traces
label("v_job_elsewhere", "a job a requirement serves here is assigned to another bounded context").
% fail v_job_elsewhere: here("b"). served_here("j"). held_by("j","c").
% pass v_job_elsewhere: here("b"). served_here("j"). held_by("j","b").
v_job_elsewhere(J, B) :- served_here(J), held_by(J, B), not here(B).
label("v_need_cycle", "a job's needs close a cycle").
% fail v_need_cycle: pjob("j"). pjob("n"). pneeds("j","n"). pneeds("n","j").
% pass v_need_cycle: pjob("j"). pjob("n"). pneeds("j","n").
needs_tc(J, N)     :- pneeds(J, N).
needs_tc(J, M)     :- needs_tc(J, N), pneeds(N, M).
v_need_cycle(J, N) :- pneeds(J, N), needs_tc(N, J).
label("w_unformed_product", "a product file not of the product form").
% fail w_unformed_product: unformed_product(".shop/product/product.toml","product not in the product form").
% pass w_unformed_product: pjob("j").
w_unformed_product(F, Why) :- unformed_product(F, Why).
label("w_unheld_job", "a job of the product that no bounded context holds").
% fail w_unheld_job: pjob("j").
% pass w_unheld_job: pjob("j"). held_by("j","b").
job_held(J)        :- held_by(J, _).
w_unheld_job(J)    :- pjob(J), not job_held(J).
label("w_untriggered_actor", "a product actor of a job held here whose actor here triggers no line of the job's trace").
% fail w_untriggered_actor: here("b"). held_by("j","b"). pjob_actor("j","p"). plays("p","the person").
% pass w_untriggered_actor: here("b"). held_by("j","b"). pjob_actor("j","p"). plays("p","the person"). job_reaches("j","q"). triggers_as("p","q").
held_here(J)       :- held_by(J, B), here(B).
actor_triggered(J, P) :- job_reaches(J, Q), triggers_as(P, Q).
w_untriggered_actor(J, P) :- held_here(J), pjob_actor(J, P), plays(P, _), not actor_triggered(J, P).
label("w_unplayed_actor", "a product actor of a job held here that no actor of this bounded context plays").
% fail w_unplayed_actor: here("b"). held_by("j","b"). pjob_actor("j","p").
% pass w_unplayed_actor: here("b"). held_by("j","b"). pjob_actor("j","p"). plays("p","the person").
actor_played(P)    :- plays(P, _).
w_unplayed_actor(J, P) :- held_here(J), pjob_actor(J, P), not actor_played(P).
label("w_core_provider", "a third-party provider, a bounded context of the domain map that no shop hosts, addresses a core subdomain (one it addresses is generic as a rule)").
% fail w_core_provider: addresses("b","s"). psub_type("s","core").
% pass w_core_provider: addresses("b","s"). psub_type("s","core"). hosted("b").
w_core_provider(B, S) :- addresses(B, S), psub_type(S, "core"), not hosted(B).
label("w_unaddressed_sub", "a subdomain that no bounded context addresses").
% fail w_unaddressed_sub: psub("s").
% pass w_unaddressed_sub: psub("s"). addresses("b","s").
sub_addressed(S)   :- addresses(_, S).
w_unaddressed_sub(S) :- psub(S), not sub_addressed(S).
label("w_unaddressing_ctx", "a bounded context of the domain map that addresses no subdomain").
% fail w_unaddressing_ctx: pcontext("b").
% pass w_unaddressing_ctx: pcontext("b"). addresses("b","s").
ctx_addresses(B)   :- addresses(B, _).
w_unaddressing_ctx(B) :- pcontext(B), not ctx_addresses(B).
label("w_unreached_sub", "a subdomain of a job held here whose trace reaches no bounded context that addresses it").
% fail w_unreached_sub: here("b"). held_by("j","b"). psub_serves("s","j").
% pass w_unreached_sub: here("b"). held_by("j","b"). psub_serves("s","j"). job_reaches_context("j","b"). addresses("b","s").
sub_reached(J, S)  :- job_reaches_context(J, B), addresses(B, S).
w_unreached_sub(J, S) :- held_here(J), psub_serves(S, J), not sub_reached(J, S).
label("w_seam_unused", "a seam nothing crosses").
% fail w_seam_unused: seam("m","u","d").
% pass w_seam_unused: seam("m","u","d"). in("c","d"). in("e","u"). using("c","i","e").
w_seam_unused(R)   :- seam(R, _, _), not seam_used(R).
label("w_uncited_obs", "an observation no initiative cites").
% fail w_uncited_obs: node("o","observation").
% pass w_uncited_obs: node("o","observation"). source("i","o").
w_uncited_obs(O)   :- node(O, "observation"), not source(_, O), not cited(O).   % cited: a frozen source (plan 9, D6)
label("w_many_requests", "more than five open requests to one upstream").                 % §7.2: v4's
% fail w_many_requests: upstream("q1","x"). upstream("q2","x"). upstream("q3","x"). upstream("q4","x"). upstream("q5","x"). upstream("q6","x"). status("q1","open"). status("q2","open"). status("q3","open"). status("q4","open"). status("q5","open"). status("q6","open").
% pass w_many_requests: upstream("q1","x"). upstream("q2","x"). upstream("q3","x"). upstream("q4","x"). upstream("q5","x"). upstream("q6","x"). status("q1","open"). status("q2","open"). status("q3","open"). status("q4","open"). status("q5","open"). status("q6","delivered").
w_many_requests(X) :- upstream(_, X), #count{ Q : upstream(Q, X), status(Q, "open") } > 5.
label("w_untiered", "a decision in force gives no tier").                                  % decision-tiers r1, D3
% fail w_untiered: node("d","design-decision").
% pass w_untiered: node("d","design-decision"). tier("d","judgement").
tiered(D)          :- tier(D, _).
w_untiered(D)      :- node(D, "design-decision"), not status(D, "superseded"), not status(D, "rejected"), not tiered(D).
label("w_unrouted", "a universal condition no decision routes").                          % decision-tiers r11
% fail w_unrouted: node("u","universal-condition").
% pass w_unrouted: node("u","universal-condition"). decision_rests_on("d","u"). route("d","check").
w_unrouted(U)      :- node(U, "universal-condition"), not routed(U).
label("w_example", "a requirement holds example data: a code or quoted string that names no declared constant").  % design-model-check r101
% fail w_example: exemplified("c#r1","banana").
% pass w_example: node("c#r1","requirement").
w_example(Q, L)    :- exemplified(Q, L).

#show.
#show label/2.
#show v2/2.  #show v3/2.  #show v4/2.  #show v5/2.  #show v6/2.  #show v6b/1. #show v7/1.  #show v7c/2.
#show v10a/2. #show v10b/1. #show v10c/1. #show v11/1. #show v12a/1. #show v12b/1. #show v13/1.
#show v15a/1. #show v15b/2. #show v15c/1. #show v15d/2.
#show v15h/1. #show v15i/1. #show v15m/2.
#show v_s1/1. #show v_s2/1. #show v_s3/1. #show v_s4/1.
#show v_d2/1. #show v_d4/2.
#show v_d6/1. #show v_d7/1. #show v_d8/2. #show v_d9/2. #show v_d10/2.
#show v17/1. #show v18d/1.
#show v_t1/3. #show v_t2/1. #show v_t3/1. #show v_t4/1. #show v_t5/1. #show v_t6/2. #show v_t10/2. #show v_t11/1. #show v_t12/1. #show v_t13/2. #show v_t14/1. #show v_t15/2.
#show v_t16/2. #show v_t17/2. #show v_t18/2. #show v_t19/2. #show v_t20/2. #show v_t21/2. #show v_t22/2. #show w_unnamed_relation/2.
#show w_unnamed_object/2. #show w_location_definition/2. #show w_unseen_id_form/2. #show w_unrevised_term/2. #show w_interface_word/2. #show w_pages_interface_words/2.
#show v_m1/3. #show v_m2/2. #show v_m3/2. #show v_m4/2. #show w_m5/4. #show v_m6/4. #show v_m7/1. #show v_m9/4. #show v_graph_undeclared/2. #show v_graph_twice/1. #show v_graph_no_operation/2. #show v_graph_unbound/1. #show v_graph_binding_no_operation/2. #show v_graph_binding_unrequested/1. #show v_graph_reason_unrouted/3. #show v_graph_ending_unexplained/2.#show v_aggregate_undeclared/2. #show v_aggregate_rootless/1. #show v_aggregate_shared/1. #show v_use_case_no_operation/2. #show v_use_case_twice/1. #show v_use_case_adds_unheld/2. #show v_use_case_removes_unheld/2. #show v_restates_derived/2. #show v_derived_unparsed/2. #show v_pb1/1. #show v_pb2/1. #show v_pb3/2. #show v_pb4/1. #show v_m8/2. #show v_a1/2. #show v_a2/2. #show v_a3/2. #show v_a4/2. #show v_a5/2. #show v_a6/2. #show v_c1/2. #show v_c2/1. #show v_c3/1. #show v_c4/2. #show v_r1/2. #show w_r1/2.
#show v_p0/1. #show v_p1/2. #show v_p2/1. #show v_p3/2.
#show v_job_elsewhere/2. #show v_need_cycle/2. #show w_unheld_job/1. #show w_unformed_product/2. #show w_untriggered_actor/2. #show w_unplayed_actor/2.
#show w_unaddressed_sub/1. #show w_unaddressing_ctx/1. #show w_core_provider/2. #show w_unreached_sub/2.
#show w_unserved_cap/1. #show w_unserved_job/1. #show w_seam_unused/1. #show w_uncited_obs/1.
#show w_many_requests/1. #show w_untiered/1. #show w_unrouted/1. #show w_example/2. #show w_value_kind/1.
