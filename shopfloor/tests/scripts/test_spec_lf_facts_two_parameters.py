"""spec_lf_facts_request on a request that takes two parameters of one kind (i1793): the two things stand in the facts
in the order the line gives them, never compared themselves, so that one line always gives the same facts."""
import shutil

import pytest
import spec_context
import toolchain
from plumbing import layout, plugin_home

FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")


@pytest.fixture(scope="module", autouse=True)
def tools():
    toolchain.require()


def facts(root, line):
    """The facts of `line`, read as r10 of the domain-model fixture's notebook, without their requirement's id."""
    lay = layout.located(root)
    shutil.copytree(FIXTURE.spec, lay.spec)
    path = lay.capability("notebook")
    path.write_text("%s\n### [r10] A note labelled with two tags\n%s\n" % (path.read_text(), line))
    ctx = spec_context.load(root)
    assert "notebook#r10" in ctx.facts, ctx.refused
    return [f.split("(", 1)[0] + "(" + f.split(",", 1)[1] for f in ctx.facts["notebook#r10"] if "," in f]


def test_a_trigger_with_two_things_of_one_parameter_reads_them_in_the_lines_order(tmp_path):
    got = facts(tmp_path, "When the person labels a note with a tag and another tag, the notes service shall keep "
                          "the note.")
    assert "trig(req,req(e_notes__label,(p(tag,thing),p(tag,thing))),a_notes__the_person,pair(pair(x2,x3),x4))." \
        in got
    assert [f for f in got if f.startswith("param(")] == ["param(1,tag,x3).", "param(1,tag,x4)."]


def test_a_response_with_two_things_of_one_parameter_reads_them_in_the_lines_order(tmp_path):
    got = facts(tmp_path, "When the person adds a note, the notes service shall label the note with a tag and another "
                          "tag.")
    things = [f for f in got if f.startswith("rqt(")]
    assert things == ["rqt(1,tag,x4).", "rqt(1,tag,x5)."]
