% grammar/check.lp: the check of `model logic` (design-r3 §6), a fixed meta-encoding, the same for every spec.
% It reads the facts of design-r3 §3 (a line's logical form as facts, scripts/spec_lf_facts.py) and the lexicon's domain, with
% one generic instance per noun phrase. A conflict is SEARCHED FOR: a witness of two requirements that fire on one
% trigger in one consistent pre-state and demand opposite things, found by one brave solve over every candidate pair.
% Shown: clash(A,B,Why) (L1), maybe(A,B,Why,C) (L6: a clash that depends on the prose condition C),
% forbid(A,B) (L7: a "shall not" line that forbids what a "may" line permits), takes(I,W) (the If line I over W, no finding), bad_set(R,A,From,To) (L3), unreachable(R,A,V) (L4), lint(R,E,T) (L5), coded(A,B) and fit(A,B) (a pair set aside);
% contra(I,J), two invariants that cannot both hold (L1); repeats(R), a line that says one restriction twice (L2);
% in the part `witness`, with focus(A,B), pre(A,B,X,Attr,Val,Pol), the merged pre-state of one witness.
% THE RULE OF THIS FILE: never join two requirement-level facts on a vocabulary word (an event, a kind, a code, an
% attribute); copy each to the pair, or join on a whole key, first. The grounder orders a body's literals by their
% domains, not as written, so a guard written first does not keep such a join from ranging over all pairs of lines:
% it passes at a few hundred lines and grounds for minutes at thousands (tests/scripts/test_check_scale.py).
#defined role/3.  #defined named/3. #defined cond/5. #defined ccond/4. #defined crel/5. #defined holds/3.
#defined free/2.  #defined trig/5.  #defined resp/6. #defined oattr/4. #defined orel/4. #defined set/5.
#defined none/4.  #defined cnone/3. #defined uses/3. #defined nouse/3. #defined form/2. #defined sub/2.
#defined trans/4. #defined initial/3. #defined focus/2. #defined focusm/2. #defined rnone/4. #defined the/2.
#defined fun/1.   #defined prose/1. #defined dalt/2.  #defined dlit/5. #defined uall/3. #defined urel/4.
#defined uattr/4. #defined ucond/5. #defined uccond/4. #defined pre/6. #defined prec/5.
#defined each/2.   #defined only/5. #defined rattr/4.  #defined rrel/4.  #defined akind/2.
#defined cnl4/1.  #defined count/7. #defined onattr/4.
#defined ccmp/6.  #defined ckey/4.  #defined vkey/3.  #defined dense/1.  #defined uin/4.
#defined ccount/4. #defined csig/5.  #defined csiga/5.  #defined distinct/3.
#defined onrel/5.  #defined nobox/4. #defined nbrel/5.  #defined nbattr/6.
#defined uscope/5. #defined uex/4. #defined ucmp/6.
% a universal's restrictor not of a value, or with a K2 of its own; an inner `not` of a "no" box with one (b309)
#defined unattr/4. #defined urex/5. #defined nbnone/6.
% "only" and a count over a row or a state on a response's object (b272, spec_lf_quant's `holding`): kept, read by no rule
% (decision 0093: a requirement requires a standard operation, the check does not define it)
#defined oonly/5.  #defined ocount/7. #defined yattr/4. #defined yrel/4.
% comparisons of two things' values and orders (b275): `ccmp2(R,X,T,Op,Y,P)`, X's T is (P) after, before or the same
% as Y's; `ordered(R,I,T,Dir)`, act I of R requires its object (a collection, or each K of a printed every) in Dir by T
#defined ccmp2/6. #defined ordered/4. #defined tcan/2.
% a request (the domain contract design, §5.3; scripts/spec_lf_facts_request.py): its trigger `trig(R,req,req(O,Ps),D,X)`,
% one request of another when its operation O and parameter set Ps are one whole key; `param(R,I,P,V)`,
% `noparam(R,I,P)` and `names(R,I,X)` (what a refusal names) kept for the findings, joined by no rule
#defined param/4. #defined noparam/3. #defined names/3.
% a response's request (b571, spec_lf_facts_request's `asked`): `rqo(R,I,O,X)` its operation O and its object X before
% its parameters' things, `rqp(R,I,P,V)` each parameter its key names with the key's value, `rqt(R,I,P,T)` each thing a
% parameter names; a key covers another of its operation when each parameter it names has the same value there
% (spec_entail_chain's `covers`): a "shall not" of the covering key forbids the covered one (`kcov`, `covd`)
#defined rqo/4. #defined rqp/4. #defined rqt/4.
kq(E,O) :- resp(R,I,_,E,_,_), rqo(R,I,O,_).  kqp(E,P,V) :- resp(R,I,_,E,_,_), rqp(R,I,P,V).
kcov(E1,E2) :- kq(E1,O), kq(E2,O), E1 != E2, #count{ P,V : kqp(E1,P,V), not kqp(E2,P,V) } = 0.

req(R) :- form(R,_).  req(R) :- role(R,_,_).  req(R) :- trig(R,_,_,_,_).  req(R) :- resp(R,_,_,_,_,_).
trg(R) :- trig(R,_,_,_,_).
universal(R) :- req(R), "U" <= R, R < "V".          % U1..U10: no capability name starts with a capital
% the terms a requirement names: its roles (v1, v2, ...) and its constants (actors, codes, value(A,V), none, ...)
term(R,X) :- role(R,X,_).      term(R,X) :- trig(R,_,_,X,_).  term(R,X) :- trig(R,_,_,_,X).
term(R,X) :- resp(R,_,_,_,X,_). term(R,X) :- resp(R,_,_,_,_,X). term(R,X) :- set(R,_,X,_,_).
term(R,X) :- uses(R,X,_).      term(R,X) :- uses(R,_,X).      term(R,X) :- nouse(R,X,_).  term(R,X) :- nouse(R,_,X).
term(R,X) :- crel(R,_,X,_,_).  term(R,X) :- crel(R,_,_,X,_).  term(R,X) :- orel(R,_,_,X).
term(R,X) :- holds(R,X,_).     term(R,X) :- holds(R,_,X).     term(R,X) :- free(R,X).
term(R,X) :- uscope(R,_,_,X,_). term(R,X) :- urel(R,_,_,X).    term(R,X) :- count(R,_,_,X,_,_,_).  term(R,none) :- rnone(R,_,_,none).
% only's doer and object (b579): an actor that only acts is a doer the other side's can be one with
term(R,X) :- only(R,_,_,X,_).   term(R,X) :- only(R,_,_,_,X).
% kinds: a sub-kind is its kind (sub(K,K2): K is a kind of K2, transitively); two kinds are compatible when one is
subeq(K,K) :- role(_,_,K).  subeq(K,K) :- none(_,K,_,_).  subeq(K,K) :- cnone(_,K,_).  subeq(K,K) :- uex(_,_,_,K).
subeq(K,K) :- urex(_,_,_,_,K).  subeq(K,K) :- nbnone(_,_,_,_,_,K).
subeq(K,K3) :- sub(K,K2), subeq(K2,K3).
compat(K,K2) :- subeq(K,K2).  compat(K,K2) :- subeq(K2,K).

% ---- candidate pairs: the shared-vocabulary index, never the cross product ---------------------------------------
% A pair can clash only when its responses can: opposite polarities of one event, two values set of one attribute,
% exit_ok with exit_error, change_nothing with a changing response, a use with a "shall not use". Each requirement's
% clash keys (`key`) and the keys another needs to clash with it (`dem`) are found first; then every join below is on
% a whole shared key (trigger and key, or an untriggered or universal requirement's own keys), so no rule ranges over
% all pairs of requirements, and no join is bound on a word only (an event, a kind) that thousands of lines share.
quiet(print). quiet(exit_ok). quiet(exit_error). quiet(change_nothing).
% the request pack's responses that change nothing (a kept thing is a change), and the outcomes one response of one
% request cannot have together: a refusal with any other end (`oclash`)
quiet(refused). quiet(returned). quiet(done). quiet(failed). quiet(notified). quiet(named).
oclash(refused,done). oclash(refused,returned). oclash(refused,failed).
oclash(O2,O1) :- oclash(O1,O2).
% "D shall do E and change nothing" changes nothing but E: a requirement's own events are excepted from its own
% change nothing, and from another's change nothing when that one names the same event
own(R,E) :- resp(R,_,pos,E,_,_).
key(R,ev(P,E)) :- resp(R,_,P,E,_,_).  key(R,at(T,V)) :- set(R,_,_,T,V).
key(R,use) :- uses(R,_,_).  key(R,nouse) :- nouse(R,_,_).
vals(T,V) :- set(_,_,_,T,V).  posev(E) :- resp(_,_,pos,E,_,_).
dem(R,ev(neg,E)) :- key(R,ev(pos,E)).  dem(R,ev(pos,E)) :- key(R,ev(neg,E)).
dem(R,at(T,W)) :- key(R,at(T,V)), vals(T,W), V != W.
dem(R,ev(pos,exit_error)) :- key(R,ev(pos,exit_ok)).  dem(R,nouse) :- key(R,use).
dem(R,ev(pos,O2)) :- key(R,ev(pos,O1)), oclash(O1,O2).
dem(R,ev(neg,E1)) :- key(R,ev(pos,E2)), kcov(E1,E2).  dem(R,ev(pos,E2)) :- key(R,ev(neg,E1)), kcov(E1,E2).
% a permission is forbidden by a "shall not" of its act, and nothing else (L7)
dem(R,ev(neg,E)) :- key(R,ev(may,E)).  dem(R,ev(may,E)) :- key(R,ev(neg,E)).
dem(R,ev(pos,E)) :- key(R,ev(pos,change_nothing)), posev(E), not quiet(E), not own(R,E).
% a refusal or a failure of the request ends it with nothing changed: it precludes any change on its trigger, as
% keeping a thing (i1298, consistency r58); one key of every change (`chg`), so no join ranges over the events, of
% a capability's triggered lines only: the pair is two lines on one trigger, never one untriggered or universal
halt(refused). halt(failed).  onone(R) :- trg(R), not universal(R).
key(R,chg) :- onone(R), resp(R,_,pos,E,_,_), not quiet(E).  dem(R,chg) :- onone(R), key(R,ev(pos,H)), halt(H).
% "D shall V only Ks that P" (`only`, spec_lf_facts) obliges no V: it can clash only with a V, by the V's keys
key(R,ev(only,E)) :- only(R,_,E,_,_).  dem(R,ev(pos,E)) :- key(R,ev(only,E)).  dem(R,ev(only,E)) :- key(R,ev(pos,E)).
% an order (`ordered`, b275) can clash only with an order of its act E
ordx(R,I,E,D,X,T,Dir) :- ordered(R,I,T,Dir), resp(R,I,pos,E,D,X).
key(R,ev(ord,E)) :- ordx(R,_,E,_,_,_,_).  dem(R,ev(ord,E)) :- key(R,ev(ord,E)).
% a count (`count(R,I,E,D,X,B,N)`, CNL 4's call 4, I15) can clash only with a count of its act E
key(R,ev(cnt,E)) :- count(R,_,E,_,_,_,_).  dem(R,ev(cnt,E)) :- key(R,ev(cnt,E)).
% cc(A,B) holds exactly when dem(A,K), key(B,K) for some K; a pair can clash when either way holds.
% (1) two triggers of one event: joined on the trigger and the key at once. A key's clash but exit's, an outcome's
% and change nothing's asks one thing of both responses (`same`), which the unification gives only to roles of
% compatible kinds: each key with its object's kind (`ko`: `k(K)` of a role, `any` of a code's role, whose canon may
% be of another kind, or of a constant), each demand with the kind of the object of the key it is demanded by (`do`),
% and the demands no object binds (`dfree`), so that two lines on one trigger whose responses are on things of
% incompatible kinds ("keep the scenario", "not keep the step") are no pair (b421)
ko(R,X,k(K)) :- role(R,X,K), not named(R,X,_).  ko(R,X,any) :- term(R,X), not ko(R,X,k(_)).
keyo(R,ev(P,E),O) :- resp(R,_,P,E,_,X), ko(R,X,O).  keyo(R,at(T,V),O) :- set(R,_,X,T,V), ko(R,X,O).
keyo(R,use,O) :- uses(R,_,X), ko(R,X,O).  keyo(R,nouse,O) :- nouse(R,_,X), ko(R,X,O).
keyo(R,ev(only,E),O) :- only(R,_,E,_,X), ko(R,X,O).  keyo(R,ev(ord,E),O) :- ordx(R,_,E,_,X,_,_), ko(R,X,O).
keyo(R,ev(cnt,E),O) :- count(R,_,E,_,X,_,_), ko(R,X,O).
do(R,ev(neg,E),O) :- keyo(R,ev(pos,E),O).  do(R,ev(pos,E),O) :- keyo(R,ev(neg,E),O).
do(R,at(T,W),O) :- keyo(R,at(T,V),O), vals(T,W), V != W.  do(R,nouse,O) :- keyo(R,use,O).
do(R,ev(neg,E),O) :- keyo(R,ev(may,E),O).  do(R,ev(may,E),O) :- keyo(R,ev(neg,E),O).
do(R,ev(pos,E),O) :- keyo(R,ev(only,E),O).  do(R,ev(only,E),O) :- keyo(R,ev(pos,E),O).
do(R,ev(ord,E),O) :- keyo(R,ev(ord,E),O).  do(R,ev(cnt,E),O) :- keyo(R,ev(cnt,E),O).
do(R,ev(neg,E1),O) :- keyo(R,ev(pos,E2),O), kcov(E1,E2).  do(R,ev(pos,E2),O) :- keyo(R,ev(neg,E1),O), kcov(E1,E2).
dfree(R,ev(pos,exit_error)) :- key(R,ev(pos,exit_ok)).
dfree(R,ev(pos,O2)) :- key(R,ev(pos,O1)), oclash(O1,O2).
dfree(R,ev(pos,E)) :- key(R,ev(pos,change_nothing)), posev(E), not quiet(E), not own(R,E).
dfree(R,chg) :- dem(R,chg).  keyo(R,chg,any) :- key(R,chg).
tdem(A,P,E,K,O) :- trig(A,P,E,_,_), do(A,K,O).  tdem(A,P,E,K,any) :- trig(A,P,E,_,_), dfree(A,K).
tkey(B,P,E,K,O) :- trig(B,P,E,_,_), keyo(B,K,O).
tcd(A,B,P,E) :- tdem(A,P,E,K,any), tkey(B,P,E,K,_), A != B.
tcd(A,B,P,E) :- tdem(A,P,E,K,_), tkey(B,P,E,K,any), A != B.
tcd(A,B,P,E) :- tdem(A,P,E,K,k(K1)), tkey(B,P,E,K,k(K2)), compat(K1,K2), A != B.
tc(A,B,P,E) :- tcd(A,B,P,E).  tc(B,A,P,E) :- tcd(A,B,P,E).
tp(A,B,X,Y,D1,D2) :- tc(A,B,P,E), trig(A,P,E,D1,X), trig(B,P,E,D2,Y).
% a compatible doer, objects of compatible kinds (or one constant)
% (an object with the things or values a request's parameters name, `pair(X,T)`, part by part: b418)
tpp(A,B,X,Y) :- tp(A,B,X,Y,_,_).
tpp(A,B,X1,Y1) :- tpp(A,B,pair(X1,X2),pair(Y1,Y2)).  tpp(A,B,X2,Y2) :- tpp(A,B,pair(X1,X2),pair(Y1,Y2)).
kp(A,B,X,Y) :- tpp(A,B,X,Y), role(A,X,K), role(B,Y,K2), compat(K,K2).
kp(A,B,X,X) :- tpp(A,B,X,X), not role(A,X,_), not role(B,X,_).
kp(A,B,pair(X1,X2),pair(Y1,Y2)) :- tpp(A,B,pair(X1,X2),pair(Y1,Y2)), kp(A,B,X1,Y1), kp(A,B,X2,Y2).
kin(A,B,X,Y) :- tp(A,B,X,Y,_,_), kp(A,B,X,Y).
doerk(A,B,D1,D2) :- tp(A,B,_,_,D1,D2), role(A,D1,K), role(B,D2,K2), compat(K,K2).
doerk(A,B,any,D) :- tp(A,B,_,_,any,D).
doerk(A,B,D,any) :- tp(A,B,_,_,D,any).
doerk(A,B,D,D) :- tp(A,B,_,_,D,D), not role(A,D,_).
cand(A,B) :- tp(A,B,X,Y,D1,D2), kin(A,B,X,Y), doerk(A,B,D1,D2).
% (2) a triggered requirement with an untriggered one that binds one of its kinds: from the untriggered one's keys
ureq(B) :- req(B), not trg(B).
ukey(B,K) :- ureq(B), key(B,K).  udem(B,K) :- ureq(B), dem(B,K).
uc(B,A) :- udem(B,K), key(A,K), trg(A).  uc(B,A) :- ukey(B,K), dem(A,K), trg(A).
ukind(B,K) :- ureq(B), role(B,_,K2), compat(K,K2).
cand(A,B) :- uc(B,A), role(A,_,K), ukind(B,K).
% (3) a requirement with a U that shares an event or an attribute; a use with a "shall not use" (static, no trigger)
names(R,E) :- resp(R,_,_,E,_,_).  names(R,E) :- trig(R,_,E,_,_).
names(R,T) :- cond(R,_,T,_,_).    names(R,T) :- set(R,_,_,T,_).
unames(A,N) :- universal(A), names(A,N).
ukeyu(A,K) :- universal(A), key(A,K).  udemu(A,K) :- universal(A), dem(A,K).
unc(A,B) :- udemu(A,K), key(B,K), A != B.  unc(A,B) :- ukeyu(A,K), dem(B,K), A != B.
cand(A,B) :- unc(A,B), unames(A,N), names(B,N).
cand(A,B) :- uses(A,_,_), nouse(B,_,_), A != B.
% (4) a permission (`resp(R,I,may,E,D,X)`, spec_lf_modal) with a "shall not" of its act, both untriggered: on the key
mkey(A,K) :- ureq(A), key(A,K), K = ev(may,_).
cand(A,B) :- mkey(A,K), udem(B,K), A != B.
% The If tag (CNL 4's call 12): the EARS unwanted-behaviour form ("If T, then ...") takes precedence over a line of
% another form on its own trigger: where its state holds its response replaces the other's, and where it does not it
% does not fire, so the two are never a pair (two of one form still are). A universal condition holds in every trace:
% it takes no precedence and none is taken over it, so it is paired with each line it bears on, If or not (b117).
% A pair of two codified-1 lines (`cnl4(R)`: a codified-2 line, spec_lf_facts) keeps the reading it had until its
% files are reworded: an If line is never paired with a line of another form.
exc(R) :- form(R,if).  exc(R) :- form(R,while_if).  exc(R) :- form(R,where_if).
four(A,B) :- cand(A,B), cnl4(A).  four(A,B) :- cand(A,B), cnl4(B).
lone(A,B) :- cand(A,B), not four(A,B).
lone(A,B) :- four(A,B), tc(A,B,_,_), not universal(A), not universal(B).
over(A,B) :- lone(A,B), exc(A), not exc(B).  over(A,B) :- lone(A,B), exc(B), not exc(A).
% each pair the If tag decides, named (consistency r59): `takes(I,W)`, the If line I takes precedence over W
takes(A,B) :- over(A,B), exc(A).  takes(B,A) :- over(A,B), exc(B).
#show takes/2.
pair(A,B) :- cand(A,B), A < B, not over(A,B).  pair(A,B) :- cand(B,A), A < B, not over(B,A).

% ---- unification: each role of B is one of A's roles of a compatible kind, or its own instance b(Y) -------------
% A `Named` code is one thing (design-r3 §3): every role of a requirement with one code is its first such role
% (`canon`), and a code both sides name is one role of the pair.
nrep(S,Y) :- named(S,Y,C), named(S,Y0,C), Y0 < Y.
canon(S,Y,Y0) :- named(S,Y,C), named(S,Y0,C), not nrep(S,Y0).  canon(S,Y,Y) :- role(S,Y,_), not named(S,Y,_).
{ map(A,B,Y,X) : role(A,X,K), compat(K,K2), not nrep(A,X) } 1 :- pair(A,B), role(B,Y,K2), not nrep(B,Y).
:- map(A,B,Y1,X), map(A,B,Y2,X), Y1 < Y2.
% (a side's codes and object attributes lifted to the pair first: never joined on a code or an attribute alone)
% A unification that breaks a code is `unfit`: soft, so a pair whose shared code no unification keeps one thing (its
% roles of incompatible kinds) sets only itself aside. `coded(A,B)`, a pair that shares a code, and `fit(A,B)`, one
% that some unification keeps, are shown: a coded pair never fit is set aside (spec_solve).
na(A,B,X,C) :- pair(A,B), named(A,X,C).  nb(A,B,Y,C) :- pair(A,B), named(B,Y,C).
unfit(A,B) :- map(A,B,Y,X), na(A,B,X,C), nb(A,B,Y,C2), C != C2.
unfit(A,B) :- na(A,B,X,C), nb(A,B,Y,C), not nrep(A,X), not nrep(B,Y), not map(A,B,Y,X).
coded(A,B) :- na(A,B,_,C), nb(A,B,_,C).  fit(A,B) :- coded(A,B), not unfit(A,B).
#show coded/2.  #show fit/2.
oa(A,B,X,T,V) :- pair(A,B), oattr(A,X,T,V).  ob(A,B,Y,T,W) :- pair(A,B), oattr(B,Y,T,W).
:- map(A,B,Y,X), oa(A,B,X,T,V), ob(A,B,Y,T,W), V != W.
% A definite noun phrase with no antecedent (`the(R,V)`: "the work-item" never introduced) is the one thing of its
% kind: when one side has one, each role of that kind the other side's pre-state or definites name is it, or the
% pair is out under this unification.
tdef(S,K) :- the(S,X), role(S,X,K).
named1(S,Y) :- the(S,Y).  named1(S,Y) :- cond(S,Y,_,_,_).  named1(S,Y) :- ccond(S,Y,_,_).
named1(S,Y) :- crel(S,_,Y,_,_).  named1(S,Y) :- crel(S,_,_,Y,_).  named1(S,Y) :- trig(S,_,_,Y,_).
named1(S,Y) :- trig(S,_,_,_,Y).
tmap(A,B,Y) :- map(A,B,Y,X), the(A,X).
side(A,B,A) :- pair(A,B).  side(A,B,B) :- pair(A,B).
mapped(A,B,Y) :- map(A,B,Y,_).
at(A,B,A,X,Z) :- pair(A,B), term(A,X), canon(A,X,Z).
at(A,B,A,X,X) :- pair(A,B), term(A,X), not role(A,X,_), not ispair(A,X).
at(A,B,B,Y,X) :- pair(A,B), canon(B,Y,Y0), map(A,B,Y0,X).
at(A,B,B,Y,b(Y0)) :- pair(A,B), canon(B,Y,Y0), not mapped(A,B,Y0).
at(A,B,B,Y,Y) :- pair(A,B), term(B,Y), not role(B,Y,_), not ispair(B,Y).
% an act's object with its recipient, `pair(X,D)` (spec_lf_facts), is no term of its own: it is its two parts, each
% where the unification puts it, so two such objects are one only when both their parts are (b314)
ispair(S,pair(X1,X2)) :- term(S,pair(X1,X2)).
term(S,X1) :- ispair(S,pair(X1,_)).  term(S,X2) :- ispair(S,pair(_,X2)).
at(A,B,S,pair(X1,X2),pair(Z1,Z2)) :- side(A,B,S), ispair(S,pair(X1,X2)), at(A,B,S,X1,Z1), at(A,B,S,X2,Z2).
same(A,B,X,Y) :- at(A,B,A,X,Z), at(A,B,B,Y,Z).
kindof(A,B,Z,K) :- side(A,B,S), role(S,Y,K), at(A,B,S,Y,Z).
doer(A,B,X,Y) :- same(A,B,X,Y).
doer(A,B,any,Y) :- pair(A,B), term(B,Y).  doer(A,B,X,any) :- pair(A,B), term(A,X).
% an actor is a doer a role of its kind or a kind above it stands for (`akind`, the actor's Kind of:, b121)
aterm(A,B,S,Y,K) :- side(A,B,S), term(S,Y), not role(S,Y,_), akind(Y,K).
doer(A,B,X,Y) :- pair(A,B), role(A,X,K), aterm(A,B,B,Y,K2), subeq(K2,K).
doer(A,B,X,Y) :- pair(A,B), role(B,Y,K), aterm(A,B,A,X,K2), subeq(K2,K).
% the triggers are one event: its doer and its object unify, or the pair is out under this unification
ta(A,B,P,E,D,X) :- pair(A,B), trig(A,P,E,D,X).  tb(A,B,P,E,D,Y) :- pair(A,B), trig(B,P,E,D,Y).
fires(A,B) :- ta(A,B,P,E,D1,X), tb(A,B,P,E,D2,Y), same(A,B,X,Y), doer(A,B,D1,D2).
out(A,B) :- pair(A,B), trg(A), trg(B), not fires(A,B).
% a trigger of one act on each of "two Ks" (b240) has a `trig` of each: the triggers are one act when each of either
% side's is one of the other's (a trigger of one file written is not one of two written)
ma(A,B,P,E,D1,X) :- ta(A,B,P,E,D1,X), tb(A,B,P,E,D2,Y), same(A,B,X,Y), doer(A,B,D1,D2).
mb(A,B,P,E,D2,Y) :- ta(A,B,P,E,D1,X), tb(A,B,P,E,D2,Y), same(A,B,X,Y), doer(A,B,D1,D2).
out(A,B) :- ta(A,B,P,E,D,X), trg(B), not ma(A,B,P,E,D,X).  out(A,B) :- tb(A,B,P,E,D,Y), trg(A), not mb(A,B,P,E,D,Y).
nk(S,Y,K) :- named1(S,Y), role(S,Y,K).  thek(S,Y,K) :- the(S,Y), role(S,Y,K).
tda(A,B,K) :- pair(A,B), tdef(A,K).  tdb(A,B,K) :- pair(A,B), tdef(B,K).
out(A,B) :- tda(A,B,K), nk(B,Y,K), not tmap(A,B,Y).
out(A,B) :- tdb(A,B,K), thek(B,Y,K), nk(A,X,K), not map(A,B,Y,X).
% "another K", "two Ks" (b240, construct #2): `distinct(R,X,Y)`, two referents of one side never one thing of the
% pair (one code named of both, a definite both map to), or the pair is out under this unification
dpair(A,B,S,X,Y) :- side(A,B,S), distinct(S,X,Y).
out(A,B) :- dpair(A,B,S,X,Y), at(A,B,S,X,Z), at(A,B,S,Y,Z).

% ---- the two states: 0 is the pre-state (the trigger happens there), 1 is 0 with the sets of the triggered side --
% An untriggered requirement paired with a triggered one is read at state 1 (its conditions there, its responses
% with the triggered one's); any other side is read at state 0.
late(A,B,S) :- side(A,B,S), not trg(S), side(A,B,O), trg(O).
w0(A,B,Z,T,V,P) :- side(A,B,S), not late(A,B,S), cond(S,Y,T,V,P), at(A,B,S,Y,Z).
n1(A,B,Z,T,V,P) :- late(A,B,S), cond(S,Y,T,V,P), at(A,B,S,Y,Z).
put(A,B,Z,T,V) :- side(A,B,S), trg(S), set(S,_,Y,T,V), at(A,B,S,Y,Z).
moved(A,B,Z,T) :- put(A,B,Z,T,_).
w1(A,B,Z,T,V,pos) :- put(A,B,Z,T,V).
w1(A,B,Z,T,V,pos) :- w0(A,B,Z,T,V,pos), not moved(A,B,Z,T).
w1(A,B,Z,T,V,neg) :- w0(A,B,Z,T,V,neg), not put(A,B,Z,T,V).
% out when inconsistent: two values of an attribute, a literal both ways (at state 1, only what the late side needs is asked:
% two sets of one attribute are a clash, not an inconsistency)
out(A,B) :- w0(A,B,Z,T,V,pos), w0(A,B,Z,T,W,pos), V < W.
out(A,B) :- w0(A,B,Z,T,V,pos), w0(A,B,Z,T,V,neg).
out(A,B) :- n1(A,B,Z,T,V,pos), w1(A,B,Z,T,W,pos), V != W.
out(A,B) :- n1(A,B,Z,T,V,pos), n1(A,B,Z,T,W,pos), V != W.
out(A,B) :- n1(A,B,Z,T,V,pos), w1(A,B,Z,T,V,neg).  out(A,B) :- n1(A,B,Z,T,V,neg), w1(A,B,Z,T,V,pos).
out(A,B) :- n1(A,B,Z,T,V,pos), n1(A,B,Z,T,V,neg).
cw(A,B,Z,C,P) :- side(A,B,S), ccond(S,Y,C,P), at(A,B,S,Y,Z).
out(A,B) :- cw(A,B,Z,C,pos), cw(A,B,Z,C,neg).
% a state whose frame takes no object ("a stage stalls", b219) is the one-place fluent crel(S,Q,Y,none,P): `none`
% is a constant term, so it is read, merged and contradicted as a state with an object is
rw(A,B,Q,Z1,Z2,P) :- side(A,B,S), crel(S,Q,Y1,Y2,P), at(A,B,S,Y1,Z1), at(A,B,S,Y2,Z2).
out(A,B) :- rw(A,B,Q,Z1,Z2,pos), rw(A,B,Q,Z1,Z2,neg).
fr(A,B,Z) :- side(A,B,S), free(S,X), at(A,B,S,X,Z).  hd(A,B,Z) :- side(A,B,S), holds(S,_,X), at(A,B,S,X,Z).
out(A,B) :- fr(A,B,Z), hd(A,B,Z).
% "no K is v" is universal over the merged state of its side (§3.3): no instance of K or a sub-kind there is v
pos(A,B,0,Z,T,V) :- w0(A,B,Z,T,V,pos).
pos(A,B,1,Z,T,V) :- w1(A,B,Z,T,V,pos).  pos(A,B,1,Z,T,V) :- n1(A,B,Z,T,V,pos).
state(A,B,S,1) :- late(A,B,S).  state(A,B,S,0) :- side(A,B,S), not late(A,B,S).
% (each `no` lifted to the pair, and an instance's kinds closed upwards per pair: `kup`)
kup(A,B,Z,K) :- kindof(A,B,Z,K2), subeq(K2,K).
nonep(A,B,N,K,T,V) :- state(A,B,S,N), none(S,K,T,V).
out(A,B) :- nonep(A,B,N,K,T,V), pos(A,B,N,Z,T,V), kup(A,B,Z,K).
cnonep(A,B,S,K,C) :- side(A,B,S), cnone(S,K,C).
out(A,B) :- cnonep(A,B,_,K,C), cw(A,B,Z,C,pos), kup(A,B,Z,K).
% "no K is <rel> Y", "X is <rel> no K" (rnone): no instance of K is so related in the merged state
out(A,B) :- side(A,B,S), rnone(S,Q,kind(K),Y), at(A,B,S,Y,Zy), rw(A,B,Q,Z,Zy,pos), kup(A,B,Z,K).
out(A,B) :- side(A,B,S), rnone(S,Q,X,kind(K)), at(A,B,S,X,Zx), rw(A,B,Q,Zx,Z,pos), kup(A,B,Z,K).
% a "no" box with a `not` inside it (b238, spec_lf_none): `nobox(R,N,K1,K2)` its own Ks (K2 `none` for one, each
% a side o1, o2), `nbrel(R,N,Q,L,Rt)` its rows and states, `nbattr(R,N,O,T,V,P)` its values; a pair is out when
% instances of its Ks in the merged state meet each row and value it says (a `neg` value by another value known, or
% the value known not to hold)
term(R,X) :- nbrel(R,_,_,X,_), X != o1, X != o2.  term(R,X) :- nbrel(R,_,_,_,X), X != o1, X != o2.
nbz(A,B,S,N,o1,Z) :- side(A,B,S), nobox(S,N,K,_), kup(A,B,Z,K).
nbz(A,B,S,N,o2,Z) :- side(A,B,S), nobox(S,N,_,K), K != none, kup(A,B,Z,K).
nbm(A,B,S,N,Z1,Z2) :- nbz(A,B,S,N,o1,Z1), nbz(A,B,S,N,o2,Z2).
nbm(A,B,S,N,Z1,none) :- nbz(A,B,S,N,o1,Z1), nobox(S,N,_,none).
nbat(A,B,S,N,Z1,Z2,o1,Z1) :- nbm(A,B,S,N,Z1,Z2).
nbat(A,B,S,N,Z1,Z2,o2,Z2) :- nbm(A,B,S,N,Z1,Z2), Z2 != none.
nbat(A,B,S,N,Z1,Z2,X,Z) :- nbm(A,B,S,N,Z1,Z2), nbrel(S,N,_,X,_), X != o1, X != o2, at(A,B,S,X,Z).
nbat(A,B,S,N,Z1,Z2,X,Z) :- nbm(A,B,S,N,Z1,Z2), nbrel(S,N,_,_,X), X != o1, X != o2, at(A,B,S,X,Z).
nbno(A,B,S,N,Z1,Z2) :- nbm(A,B,S,N,Z1,Z2), nbrel(S,N,Q,L,Rt), nbat(A,B,S,N,Z1,Z2,L,ZL),
                       nbat(A,B,S,N,Z1,Z2,Rt,ZR), not rw(A,B,Q,ZL,ZR,pos).
nbv(A,B,S,N,Z1,Z2,X,T,V,P,M,Z) :- nbm(A,B,S,N,Z1,Z2), nbattr(S,N,X,T,V,P), nbat(A,B,S,N,Z1,Z2,X,Z), state(A,B,S,M).
nbno(A,B,S,N,Z1,Z2) :- nbv(A,B,S,N,Z1,Z2,X,T,V,pos,M,Z), not pos(A,B,M,Z,T,V).
nbmet(A,B,S,N,Z1,Z2,X,T,V) :- nbv(A,B,S,N,Z1,Z2,X,T,V,neg,M,Z), pos(A,B,M,Z,T,W), W != V.
nbmet(A,B,S,N,Z1,Z2,X,T,V) :- nbv(A,B,S,N,Z1,Z2,X,T,V,neg,0,Z), w0(A,B,Z,T,V,neg).
nbmet(A,B,S,N,Z1,Z2,X,T,V) :- nbv(A,B,S,N,Z1,Z2,X,T,V,neg,1,Z), w1(A,B,Z,T,V,neg).
nbmet(A,B,S,N,Z1,Z2,X,T,V) :- nbv(A,B,S,N,Z1,Z2,X,T,V,neg,1,Z), n1(A,B,Z,T,V,neg).
nbno(A,B,S,N,Z1,Z2) :- nbv(A,B,S,N,Z1,Z2,X,T,V,neg,_,_), not nbmet(A,B,S,N,Z1,Z2,X,T,V).
% an inner `not` with a K2 of its own (nbnone, b309: "a file that covers no line"): met where the merged state knows
% the instance so related to no K2 (rnone, of its kind or one above it)
nbnm(A,B,S,N,Z1,Z2,Q,O,s,K) :- nbnone(S,N,Q,O,s,K), nbat(A,B,S,N,Z1,Z2,O,Z), side(A,B,S2), rnone(S2,Q,X,kind(K2)),
                               at(A,B,S2,X,Z), subeq(K,K2).
nbnm(A,B,S,N,Z1,Z2,Q,O,o,K) :- nbnone(S,N,Q,O,o,K), nbat(A,B,S,N,Z1,Z2,O,Z), side(A,B,S2), rnone(S2,Q,kind(K2),X),
                               at(A,B,S2,X,Z), subeq(K,K2).
nbno(A,B,S,N,Z1,Z2) :- nbm(A,B,S,N,Z1,Z2), nbnone(S,N,Q,O,D,K), not nbnm(A,B,S,N,Z1,Z2,Q,O,D,K).
out(A,B) :- nbm(A,B,S,N,Z1,Z2), not nbno(A,B,S,N,Z1,Z2).
% a functional relation (`fun(Q)`: a relation row of cardinality one, spec_logic_vocab; a blank one is any number) relates a
% thing to one thing: two images under one unification are out
redge(A,B,Q,Z1,Z2) :- rw(A,B,Q,Z1,Z2,pos).
redge(A,B,Q,Z1,Z2) :- side(A,B,S), orel(S,Q,Y1,Y2), at(A,B,S,Y1,Z1), at(A,B,S,Y2,Z2).
out(A,B) :- fun(Q), redge(A,B,Q,Z,Z1), redge(A,B,Q,Z,Z2), Z1 < Z2.

% ---- ordered comparison (b240, construct #6; design call 9): `ccmp(R,X,T,Op,K,P)`, the value of X's T is (P) after or
% before the point K (a tuple, spec_lf_order.key). Exact over cells: each point the pair names (`c(K)`) and, for an
% order by number (`dense(T)`), the gap just above each (`g(K)`), the one below them all (`lo`) and a value of no
% number (`u`); an order as listed has only its values' points. A value's point: an entry's `vkey(T,V,K)`, a line's
% code `ckey(R,T,V,K)`. A pair is out when no cell meets every comparison and value its sides say of X's T.
% two senses of one word with one value order (b287): `tcan(T,C)`, each entry T read as C, the first entry of its
% word and order, so that both sides of a comparison are read over one order's cells; `hast`, `dns` the lifted has
% and dense of the things compared
dns(T) :- dense(T0), tcan(T0,T).
zt(A,B,N,Z,T) :- oz(A,B,N,Z,T).  zt(A,B,N,Z,T) :- c2w(A,B,N,Z,T,_,_,_).  zt(A,B,N,Z,T) :- c2w(A,B,N,_,T,_,Z,_).
hast(A,B,N,Z,T,V,P) :- zt(A,B,N,Z,T), has(A,B,N,Z,T0,V,P), tcan(T0,T).
cmpw(A,B,N,Z,T,O,K,P) :- side(A,B,S), state(A,B,S,N), ccmp(S,Y,T0,O,K,P), tcan(T0,T), at(A,B,S,Y,Z).
oz(A,B,N,Z,T) :- cmpw(A,B,N,Z,T,_,_,_).
okey(A,B,T,V,K) :- side(A,B,S), ckey(S,T0,V,K), tcan(T0,T).
okey(A,B,T,V,K) :- oz(A,B,_,_,T), vkey(T0,V,K), tcan(T0,T).
okd(A,B,T,V) :- okey(A,B,T,V,_).
opt(A,B,T,K) :- cmpw(A,B,_,_,T,_,K,_).
opt(A,B,T,K) :- oz(A,B,N,Z,T), hast(A,B,N,Z,T,V,_), okey(A,B,T,V,K).
ocell(A,B,T,c(K)) :- opt(A,B,T,K), dns(T).    ocell(A,B,T,g(K)) :- opt(A,B,T,K), dns(T).
ocell(A,B,T,lo) :- oz(A,B,_,_,T), dns(T).     ocell(A,B,T,u) :- oz(A,B,_,_,T), dns(T).
ocell(A,B,T,c(K)) :- oz(A,B,_,_,T), vkey(T0,_,K), tcan(T0,T), not dns(T).
osat(A,B,T,after,K,c(L)) :- opt(A,B,T,K), ocell(A,B,T,c(L)), L > K.
osat(A,B,T,after,K,g(L)) :- opt(A,B,T,K), ocell(A,B,T,g(L)), L >= K.
osat(A,B,T,before,K,c(L)) :- opt(A,B,T,K), ocell(A,B,T,c(L)), L < K.
osat(A,B,T,before,K,g(L)) :- opt(A,B,T,K), ocell(A,B,T,g(L)), L < K.
osat(A,B,T,before,K,lo) :- opt(A,B,T,K), ocell(A,B,T,lo).
obad(A,B,N,Z,T,C) :- oz(A,B,N,Z,T), ocell(A,B,T,C), cmpw(A,B,N,Z,T,O,K,pos), not osat(A,B,T,O,K,C).
obad(A,B,N,Z,T,C) :- oz(A,B,N,Z,T), ocell(A,B,T,C), cmpw(A,B,N,Z,T,O,K,neg), osat(A,B,T,O,K,C).
obad(A,B,N,Z,T,C) :- oz(A,B,N,Z,T), ocell(A,B,T,C), hast(A,B,N,Z,T,V,pos), okey(A,B,T,V,K), C != c(K).
obad(A,B,N,Z,T,C) :- oz(A,B,N,Z,T), ocell(A,B,T,C), hast(A,B,N,Z,T,V,pos), not okd(A,B,T,V), C != u.
obad(A,B,N,Z,T,c(K)) :- oz(A,B,N,Z,T), hast(A,B,N,Z,T,V,neg), okey(A,B,T,V,K).
ofit(A,B,N,Z,T) :- oz(A,B,N,Z,T), ocell(A,B,T,C), not obad(A,B,N,Z,T,C).
out(A,B) :- oz(A,B,N,Z,T), not ofit(A,B,N,Z,T).
% one thing's value compared with another's (b275, `ccmp2(R,X,T,Op,Y,P)`): the two instances' cells that fit each
% (`fitc`) and the relations a pair of cells allows (`crel2`: lt, eq, gt, or none of a value of no number; two values in
% one gap, or both below every point, any of lt, eq and gt); a pair is out when no two fitting cells and no relation
% they allow meet every comparison its sides say of the two. A cycle through three or more things in one gap is taken
% as able to hold: an L1 may be reported that could never fire, none is hidden. Of an attribute with no value order
% ("is the same as", any attribute) two values known apart, or one known and the other known not to be it.
ordt(T) :- dns(T).  ordt(T) :- vkey(T0,_,_), tcan(T0,T).
c2w(A,B,N,Z1,T,O,Z2,P) :- side(A,B,S), state(A,B,S,N), ccmp2(S,Y1,T0,O,Y2,P), tcan(T0,T), at(A,B,S,Y1,Z1), at(A,B,S,Y2,Z2).
oz(A,B,N,Z,T) :- c2w(A,B,N,Z,T,_,_,_), ordt(T).  oz(A,B,N,Z,T) :- c2w(A,B,N,_,T,_,Z,_), ordt(T).
zp(A,B,N,Z1,Z2,T) :- c2w(A,B,N,Z1,T,_,Z2,_), ordt(T).
fitc(A,B,N,Z,T,C) :- oz(A,B,N,Z,T), ocell(A,B,T,C), not obad(A,B,N,Z,T,C).
cpt(A,B,T,c(K),K,1) :- ocell(A,B,T,c(K)).  cpt(A,B,T,g(K),K,2) :- ocell(A,B,T,g(K)).
crel2(A,B,T,C1,C2,lt) :- cpt(A,B,T,C1,K,M), cpt(A,B,T,C2,L,M2), (K,M) < (L,M2).
crel2(A,B,T,C1,C2,gt) :- cpt(A,B,T,C1,K,M), cpt(A,B,T,C2,L,M2), (K,M) > (L,M2).
crel2(A,B,T,c(K),c(K),eq) :- cpt(A,B,T,c(K),K,1).
crel2(A,B,T,g(K),g(K),R) :- cpt(A,B,T,g(K),K,2), rel3(R).
crel2(A,B,T,lo,C,lt) :- ocell(A,B,T,lo), cpt(A,B,T,C,_,_).  crel2(A,B,T,C,lo,gt) :- ocell(A,B,T,lo), cpt(A,B,T,C,_,_).
crel2(A,B,T,lo,lo,R) :- ocell(A,B,T,lo), rel3(R).
crel2(A,B,T,u,C,none) :- ocell(A,B,T,u), ocell(A,B,T,C), C != u.
crel2(A,B,T,C,u,none) :- ocell(A,B,T,u), ocell(A,B,T,C), C != u.
crel2(A,B,T,u,u,eq) :- ocell(A,B,T,u).  crel2(A,B,T,u,u,none) :- ocell(A,B,T,u).
rel3(lt). rel3(eq). rel3(gt).
rev(lt,gt). rev(gt,lt). rev(eq,eq). rev(none,none).
allow(after,pos,gt). allow(before,pos,lt). allow(same,pos,eq).
allow(O,neg,R) :- allow(O,pos,R0), rev(R,_), R != R0.
ok2(A,B,N,Z1,Z2,T,C1,C2,R) :- zp(A,B,N,Z1,Z2,T), Z1 != Z2, fitc(A,B,N,Z1,T,C1), fitc(A,B,N,Z2,T,C2),
                              crel2(A,B,T,C1,C2,R).
ok2(A,B,N,Z,Z,T,C,C,eq) :- zp(A,B,N,Z,Z,T), fitc(A,B,N,Z,T,C).
bad2(A,B,N,Z1,Z2,T,C1,C2,R) :- ok2(A,B,N,Z1,Z2,T,C1,C2,R), c2w(A,B,N,Z1,T,O,Z2,P), not allow(O,P,R).
bad2(A,B,N,Z1,Z2,T,C1,C2,R) :- ok2(A,B,N,Z1,Z2,T,C1,C2,R), c2w(A,B,N,Z2,T,O,Z1,P), rev(R,R2), not allow(O,P,R2).
sat2(A,B,N,Z1,Z2,T) :- ok2(A,B,N,Z1,Z2,T,C1,C2,R), not bad2(A,B,N,Z1,Z2,T,C1,C2,R).
out(A,B) :- zp(A,B,N,Z1,Z2,T), not sat2(A,B,N,Z1,Z2,T).
out(A,B) :- c2w(A,B,N,Z1,T,same,Z2,pos), not ordt(T), hast(A,B,N,Z1,T,V,pos), hast(A,B,N,Z2,T,W,pos), V != W.
out(A,B) :- c2w(A,B,N,Z1,T,same,Z2,pos), not ordt(T), hast(A,B,N,Z1,T,V,pos), hast(A,B,N,Z2,T,V,neg).
out(A,B) :- c2w(A,B,N,Z1,T,same,Z2,pos), not ordt(T), hast(A,B,N,Z1,T,V,neg), hast(A,B,N,Z2,T,V,pos).
out(A,B) :- c2w(A,B,N,Z1,T,same,Z2,neg), not ordt(T), hast(A,B,N,Z1,T,V,pos), hast(A,B,N,Z2,T,V,pos).

% ---- a defined condition read through its definition (`dalt(C,N)`, `dlit(C,N,Attr,Val,Pol)`: the ways through a
% Def whose literals are all on its own subject) under `no`, `every` and a negation --------
has(A,B,0,Z,T,V,P) :- w0(A,B,Z,T,V,P).
has(A,B,1,Z,T,V,P) :- w1(A,B,Z,T,V,P).  has(A,B,1,Z,T,V,P) :- n1(A,B,Z,T,V,P).
% the instances a definition is asked of: (side's state N, instance Z, condition C)
ask(A,B,N,Z,C) :- cnonep(A,B,S,K,C), state(A,B,S,N), kup(A,B,Z,K), dalt(C,_).
ask(A,B,N,Z,C) :- side(A,B,S), state(A,B,S,N), ccond(S,Y,C,neg), at(A,B,S,Y,Z), dalt(C,_).
ask(A,B,N,Z,C) :- umatch(A,B,S,U,Z), state(A,B,S,N), uccond(S,U,C,_), dalt(C,_).
% a way through C is entailed on Z when each of its literals is; broken when one is contradicted. What a side's
% "every K ... is v" says of Z (`ucond`) counts as Z's own value here (hasu): "every line is `refused`" makes a line
% settled, so "a line is not settled" is out (requests r20, r22)
hasu(A,B,N,Z,T,V,P) :- has(A,B,N,Z,T,V,P).
hasu(A,B,N,Z,T,V,pos) :- umatch(A,B,S,U,Z), state(A,B,S,N), ucond(S,U,T,V,pos).
unent(A,B,N,Z,C,W) :- ask(A,B,N,Z,C), dlit(C,W,T,V,pos), not hasu(A,B,N,Z,T,V,pos).
negd(A,B,N,Z,T,V) :- has(A,B,N,Z,T,V,neg).
negd(A,B,N,Z,T,V) :- hasu(A,B,N,Z,T,W,pos), dlit(_,_,T,V,_), V != W.
unent(A,B,N,Z,C,W) :- ask(A,B,N,Z,C), dlit(C,W,T,V,neg), not negd(A,B,N,Z,T,V).
ent(A,B,N,Z,C) :- ask(A,B,N,Z,C), dalt(C,W), not unent(A,B,N,Z,C,W).
brk(A,B,N,Z,C,W) :- ask(A,B,N,Z,C), dlit(C,W,T,V,pos), negd(A,B,N,Z,T,V).
brk(A,B,N,Z,C,W) :- ask(A,B,N,Z,C), dlit(C,W,T,V,neg), hasu(A,B,N,Z,T,V,pos).
live(A,B,N,Z,C) :- ask(A,B,N,Z,C), dalt(C,W), not brk(A,B,N,Z,C,W).
refuted(A,B,N,Z,C) :- ask(A,B,N,Z,C), not live(A,B,N,Z,C).
out(A,B) :- cnonep(A,B,S,K,C), state(A,B,S,N), kup(A,B,Z,K), ent(A,B,N,Z,C).
out(A,B) :- side(A,B,S), state(A,B,S,N), ccond(S,Y,C,neg), at(A,B,S,Y,Z), ent(A,B,N,Z,C).
% "every K <restrictions> is C" (uall, urel, uattr; ucond, uccond): each instance of K with the restrictions is C
ucand(A,B,S,U,Z) :- side(A,B,S), uall(S,U,K), kup(A,B,Z,K).
umiss(A,B,S,U,Z) :- ucand(A,B,S,U,Z), urel(S,Q,U,W), at(A,B,S,W,Zw), not rw(A,B,Q,Z,Zw,pos).
umiss(A,B,S,U,Z) :- ucand(A,B,S,U,Z), state(A,B,S,N), uattr(S,U,T,V), not has(A,B,N,Z,T,V,pos).
% a value it has not (unattr, b309): met by another value known, or the value known not to hold
unmet(A,B,S,U,Z,T,V) :- ucand(A,B,S,U,Z), state(A,B,S,N), unattr(S,U,T,V), has(A,B,N,Z,T,W,pos), W != V.
unmet(A,B,S,U,Z,T,V) :- ucand(A,B,S,U,Z), state(A,B,S,N), unattr(S,U,T,V), has(A,B,N,Z,T,V,neg).
umiss(A,B,S,U,Z) :- ucand(A,B,S,U,Z), unattr(S,U,T,V), not unmet(A,B,S,U,Z,T,V).
% a row or state to a K2 of the box's own (urex, b309: "every file that covers a line"): met by a K2 known so related
urexm(A,B,S,U,Q,s,K,Z) :- ucand(A,B,S,U,Z), urex(S,U,Q,s,K), rw(A,B,Q,Z,Zk,pos), kup(A,B,Zk,K).
urexm(A,B,S,U,Q,o,K,Z) :- ucand(A,B,S,U,Z), urex(S,U,Q,o,K), rw(A,B,Q,Zk,Z,pos), kup(A,B,Zk,K).
umiss(A,B,S,U,Z) :- ucand(A,B,S,U,Z), urex(S,U,Q,D,K), not urexm(A,B,S,U,Q,D,K,Z).
umatch(A,B,S,U,Z) :- ucand(A,B,S,U,Z), not umiss(A,B,S,U,Z).
out(A,B) :- umatch(A,B,S,U,Z), state(A,B,S,N), ucond(S,U,T,V,pos), has(A,B,N,Z,T,W,pos), V != W.
out(A,B) :- umatch(A,B,S,U,Z), state(A,B,S,N), ucond(S,U,T,V,pos), has(A,B,N,Z,T,V,neg).
out(A,B) :- umatch(A,B,S,U,Z), state(A,B,S,N), ucond(S,U,T,V,neg), has(A,B,N,Z,T,V,pos).
out(A,B) :- umatch(A,B,S,U,Z), uccond(S,U,C,pos), cw(A,B,Z,C,neg).
out(A,B) :- umatch(A,B,S,U,Z), uccond(S,U,C,neg), cw(A,B,Z,C,pos).
out(A,B) :- umatch(A,B,S,U,Z), state(A,B,S,N), uccond(S,U,C,pos), refuted(A,B,N,Z,C).
out(A,B) :- umatch(A,B,S,U,Z), state(A,B,S,N), uccond(S,U,C,neg), ent(A,B,N,Z,C).
% "every K <restrictions> Vs the X" (uscope, b240 phase 21): an instance known not in the state with X is out
out(A,B) :- umatch(A,B,S,U,Z), uscope(S,U,Q,W,pos), at(A,B,S,W,Zw), rw(A,B,Q,Z,Zw,neg).
out(A,B) :- umatch(A,B,S,U,Z), uscope(S,U,Q,W,neg), at(A,B,S,W,Zw), rw(A,B,Q,Z,Zw,pos).
% "the T of every K <restrictions> is (P) after the T of Y" (ucmp, b319): each such instance compared as by ccmp2
c2w(A,B,N,Z,T,O,Zy,P) :- umatch(A,B,S,U,Z), state(A,B,S,N), ucmp(S,U,T0,O,Y,P), tcan(T0,T), at(A,B,S,Y,Zy).
% "every K <restrictions> Vs a K2" (uex): an instance known in the state with no K2 (rnone) is out
out(A,B) :- umatch(A,B,S,U,Z), uex(S,U,Q,K), side(A,B,S2), rnone(S2,Q,X,kind(K2)), at(A,B,S2,X,Z), subeq(K,K2).
% "every K <restrictions> is one of v, w" (uin(R,U,T,V) of each value, b240): each such instance has one of them,
% so a value outside them (`absent` among them) is out, and so is each of them said not of it
uinw(A,B,N,Z,S,U,T) :- umatch(A,B,S,U,Z), state(A,B,S,N), uin(S,U,T,_).
uinv(A,B,S,U,T,V) :- side(A,B,S), uin(S,U,T,V).
out(A,B) :- uinw(A,B,N,Z,S,U,T), has(A,B,N,Z,T,W,pos), not uinv(A,B,S,U,T,W).
uinok(A,B,N,Z,S,U,T) :- uinw(A,B,N,Z,S,U,T), uinv(A,B,S,U,T,V), not has(A,B,N,Z,T,V,neg).
out(A,B) :- uinw(A,B,N,Z,S,U,T), not uinok(A,B,N,Z,S,U,T).
% "the number of Ks that P is more than n" (b240, construct #3): `ccount(R,X,B,N)` of the K X it counts, X's
% restrictions `csig(R,X,L,Y,Pol)` (an edge L, r(Q) from X or i(Q) into X, to Y) and `csiga(R,X,T,V,Pol)`. Two sides
% that count one set of things (their counted Ks restricted alike under this unification) with bounds that no number
% of things meets both of never fire together (`#count`, as two counts of one act are read below)
cz(A,B,S,Z,I) :- side(A,B,S), ccount(S,X,_,_), at(A,B,S,X,Z), I = (S,X).
csg(A,B,S,Z,r(L,Zy,P)) :- side(A,B,S), csig(S,X,L,Y,P), at(A,B,S,X,Z), at(A,B,S,Y,Zy).
csg(A,B,S,Z,a(T,V,P)) :- side(A,B,S), csiga(S,X,T,V,P), at(A,B,S,X,Z).
cdif(A,B,Z1,Z2) :- cz(A,B,A,Z1,_), cz(A,B,B,Z2,_), csg(A,B,A,Z1,G), not csg(A,B,B,Z2,G).
cdif(A,B,Z1,Z2) :- cz(A,B,A,Z1,_), cz(A,B,B,Z2,_), csg(A,B,B,Z2,G), not csg(A,B,A,Z1,G).
cnum(0..M) :- M = #max{ N+1 : ccount(_,_,_,N) }, M >= 0.
cadm(S,X,M) :- ccount(S,X,least,N), cnum(M), M >= N.    cadm(S,X,M) :- ccount(S,X,most,N), cnum(M), M <= N.
cadm(S,X,N) :- ccount(S,X,exactly,N).                    cadm(S,X,M) :- ccount(S,X,more,N), cnum(M), M > N.
cadm(S,X,M) :- ccount(S,X,fewer,N), cnum(M), M < N.
out(A,B) :- cz(A,B,A,Z1,(A,X)), cz(A,B,B,Z2,(B,Y)), not cdif(A,B,Z1,Z2), #count{ M : cadm(A,X,M), cadm(B,Y,M) } = 0.

% ---- invariants (b542): a line of always or never, its ways to break as rules brk(W,I) that scripts/spec_solve_invariant
% writes beside the facts. W is a state: `st(A,B,N)`, what the pair says holds together at state N (no set of a response
% is in it: an act that would break an invariant is no reason to hide its clash); `al(R)`, what R says by itself;
% `iv(...)`, what invariants say holds where they apply. A pair is out of a state that breaks an invariant, but where
% one side by itself says the broken state: a line may speak of one (a job in a circle), and is checked there.
% `irel(Q)`, `iattr(T)`, `ival(T,V)`, `ikind(K)`, `icode(C)`, `iapart(K)`, `inorel(Q,K)`, `inoany(Q,K,L)` and
% `inoval(K,T,V)` are what the invariants speak of: nothing else of a pair is lifted, nothing at all with none (`ivs`).
#defined ivs/0.    #defined irel/1.   #defined iattr/1.  #defined ival/2.   #defined ikind/1.  #defined icode/1.
#defined iapart/1. #defined inorel/2. #defined inoany/3. #defined inoval/3. #defined iway/2.   #defined ipair/2.
#defined brk/2.    #defined kthing/4.
subeq(K,K) :- ikind(K).
out(A,B) :- brk(st(A,B,_),I), not brk(al(A),I), not brk(al(B),I).
% the kinds asked of a thing: those the invariants speak of, and those a "no K" of such a relation does
iwant(K) :- ikind(K).  iwant(K) :- irel(Q), rnone(_,Q,kind(K),_).  iwant(K) :- irel(Q), rnone(_,Q,_,kind(K)).
% what a pair says holds together at each of its states
stn(A,B,N) :- ivs, state(A,B,_,N).
kisa(st(A,B,N),Z,K) :- stn(A,B,N), kup(A,B,Z,K), iwant(K).
kisa(st(A,B,N),X,K) :- stn(A,B,N), aterm(A,B,_,X,K2), subeq(K2,K), iwant(K).
kcode(st(A,B,N),Z,C) :- stn(A,B,N), side(A,B,S), named(S,Y,C), icode(C), at(A,B,S,Y,Z).
kval(st(A,B,0),Z,T,V,P) :- iattr(T), w0(A,B,Z,T,V,P).
kval(st(A,B,1),Z,T,V,P) :- iattr(T), n1(A,B,Z,T,V,P).
kval(st(A,B,1),Z,T,V,P) :- iattr(T), late(A,B,_), w0(A,B,Z,T,V,P), not moved(A,B,Z,T).
krel(st(A,B,N),Q,X,Y,P) :- irel(Q), rw(A,B,Q,X,Y,P), stn(A,B,N).
knr(st(A,B,N),Q,s,Z,K) :- irel(Q), side(A,B,S), rnone(S,Q,kind(K),Y), at(A,B,S,Y,Z), stn(A,B,N).
knr(st(A,B,N),Q,o,Z,K) :- irel(Q), side(A,B,S), rnone(S,Q,X,kind(K)), at(A,B,S,X,Z), stn(A,B,N).
kna(st(A,B,N),Q,K,L) :- irel(Q), side(A,B,S), rnone(S,Q,kind(K),kind(L)), stn(A,B,N).
knv(st(A,B,N),K,T,V) :- iattr(T), state(A,B,S,N), none(S,K,T,V).
% what one requirement says by itself
sole(R,X,Z) :- ivs, canon(R,X,Z).  sole(R,X,X) :- ivs, term(R,X), not role(R,X,_).
kisa(al(R),Z,K) :- sole(R,X,Z), role(R,X,K2), subeq(K2,K), iwant(K).
kisa(al(R),X,K) :- sole(R,X,X), akind(X,K2), subeq(K2,K), iwant(K).
kcode(al(R),Z,C) :- named(R,X,C), icode(C), sole(R,X,Z).
kval(al(R),Z,T,V,P) :- iattr(T), cond(R,X,T,V,P), sole(R,X,Z).
krel(al(R),Q,X,Y,P) :- irel(Q), crel(R,Q,X1,Y1,P), sole(R,X1,X), sole(R,Y1,Y).
knr(al(R),Q,s,Z,K) :- irel(Q), rnone(R,Q,kind(K),Y), sole(R,Y,Z).
knr(al(R),Q,o,Z,K) :- irel(Q), rnone(R,Q,X,kind(K)), sole(R,X,Z).
kna(al(R),Q,K,L) :- irel(Q), rnone(R,Q,kind(K),kind(L)).
knv(al(R),K,T,V) :- iattr(T), none(R,K,T,V).
% what holds where two invariants apply, each in one way of its While clause, and where one does: things of each apart
iside(iv(I,K,J,L),I,K) :- ipair(I,J), iway(I,K), iway(J,L).  iside(iv(I,K,J,L),J,L) :- ipair(I,J), iway(I,K), iway(J,L).
iside(iv(I,K),I,K) :- ipair(I,_), iway(I,K).                 iside(iv(J,K),J,K) :- ipair(_,J), iway(J,K).
% `iwh(S,W)`: S is the joint state W as the two While clauses say it by themselves, without what an "always" adds
iwh(wh(iv(I,K,J,L)),iv(I,K,J,L)) :- iside(iv(I,K,J,L),_,_).
ibase(W,I,K) :- iside(W,I,K).                                ibase(S,I,K) :- iwh(S,W), iside(W,I,K).
kisa(W,X,K) :- kthing(W,X,K2,_), subeq(K2,K).                kbase(W,X,K) :- kthing(W,X,K2,b), subeq(K2,K).
% what follows in any state: a value rules out every other, "no K" each K and each kind of it, and a relation of
% cardinality one every other thing of the kind (not between invariants, whose things may be one)
kval(W,X,T,V,neg) :- kval(W,X,T,U,pos), ival(T,V), U != V.
iwant(K) :- iattr(T), none(_,K,T,_).                          kval(W,X,T,V,neg) :- knv(W,K,T,V), kisa(W,X,K).
knr(W,Q,o,X,L) :- kna(W,Q,K,L), kisa(W,X,K).                knr(W,Q,s,Y,K) :- kna(W,Q,K,L), kisa(W,Y,L).
krel(W,Q,X,Y,neg) :- knr(W,Q,o,X,K), kisa(W,Y,K).             krel(W,Q,X,Y,neg) :- knr(W,Q,s,Y,K), kisa(W,X,K).
ifun(Q) :- irel(Q), fun(Q).
krel(W,Q,X,Y,neg) :- ifun(Q), krel(W,Q,X,Z,pos), kisa(W,Z,K), kisa(W,Y,K), Y != Z, not ibase(W,_,_).
knorel(W,Q,D,X,K) :- knr(W,Q,D,X,K2), inorel(Q,K), subeq(K,K2).
knoany(W,Q,K,L) :- kna(W,Q,K2,L2), inoany(Q,K,L), subeq(K,K2), subeq(L,L2).
knoval(W,K,T,V) :- knv(W,K2,T,V), inoval(K,T,V), subeq(K,K2).
kapart(W,X,Y) :- iapart(K), kisa(W,X,K), kisa(W,Y,K), X != Y, not ibase(W,_,_).
% a joint state that cannot be: the two While clauses by themselves have a value or a relation both hold and not hold of
% the same things. A break that what an "always" adds brings about is a real one, so it is not judged here
inot(W) :- iwh(S,W), kval(S,X,T,V,pos), kval(S,X,T,V,neg).
inot(W) :- iwh(S,W), krel(S,Q,X,Y,pos), krel(S,Q,X,Y,neg).
ijoint(I,J,iv(I,K,J,L)) :- iwh(_,iv(I,K,J,L)), not inot(iv(I,K,J,L)).
% two invariants contradict each other when some state in which both apply can be, and every such state breaks one of
% them (an L1), neither broken by its own While clause
ibad(W) :- iside(W,I,_), brk(W,I).
iopen(I,J) :- ijoint(I,J,W), not ibad(W).
ivoid(I) :- iside(iv(I,K),_,_), ibad(iv(I,K)).
contra(I,J) :- ijoint(I,J,_), not iopen(I,J), not ivoid(I), not ivoid(J).
#show contra/2.

% ---- L1: the clash of a pair, under one unification ---------------------------------------------------------------
% A pair that cannot fire together under this unification is out, or unfit: soft, so that one pair never makes the
% program UNSAT and hides every other finding.
ok(A,B) :- pair(A,B), not out(A,B), not unfit(A,B).
% the restrictions of B's object (its kind, its `for`) are entailed by A's object, or the other way round
% (an obligation on every K, `each(R,X)` of a codified-2 line (spec_lf_facts), binds each K its restrictions allow:
% what the other side says of its K need only agree with them, which the unification already asks. A codified-1
% line's `every(R,X)` is left unread, as it was, until its files are reworded: its findings stay as they were.)
gap(A,B,X,Y) :- map(A,B,Y,X), oattr(B,Y,T,W), not oattr(A,X,T,W), not each(A,X).
gap(A,B,X,Y) :- map(A,B,Y,X), orel(B,Q,Y,Z), not relby(A,B,X,Q,Z), not each(A,X).
relby(A,B,X,Q,Z) :- map(A,B,Y,X), orel(B,Q,Y,Z), orel(A,Q,X,X2), same(A,B,X2,Z).
pag(A,B,X,Y) :- map(A,B,Y,X), oattr(A,X,T,W), not oattr(B,Y,T,W), not each(B,Y).
pag(A,B,X,Y) :- map(A,B,Y,X), orel(A,Q,X,X2), not relof(A,B,Y,Q,X2), not each(B,Y).
relof(A,B,Y,Q,X2) :- map(A,B,Y,X), orel(A,Q,X,X2), orel(B,Q,Y,Z), same(A,B,X2,Z).
% and a row's restriction on the object in its second place ("a worktree that holds a file": orel(R,Q,file,worktree)),
% read the same way (b314)
gap(A,B,X,Y) :- map(A,B,Y,X), orel(B,Q,Z,Y), not relbyi(A,B,X,Q,Z), not each(A,X).
relbyi(A,B,X,Q,Z) :- map(A,B,Y,X), orel(B,Q,Z,Y), orel(A,Q,X2,X), same(A,B,X2,Z).
pag(A,B,X,Y) :- map(A,B,Y,X), orel(A,Q,X2,X), not relofi(A,B,Y,Q,X2), not each(B,Y).
relofi(A,B,Y,Q,X2) :- map(A,B,Y,X), orel(A,Q,X2,X), orel(B,Q,Z,Y), same(A,B,X2,Z).
% a negated restriction of an object (`onattr(R,X,T,V)`: its T is not V, spec_lf_quant, b197) is entailed by the
% same negated restriction on the other side's object, or by a value of T there other than V: an attribute holds one
% value, so a value rules out every other, `absent` included (b232)
gap(A,B,X,Y) :- map(A,B,Y,X), onattr(B,Y,T,W), not onattrby(A,B,X,T,W), not each(A,X).
onattrby(A,B,X,T,W) :- map(A,B,Y,X), onattr(B,Y,T,W), onattr(A,X,T,W).
onattrby(A,B,X,T,W) :- map(A,B,Y,X), onattr(B,Y,T,W), oattr(A,X,T,V), V != W.
pag(A,B,X,Y) :- map(A,B,Y,X), onattr(A,X,T,W), not onattrof(A,B,Y,T,W), not each(B,Y).
onattrof(A,B,Y,T,W) :- map(A,B,Y,X), onattr(A,X,T,W), onattr(B,Y,T,W).
onattrof(A,B,Y,T,W) :- map(A,B,Y,X), onattr(A,X,T,W), oattr(B,Y,T,V), V != W.
% so is one over a row or a state (`onrel(R,X,Q,D,O)`: X is not related by Q to O, a term or kind(K) for "no K"; D
% the side X is on; spec_lf_quant, b240 phase 12)
gap(A,B,X,Y) :- map(A,B,Y,X), onrel(B,Y,Q,D,O), not onrelby(A,B,X,Q,D,O), not each(A,X).
onrelby(A,B,X,Q,D,O) :- map(A,B,Y,X), onrel(B,Y,Q,D,O), onrel(A,X,Q,D,O).
onrelby(A,B,X,Q,D,O) :- map(A,B,Y,X), onrel(B,Y,Q,D,O), onrel(A,X,Q,D,O2), same(A,B,O2,O).
pag(A,B,X,Y) :- map(A,B,Y,X), onrel(A,X,Q,D,O), not onrelof(A,B,Y,Q,D,O), not each(B,Y).
onrelof(A,B,Y,Q,D,O) :- map(A,B,Y,X), onrel(A,X,Q,D,O), onrel(B,Y,Q,D,O).
onrelof(A,B,Y,Q,D,O) :- map(A,B,Y,X), onrel(A,X,Q,D,O), onrel(B,Y,Q,D,O2), same(A,B,O,O2).
% an object with its recipient (`pair`) is restricted as its parts are: a gap of either part is the pair's (b314)
gap(A,B,pair(X1,X2),pair(Y1,Y2)) :- same(A,B,pair(X1,X2),pair(Y1,Y2)), gap(A,B,X1,Y1).
gap(A,B,pair(X1,X2),pair(Y1,Y2)) :- same(A,B,pair(X1,X2),pair(Y1,Y2)), gap(A,B,X2,Y2).
pag(A,B,pair(X1,X2),pair(Y1,Y2)) :- same(A,B,pair(X1,X2),pair(Y1,Y2)), pag(A,B,X1,Y1).
pag(A,B,pair(X1,X2),pair(Y1,Y2)) :- same(A,B,pair(X1,X2),pair(Y1,Y2)), pag(A,B,X2,Y2).
% each side's responses lifted to the pair first (`ra`, `rb`, `sa`, `sb`, `ua`, `ub`, `xa`, `xb`), so a clash is joined on the pair and the
% event at once, never on an event (print, exit_error) that thousands of lines share
ra(A,B,P,E,D,X) :- pair(A,B), resp(A,_,P,E,D,X).  rb(A,B,P,E,D,Y) :- pair(A,B), resp(B,_,P,E,D,Y).
sa(A,B,X,T,V) :- pair(A,B), set(A,_,X,T,V).        sb(A,B,Y,T,W) :- pair(A,B), set(B,_,Y,T,W).
cl(A,B,pos_neg) :- ok(A,B), ra(A,B,pos,E,D1,X), rb(A,B,neg,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y),
                      not gap(A,B,X,Y).
cl(A,B,neg_pos) :- ok(A,B), ra(A,B,neg,E,D1,X), rb(A,B,pos,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y),
                      not pag(A,B,X,Y).
cl(A,B,set) :- ok(A,B), sa(A,B,X,T,V), sb(A,B,Y,T,W), same(A,B,X,Y), V != W.
% a request forbidden by a "shall not" of a key that covers its own (b571): one doer, one object before the
% parameters' things, and each thing the covering key's parameters name the same as the covered one's
eqs(A,B,A,X,B,Y) :- same(A,B,X,Y).  eqs(A,B,B,Y,A,X) :- same(A,B,X,Y).
covd(A,B,S1,I,S2,J) :- side(A,B,S1), side(A,B,S2), S1 != S2, resp(S1,I,_,E1,_,_), resp(S2,J,_,E2,_,_), kcov(E1,E2),
                       #count{ P : rqt(S1,I,P,T1), rqt(S2,J,P,T2), not eqs(A,B,S1,T1,S2,T2) } = 0.
cl(A,B,pos_neg) :- ok(A,B), covd(A,B,B,J,A,I), resp(A,I,pos,_,D1,_), resp(B,J,neg,_,D2,_), rqo(A,I,_,X),
                      rqo(B,J,_,Y), doer(A,B,D1,D2), same(A,B,X,Y), not gap(A,B,X,Y).
cl(A,B,neg_pos) :- ok(A,B), covd(A,B,A,I,B,J), resp(A,I,neg,_,D1,_), resp(B,J,pos,_,D2,_), rqo(A,I,_,X),
                      rqo(B,J,_,Y), doer(A,B,D1,D2), same(A,B,X,Y), not pag(A,B,X,Y).
cl(A,B,exit) :- ok(A,B), ra(A,B,pos,exit_ok,D1,_), rb(A,B,pos,exit_error,D2,_), doer(A,B,D1,D2).
cl(A,B,exit) :- ok(A,B), ra(A,B,pos,exit_error,D1,_), rb(A,B,pos,exit_ok,D2,_), doer(A,B,D1,D2).
cl(A,B,outcome) :- ok(A,B), ra(A,B,pos,O1,D1,_), rb(A,B,pos,O2,D2,_), oclash(O1,O2), doer(A,B,D1,D2).
cl(A,B,change) :- ok(A,B), ra(A,B,pos,change_nothing,D1,_), rb(A,B,pos,E,D2,_), not quiet(E),
                     not own(A,E), doer(A,B,D1,D2).
cl(A,B,change) :- ok(A,B), rb(A,B,pos,change_nothing,D2,_), ra(A,B,pos,E,D1,_), not quiet(E),
                     not own(B,E), doer(A,B,D1,D2).
cl(A,B,halt) :- ok(A,B), ra(A,B,pos,H,D1,_), halt(H), rb(A,B,pos,E,D2,_), not quiet(E), doer(A,B,D1,D2).
cl(A,B,halt) :- ok(A,B), rb(A,B,pos,H,D2,_), halt(H), ra(A,B,pos,E,D1,_), not quiet(E), doer(A,B,D1,D2).
% only: a V by its agent of a thing known to fall outside its restrictor (an attribute of another value there)
oa1(A,B,E,D,X) :- pair(A,B), only(A,_,E,D,X).  ob1(A,B,E,D,Y) :- pair(A,B), only(B,_,E,D,Y).
zval(A,B,Z,T,W) :- side(A,B,S), oattr(S,Y,T,W), at(A,B,S,Y,Z).  zval(A,B,Z,T,W) :- pos(A,B,_,Z,T,W).
outside(A,B,S,Z) :- side(A,B,S), rattr(S,X,T,V), at(A,B,S,X,Z), zval(A,B,Z,T,W), V != W.
cl(A,B,only) :- ok(A,B), oa1(A,B,E,D1,X), rb(A,B,pos,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y),
                   at(A,B,A,X,Z), outside(A,B,A,Z).
cl(A,B,only) :- ok(A,B), ob1(A,B,E,D2,Y), ra(A,B,pos,E,D1,X), doer(A,B,D1,D2), same(A,B,X,Y),
                   at(A,B,B,Y,Z), outside(A,B,B,Z).
% counts: two counts of one act by one doer on one thing, alike restricted, that no number of things meets both of
% (`adm(R,I,M)`: the count of act I of R admits M things; the numbers from 0 to one past the largest count's)
num(0..M) :- M = #max{ N+1 : count(_,_,_,_,_,_,N) }, M >= 0.
adm(R,I,M) :- count(R,I,_,_,_,least,N), num(M), M >= N.    adm(R,I,M) :- count(R,I,_,_,_,most,N), num(M), M <= N.
adm(R,I,N) :- count(R,I,_,_,_,exactly,N).                 adm(R,I,M) :- count(R,I,_,_,_,more,N), num(M), M > N.
adm(R,I,M) :- count(R,I,_,_,_,fewer,N), num(M), M < N.
ka(A,B,I,E,D,X) :- pair(A,B), count(A,I,E,D,X,_,_).  kb(A,B,J,E,D,Y) :- pair(A,B), count(B,J,E,D,Y,_,_).
cl(A,B,count) :- ok(A,B), ka(A,B,I,E,D1,X), kb(A,B,J,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y), not gap(A,B,X,Y),
                    not pag(A,B,X,Y), #count{ M : adm(A,I,M), adm(B,J,M) } = 0.
% orders: two orders of one act by one doer on one thing, by one attribute in opposite directions (b275); nothing else
% is proved of an order (decision 0093)
oxa(A,B,E,D,X,T,Dir) :- pair(A,B), ordx(A,_,E,D,X,T,Dir).  oxb(A,B,E,D,Y,T,Dir) :- pair(A,B), ordx(B,_,E,D,Y,T,Dir).
opp(ascending,descending).  opp(descending,ascending).
cl(A,B,order) :- ok(A,B), oxa(A,B,E,D1,X,T,O1), oxb(A,B,E,D2,Y,T,O2), opp(O1,O2), doer(A,B,D1,D2), same(A,B,X,Y).
ua(A,B,D,X) :- pair(A,B), uses(A,D,X).   ub(A,B,D,Y) :- pair(A,B), uses(B,D,Y).
xa(A,B,D,X) :- pair(A,B), nouse(A,D,X).  xb(A,B,D,Y) :- pair(A,B), nouse(B,D,Y).
cl(A,B,use) :- ok(A,B), ua(A,B,D1,X), xb(A,B,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y).
cl(A,B,use) :- ok(A,B), xa(A,B,D1,X), ub(A,B,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y).
% a clash whose witness merges onto an instance a prose condition one side states (`prose(C)`: no Def) and something
% the other side states of it that the first does not: a definition of C could refute it, so it is L6, not L1
lit(A,B,S,Z,c(T,V,P)) :- side(A,B,S), cond(S,Y,T,V,P), at(A,B,S,Y,Z).
lit(A,B,S,Z,k(C,P)) :- side(A,B,S), ccond(S,Y,C,P), at(A,B,S,Y,Z).
lit(A,B,S,Z1,r(Q,Z2,P)) :- side(A,B,S), crel(S,Q,Y1,Y2,P), at(A,B,S,Y1,Z1), at(A,B,S,Y2,Z2).
lit(A,B,S,Z2,i(Q,Z1,P)) :- side(A,B,S), crel(S,Q,Y1,Y2,P), at(A,B,S,Y1,Z1), at(A,B,S,Y2,Z2).
dep(A,B,C) :- lit(A,B,S,Z,k(C,_)), prose(C), side(A,B,S2), S2 != S, lit(A,B,S2,Z,L), not lit(A,B,S,Z,L).
depends(A,B) :- dep(A,B,_).
% L7: a "shall not" that forbids what a "may" permits, of one doer and one thing, where both fire; not a clash
cl(A,B,may) :- ok(A,B), ra(A,B,may,E,D1,X), rb(A,B,neg,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y), not gap(A,B,X,Y).
cl(A,B,may) :- ok(A,B), ra(A,B,neg,E,D1,X), rb(A,B,may,E,D2,Y), doer(A,B,D1,D2), same(A,B,X,Y), not pag(A,B,X,Y).
forbid(A,B) :- cl(A,B,may).
#show forbid/2.
clash(A,B,W) :- cl(A,B,W), not depends(A,B), W != may.
maybe(A,B,W,C) :- cl(A,B,W), dep(A,B,C), W != may.
#show maybe/4.
% a requirement whose own pre-state is inconsistent, or that demands opposite things of itself
cd(R,Z,T,V,P) :- cond(R,X,T,V,P), canon(R,X,Z).  ccd(R,Z,C,P) :- ccond(R,X,C,P), canon(R,X,Z).
self(R) :- cd(R,X,T,V,pos), cd(R,X,T,W,pos), V < W.
self(R) :- cd(R,X,T,V,pos), cd(R,X,T,V,neg).
self(R) :- ccd(R,X,C,pos), ccd(R,X,C,neg).
self(R) :- crel(R,Q,X,Y,pos), crel(R,Q,X,Y,neg).
self(R) :- none(R,K,T,V), role(R,X,K2), subeq(K2,K), cond(R,X,T,V,pos).
self(R) :- cnone(R,K,C), role(R,X,K2), subeq(K2,K), ccond(R,X,C,pos).
self(R) :- free(R,X), holds(R,_,X).
self(R) :- set(R,_,X,T,V), set(R,_,X,T,W), V < W.
self(R) :- resp(R,_,pos,E,D,X), resp(R,_,neg,E,D,X).
% two responses of one line (i1635, consistency r67, r68): an act obliged on every K (`each(R,X)`) and forbidden on a
% K Y of a kind of it, by one doer. A clash unless Y's values rule out X's restrictions; X restricted by anything but
% an attribute's value is left alone, as Y may meet it. Each a value's restriction alone and Y's the negation of X's
% is no clash but the one restriction said twice (`repeats(R)`, an L2 naming holds-exactly).
wsame(R,X,Y) :- each(R,X), resp(R,_,pos,E,D,X), resp(R,_,neg,E,D,Y), X != Y, role(R,X,K), role(R,Y,K2), subeq(K2,K).
wobj(R,X) :- wsame(R,X,_).  wobj(R,Y) :- wsame(R,_,Y).
wrest(R,X) :- wobj(R,X), orel(R,_,X,_).  wrest(R,X) :- wobj(R,X), orel(R,_,_,X).
wrest(R,X) :- wobj(R,X), onrel(R,X,_,_,_).
wn(R,X,N) :- wobj(R,X), N = #count{ T,V,p : oattr(R,X,T,V) ; T,V,n : onattr(R,X,T,V) }.
wout(R,X,Y) :- wsame(R,X,Y), oattr(R,X,T,V), oattr(R,Y,T,W), V != W.
wout(R,X,Y) :- wsame(R,X,Y), oattr(R,X,T,V), onattr(R,Y,T,V).
wout(R,X,Y) :- wsame(R,X,Y), onattr(R,X,T,V), oattr(R,Y,T,V).
wout(R,X,Y) :- wsame(R,X,Y), wrest(R,X).
self(R) :- wsame(R,X,Y), not wout(R,X,Y).
wcomp(R,X,Y) :- wsame(R,X,Y), onattr(R,X,T,V), oattr(R,Y,T,V).
wcomp(R,X,Y) :- wsame(R,X,Y), oattr(R,X,T,V), onattr(R,Y,T,V).
repeats(R) :- wcomp(R,X,Y), role(R,X,K), role(R,Y,K), wn(R,X,1), wn(R,Y,1), not wrest(R,X), not wrest(R,Y).
#show repeats/1.
clash(R,R,self) :- self(R).
#show clash/3.

% ---- L3: a set whose pre-value (its own condition, or none) has no transition to the new value -------------------
edge(T,U,V) :- trans(_,T,U,V).  moving(T) :- edge(T,_,_).  entered(T,V) :- edge(T,_,V).
% (a value's absence, `absent` (b240), is no value: a set from it is a set from none, and no path need reach it)
bad_set(R,T,U,V) :- set(R,_,X,T,V), cond(R,X,T,U,pos), U != V, U != absent, moving(T), not edge(T,U,V).
known(R,X,T) :- cond(R,X,T,U,pos), U != absent.
bad_set(R,T,none,V) :- set(R,_,X,T,V), not known(R,X,T), moving(T), not entered(T,V).
#show bad_set/4.
% ---- L4: a value a requirement's pre-state needs that no path reaches from an initial value -----------------------
reach(T,V) :- initial(_,T,V).  reach(T,W) :- reach(T,V), edge(T,V,W).
unreachable(R,T,V) :- cond(R,_,T,V,pos), V != absent, moving(T), not reach(T,V).
#show unreachable/3.
% ---- L5: an untriggered positive event obligation, with the triggered requirements that react to its event -------
% holding a resource is a state, not an event ("every stage shall hold the initiative lock" is no G p trap)
stative(set(T,V)) :- resp(_,_,_,set(T,V),_,_).  stative(hold(S)) :- resp(_,_,_,hold(S),_,_).  stative(change_nothing).
l5(R,E) :- resp(R,_,pos,E,_,_), not trg(R), not stative(E).
reacts(E) :- l5(_,E), trig(_,_,E,_,_).
lint(R,E,T) :- l5(R,E), trig(T,_,E,_,_).
lint(R,E,none) :- l5(R,E), not reacts(E).
#show lint/3.

% ---- the witness of one pair (a normal solve with focus(A,B)): it clashes, and its merged pre-state is shown -----
% The pairs a witness is asked of are facts focus(A,B) (an L1) and focusm(A,B) (an L6: a witness that clashes and
% depends on a prose condition) of the part `witness`, ground on the same Control after the check's brave solve, for
% every such pair at once: pairs share no atom, so one model holds a witness of each. (Externals, one per pair of
% each kind, made every solve call cost the whole set of them.)
hit(A,B) :- clash(A,B,W), W != self.  hitm(A,B) :- maybe(A,B,_,_).
#program witness.
:- focus(A,B), pair(A,B), not hit(A,B).
:- focusm(A,B), pair(A,B), not hitm(A,B).
foc(A,B) :- focus(A,B).  foc(A,B) :- focusm(A,B).
pre(A,B,Z,T,V,P) :- foc(A,B), w0(A,B,Z,T,V,P).
pre(A,B,Z,T,V,P) :- foc(A,B), n1(A,B,Z,T,V,P).
prec(A,B,Z,C,P) :- foc(A,B), cw(A,B,Z,C,P).
#show pre/6.  #show prec/5.
