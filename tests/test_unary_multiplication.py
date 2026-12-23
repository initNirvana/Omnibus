import pytest

from omnibus.turing import run
from omnibus.unary_multiplication import PROGRAM, multiply

MISPRINTS = {
    ("q3", "X", "q9", "X", "L"): ("q3", "X", "q4", "X", "L"),
    ("q9", "*", "q10", "#", "R"): ("q9", "*", "q10", "#", "S"),
}


@pytest.mark.parametrize("m", range(1, 8))
@pytest.mark.parametrize("n", range(8))
def test_leaves_only_the_product(m, n):
    result = run(PROGRAM, ["1" * m + "X" + "1" * n], start="q0")
    assert (result.state, result.tapes) == ("q11", ("1" * (m * n),))
    assert multiply(m, n) == m * n
    # 머리의 이동 거리를 손으로 더한 식. 원서 211쪽의 n² × m²이 가장 큰 항이다
    steps = m**2 * n**2 + 2 * m**2 * n + n**2 + 5 * m * n + 3 * m + 5 * n + 8
    assert result.steps == steps


def test_printed_program_stops_before_erasing():
    printed = [MISPRINTS.get(rule, rule) for rule in PROGRAM]
    result = run(printed, ["1111X111"], start="q0")
    assert (result.state, result.tapes) == ("q4", ("1" * 12 + "*1111X",))


def test_figure_program_erases_only_the_asterisk():
    figure = [MISPRINTS.get(r, r) if r[0] == "q9" else r for r in PROGRAM]
    result = run(figure, ["1111X111"], start="q0")
    assert (result.state, result.tapes) == ("q11", ("1" * 12 + "#1111X",))


@pytest.mark.parametrize(("m", "n"), [(0, 3), (0, 0), (-1, 2), (2, -1)])
def test_rejects_unsupported_numbers(m, n):
    with pytest.raises(ValueError, match="1 이상"):
        multiply(m, n)
