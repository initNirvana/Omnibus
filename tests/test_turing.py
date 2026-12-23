import pytest

from omnibus.turing import run


def test_tape_grows_to_the_left():
    program = [("a", "1", "b", "1", "L"), ("b", "#", "halt", "0", "S")]
    assert run(program, ["1"], start="a") == ("halt", ("01",), 2)


def test_two_tapes_copy():
    program = [("q", s, "#", "q", s, s, "R", "R") for s in "01"]
    assert run(program, ["0110", ""], start="q").tapes == ("0110", "0110")


def test_heads_set_starting_positions():
    program = [("q", "0", "halt", "1", "S")]
    assert run(program, ["000"], start="q", heads=[2]).tapes == ("001",)


def test_endless_machine_times_out():
    with pytest.raises(TimeoutError):
        run([("q", "#", "q", "#", "R")], [""], start="q", max_steps=10)


def test_halting_exactly_at_max_steps_is_allowed():
    program = [("q", "1", "q", "1", "R")]
    assert run(program, ["11"], start="q", max_steps=2).steps == 2


def test_rejects_bad_programs():
    with pytest.raises(ValueError, match="테이프 2개"):
        run([("q", "0", "q", "1", "R")], ["", ""], start="q")
    rule = ("q", "0", "q", "1", "R")
    with pytest.raises(ValueError, match="둘 이상"):
        run([rule, rule], [""], start="q")
