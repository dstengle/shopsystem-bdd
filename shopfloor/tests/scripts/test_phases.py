"""plumbing.phases (b876, measurement r13): the stopwatch of an opening's phases, each phase's own time, the time of
the phases nested in it left out, nothing timed while it is stopped."""
from plumbing import phases


def test_a_nested_phase_is_left_out_of_the_phase_around_it(monkeypatch):
    """A clock the test moves on stands for time.monotonic, so no bound depends on how busy the machine is (b881)."""
    clock = [100.0]
    monkeypatch.setattr(phases.time, "monotonic", lambda: clock[0])

    def sleep(seconds):
        clock[0] += seconds

    phases.started()
    with phases.phase("pick"):
        sleep(0.25)
        with phases.phase("compile"):
            sleep(0.5)
    with phases.phase("compile"):
        sleep(0.25)
    found = phases.stopped()
    assert list(found) == ["pick", "compile"]
    assert found == {"pick": 0.25, "compile": 0.75}


def test_nothing_is_timed_while_stopped():
    phases.started()
    phases.stopped()
    with phases.phase("lay"):
        pass
    assert phases.stopped() == {}


def test_phases_of_another_process_are_added_with_their_share():
    """b874: the phases of applies run side by side in n processes are added each with a share of 1/n."""
    from plumbing import phases
    phases.added({"x": 1.0})
    assert not phases.running()
    phases.started()
    phases.added({"x": 2.0}, 0.5)
    phases.added({"x": 2.0, "y": 1.0}, 0.5)
    assert phases.running() and phases.stopped() == {"x": 2.0, "y": 0.5}
