from itertools import product

import pytest

from ram import STOR, execute, simulate, stor_memory
from turing import run
from unary_multiplication import PROGRAM


def test_stor_on_figure_17_2():
    memory = stor_memory([3, 4, 2, 2])
    # 그림 17.2의 1~9번지
    assert [memory[i] for i in range(1, 10)] == [1, 0, 6, 9, 0, 3, 4, 2, 2]
    result = execute(STOR, memory)
    assert result.line == 8
    # 본문대로 B의 2, 3, 4번째인 11, 12, 13번지에 1이 남는다
    expected = [1, 9, 9, 9, 11, 3, 4, 2, 2, 0, 1, 1, 1]
    assert [result.memory.get(i, 0) for i in range(1, 14)] == expected


def first_repeat(a):
    """처음으로 다시 나온 수의 주소. 없으면 0."""
    return next((i + 6 for i in range(len(a)) if len({*a[: i + 1]}) <= i), 0)


def test_stor_agrees_with_sets():
    for n in range(1, 6):
        for a in product(range(1, 6), repeat=n):
            assert execute(STOR, stor_memory(a)).memory[2] == first_repeat(a), a


@pytest.mark.parametrize(
    ("a", "answer"),
    [([7], 0), ([5, 1, 3], 0), ([5, 1, 5], 8), ([9, 6, 1], 0), ([10**9] * 2, 7)],
)
def test_stor_cases(a, answer):
    assert execute(STOR, stor_memory(a)).memory[2] == answer


@pytest.mark.parametrize("a", [[0, 1], [-1, 5, 6], []])
def test_stor_is_wrong_outside_positive_integers(a):
    # 중복이 없는데 있다고 답한다
    assert execute(STOR, stor_memory(a)).memory[2] != 0


@pytest.mark.parametrize("line", ["STA -8", "JMP 24", "JMZ 0", "LDI 1", "STI 1"])
def test_nonexecutable_instruction_halts(line):
    result = execute(["LDA 1", line, "HLT"], {1: -3})
    assert result == ({1: -3}, 2, 1)


def test_indirect_and_negative_integers():
    program = ["LDI 1", "SUB 2", "STI 3", "JMZ 1", "HLT"]
    result = execute(program, {1: 5, 2: 9, 3: 7, 5: 4})
    assert (result.memory[7], result.line) == (-5, 5)


def test_step_limit():
    with pytest.raises(TimeoutError):
        execute(["JMP 1"], {}, max_steps=10)
    assert execute(["LDA 1", "HLT"], {}, max_steps=1).steps == 1


def test_rejects_unknown_instruction():
    with pytest.raises(ValueError, match="MUL"):
        execute(["MUL 1"], {})


# 2진수에 1을 더한다. 왼쪽에 빈칸이 하나 필요하다
INCREMENT = [
    ("right", "0", "right", "0", "R"),
    ("right", "1", "right", "1", "R"),
    ("right", "#", "carry", "#", "L"),
    ("carry", "1", "carry", "0", "L"),
    ("carry", "0", "halt", "1", "S"),
    ("carry", "#", "halt", "1", "S"),
]


@pytest.mark.parametrize("n", range(20))
def test_ram_increments_like_the_turing_machine(n):
    tape = f"#{n:b}"
    direct = run(INCREMENT, [tape], start="right", heads=[1])
    assert simulate(INCREMENT, tape, "right", head=1) == ("halt", f"{n + 1:b}")
    assert (direct.state, direct.tapes) == ("halt", (f"{n + 1:b}",))


@pytest.mark.parametrize(("m", "n"), [(1, 0), (1, 3), (3, 1), (2, 3)])
def test_ram_multiplies_like_the_turing_machine(m, n):
    # 곱은 입력의 왼쪽에 쌓이므로 곱과 *가 들어갈 빈칸을 둔다
    pad = m * n + 2
    tape = "#" * pad + "1" * m + "X" + "1" * n
    direct = run(PROGRAM, [tape], start="q0", heads=[pad])
    assert simulate(PROGRAM, tape, "q0", pad) == (direct.state, *direct.tapes)
    assert direct.tapes == ("1" * (m * n),)


def test_ram_stops_at_the_left_end():
    with pytest.raises(ValueError, match="왼쪽 끝"):
        simulate(INCREMENT, "11", "right")
    # 가장 왼쪽 칸까지 가는 것은 괜찮다
    assert simulate(INCREMENT, "01", "right") == ("halt", "10")
