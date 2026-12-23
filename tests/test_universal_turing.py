from itertools import product
from random import Random

import pytest

from omnibus.turing import run
from omnibus.universal_turing import UNIVERSAL, encode, simulate

FLIP_ONES = [("q", "1", "q", "0", "R")]  # 상태가 하나라 상태 번호가 0비트다
BEAVER2 = [
    ("a", "0", "b", "1", "R"),
    ("a", "1", "b", "1", "L"),
    ("b", "0", "a", "1", "L"),
    ("b", "1", "halt", "1", "R"),
]
BEAVER3 = [
    ("a", "0", "b", "1", "R"),
    ("a", "1", "halt", "1", "R"),
    ("b", "0", "c", "0", "R"),
    ("b", "1", "b", "1", "R"),
    ("c", "0", "c", "1", "L"),
    ("c", "1", "a", "1", "L"),
]
# 그림 51.4와 51.6의 두 명령: 00 1 10 1 1과 01 0 11 0 0
FIGURE = [("a", "1", "c", "1", "R"), ("b", "0", "d", "0", "L")]


def assert_same(program, tape, start):
    """U의 테이프 2와 작업 공간의 상태가 T를 직접 돌린 결과와 같은지 본다."""
    direct = run(program, [tape], start, blank="0")
    result = simulate(program, tape, start)
    assert result.state == "HALT"
    assert result.tapes[1].strip("0") == direct.tapes[0]

    states = sorted({start, *(q for rule in program for q in (rule[0], rule[2]))})
    workspace = result.tapes[0].split("Y")[0].translate(str.maketrans("AB", "01"))
    assert int("0" + workspace[:-1], 2) == states.index(direct.state)


@pytest.mark.parametrize("tape", ["", "0", "1", "1110", "1101"])
def test_one_state(tape):
    assert_same(FLIP_ONES, tape, "q")


@pytest.mark.parametrize(("program", "ones"), [(BEAVER2, 4), (BEAVER3, 6)])
def test_busy_beavers(program, ones):
    # 2상태와 3상태 바쁜 비버가 남기는 1의 최대 개수는 4와 6이다
    assert simulate(program, "", "a").tapes[1].count("1") == ones
    for tape in ("", "1", "0110", "10101"):
        assert_same(program, tape, "a")


def test_random_machines():
    rng = Random(51)
    halted = 0
    for _ in range(300):
        states = "abcde"[: rng.randint(2, 5)]
        program = [
            (q, s, rng.choice(states), rng.choice("01"), rng.choice("LR"))
            for q, s in product(states, "01")
            if rng.random() < 0.8
        ]
        rng.shuffle(program)
        tape = "".join(rng.choices("01", k=5))
        try:
            run(program, [tape], "a", blank="0", max_steps=30)
        except TimeoutError:
            continue
        if program:
            assert_same(program, tape, "a")
            halted += 1
    assert halted > 100


def test_u_does_not_halt_when_t_does_not():
    tape1 = encode([("q", "0", "q", "0", "R")], "q", "0")
    with pytest.raises(TimeoutError):
        run(UNIVERSAL, [tape1, ""], "START", [tape1.index("Y"), 0], max_steps=10_000)


def test_figure_51_4():
    # 맞는 명령을 찾아 COPY로 넘어가는 순간에 멈춘다. 원서의 그림은 둘째 명령을
    # 0101100으로 그렸지만, 찾은 뒤라면 q와 s가 ABA로 바뀌어 있어야 한다.
    search = [rule for rule in UNIVERSAL if rule[0] != "COPY"]
    result = run(search, [encode(FIGURE, "b", "0"), "0"], "START", heads=[3, 0])
    assert result.state == "COPY"
    assert result.tapes[0] == "010YAABBABBXABA1100Y"


def test_figure_51_6():
    # 둘째 명령의 d를 U가 모르는 기호로 바꿔 두면 COPY가 d를 읽는 순간에 멈춘다.
    # 그 전에 s'을 읽은 CARRY0이 d 칸을 한 번 지나가므로 그 명령만 더한다.
    tape1 = encode(FIGURE, "b", "0")[:-2] + "?Y"
    program = [*UNIVERSAL, ("CARRY0", "?", "0", "CARRY0", "?", "0", "L", "S")]
    result = run(program, [tape1, "0"], "START", heads=[3, 0])
    assert result.state == "COPY"
    assert result.tapes[0].replace("?", "0") == "BBAYAABBABBXABABBA0Y"


@pytest.mark.parametrize(
    "program",
    [[], [("q", "#", "q", "1", "R")], [("q", "0", "q", "1", "S")]],
)
def test_rejects_machines_outside_the_format(program):
    with pytest.raises(ValueError, match="명령이 하나|0과 1"):
        encode(program, "q", "0")
