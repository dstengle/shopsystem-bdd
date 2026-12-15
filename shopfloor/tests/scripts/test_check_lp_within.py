"""grammar/check.lp's two responses of one line (i1635, consistency r67, r68): an act obliged on every stage of a
restriction and forbidden on a stage of another, by one doer. A forbidden stage that can meet the obligation's
restriction is a clash of the line with itself (an L1); a forbidden stage restricted by the negation of the
obligation's one restriction is the restriction said twice (`repeats`, an L2); a forbidden stage the restriction
rules out by its value is neither. Inline facts in the schema of design-r3 §3, as test_check_lp."""
from test_check_lp import DOM, solve

LINE = ('trig(R,ran,"`work start`",a_person,none). form(R,when). cnl4(R). role(R,x4,k_stage). each(R,x4). '
        'resp(R,1,pos,e_print,a_work_run,x4). role(R,x5,{kind}). resp(R,2,neg,e_print,a_work_run,x5). ')
VALUES = "val(k_stage,t_status,v_done). val(k_stage,t_status,v_open). "


def line(every, forbidden, kind="k_stage"):
    """The facts of r1: every stage whose restrictions are `every` printed, a stage of `forbidden` not printed."""
    body = LINE.format(kind=kind) + every.replace("X", "x4") + forbidden.replace("X", "x5")
    return body.replace("(R,", '("r1",').replace("(R)", '("r1")') + "\n" + VALUES + DOM


def found(atoms):
    return ('clash("r1","r1",self)' in atoms, 'repeats("r1")' in atoms)


def test_every_stage_and_not_a_done_one_clash():
    assert found(solve(line("", "oattr(R,X,t_status,v_done)."))) == (True, False)


def test_a_forbidden_stage_of_a_sub_kind_clashes_too():
    assert found(solve(line("", "", kind="k_research_stage"))) == (True, False)


def test_one_value_obliged_and_forbidden_clashes():
    assert found(solve(line("oattr(R,X,t_status,v_done).", "oattr(R,X,t_status,v_done)."))) == (True, False)


def test_a_value_the_negation_leaves_clashes():
    assert found(solve(line("onattr(R,X,t_status,v_done).", "oattr(R,X,t_status,v_open)."))) == (True, False)


def test_the_negation_of_the_restriction_is_said_twice():
    assert found(solve(line("onattr(R,X,t_status,v_done).", "oattr(R,X,t_status,v_done)."))) == (False, True)
    assert found(solve(line("oattr(R,X,t_status,v_done).", "onattr(R,X,t_status,v_done)."))) == (False, True)


def test_another_value_is_neither():
    assert found(solve(line("oattr(R,X,t_status,v_open).", "oattr(R,X,t_status,v_done)."))) == (False, False)


def test_a_restriction_by_a_row_is_left_alone():
    every = "onattr(R,X,t_status,v_done). role(R,x6,k_work_item). orel(R,r_for,X,x6)."
    assert found(solve(line(every, "oattr(R,X,t_status,v_done)."))) == (False, False)
    assert found(solve(line("orel(R,r_for,X,x6). role(R,x6,k_work_item).", ""))) == (False, False)


def test_two_restrictions_said_against_one_are_no_repeat():
    every = "onattr(R,X,t_status,v_done). oattr(R,X,t_kind,v_plan)."
    assert found(solve(line(every, "oattr(R,X,t_status,v_done)."))) == (False, False)
