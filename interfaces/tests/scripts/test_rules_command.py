"""rules_command: what a waiver lets off, and where the address of a page comes from."""
import channels
import pytest
from channels_world import ADDRESS, CHANNEL, World
from rules_world import FRAME, OTHER, Rules, run_rules


@pytest.fixture
def rules(tmp_path):
    return Rules(World(tmp_path))


def test_a_waiver_lets_off_each_finding_of_its_rule_on_its_page(rules):
    rules.find(True)
    rules.find(True, what="Another image")
    rules.waive(reason="The person said so.")
    done = rules.check()
    assert done.returncode == 0 and rules.world.faults() == rules.lines("unused: ") == []


@pytest.mark.parametrize("waived", [{"rule": OTHER}, {"page": "drafts"}])
def test_a_waiver_of_another_rule_or_page_lets_off_nothing(rules, waived):
    rules.find(True)
    rules.waive(reason="The person said so.", **waived)
    assert rules.check().returncode == 1
    assert len(rules.world.faults()) == len(rules.lines("unused: ")) == 1


def test_a_reason_of_no_words_is_none(rules):
    rules.find(True)
    rules.waive(reason=" ")
    assert rules.check().returncode == 1
    fault, = rules.world.faults()
    assert fault.endswith("has no reason")


def test_an_uncertain_finding_is_given_beside_the_faults_and_when_waived(rules):
    rules.find(True)
    rules.find(False, OTHER, "A title")
    rules.waive(OTHER, reason="The person looked.")
    assert rules.check().returncode == 1 and len(rules.world.faults()) == 1
    assert rules.lines("uncertain: ") == ["the standing rule `%s` on the page `notes`: A title (waived)" % OTHER]
    assert rules.lines("unused: ") == []


def test_a_rule_with_a_finding_is_not_said_to_hold_though_it_is_waived_or_uncertain(rules):
    rules.find(True)
    rules.waive(reason="The person said so.")
    rules.find(False, OTHER)
    assert rules.check().returncode == 0 and rules.lines("holds: ") == []


def test_where_no_rule_is_run_none_is_said_to_hold(rules):
    rules.world.write("channels", CHANNEL, rules.world.channel_text())
    rules.world.write("rules", CHANNEL, '[[rules]]\nid = "one-way-back"\nholds = "One."\nquote = "quote-1"\n')
    done = run_rules(rules.world.root, rules.checker)
    assert done.returncode == 0 and "hold" not in done.stdout
    assert done.stdout.startswith("no standing rule of the channel `web` was run\nnot run: ")


def test_the_rules_are_not_said_to_hold_in_a_frame_they_were_not_run_in(rules):
    rules.checker.closed.append((FRAME,))
    head, *_ = rules.check().stdout.splitlines()
    assert head.endswith("hold on each of its pages, but for the frames they were not run in")
    assert rules.lines("uncertain: ") == ["each standing rule in the frame `iframe.advert` of the page `notes`: the "
                                          "accessibility checker cannot run in it"]


def with_address(rules, line):
    rules.world.write("rules", CHANNEL, rules.text())
    rules.world.write("channels", CHANNEL, rules.world.channel_text().replace('address = "%s"' % ADDRESS, line))
    return run_rules(rules.world.root, rules.checker)


def test_an_address_is_read_from_the_environment_variable_named(rules, monkeypatch):
    monkeypatch.setenv("NOTES_PAGE", "http://127.0.0.1:9/")
    assert with_address(rules, 'address = "$NOTES_PAGE"').returncode == 0
    assert [address for address, _ in rules.checker.asked] == ["http://127.0.0.1:9/"]


@pytest.mark.parametrize("line, why", [
    ("", "the channel gives no address for the page `notes`"),
    ('address = "$NOTES_PAGE"', "the address `$NOTES_PAGE` of the page `notes` is not given"),
])
def test_a_page_with_no_address_is_not_checked(rules, monkeypatch, line, why):
    monkeypatch.delenv("NOTES_PAGE", raising=False)
    done = with_address(rules, line)
    assert (done.returncode, done.stdout) == (2, "") and why in done.stderr
    assert rules.checker.asked == []


@pytest.mark.parametrize("exists, why", [
    (True, "the channel `web` has no page"),
    (False, "there is no accessibility checker `auditor`"),
])
def test_a_channel_with_no_page_is_refused_and_for_no_checker_first(rules, exists, why):
    rules.world.paged, rules.checker.exists = False, exists
    done = rules.check()
    assert (done.returncode, done.stdout) == (2, "") and why in done.stderr


def test_the_check_of_one_page_still_needs_each_of_its_options(capsys):
    with pytest.raises(SystemExit) as stopped:
        channels.main(["check", "--channel", "web", "--kind", "filled"])
    assert stopped.value.code == 2
    assert "the following arguments are required: --page, --address" in capsys.readouterr().err
