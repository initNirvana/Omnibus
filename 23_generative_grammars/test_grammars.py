import re
from itertools import product

import pytest

from finite_automata import FIGURE_2_2, FINAL, accepts
from grammars import PALINDROMES, grow, language


def test_first_six_steps():
    # 그림 23.2를 보고 적었다
    assert grow(6) == [
        "a",
        "b|c",
        "b|b|d",
        r"b|b|e\d",
        r"b|b|f/e\d",
        r"b|b|g\f/e\d",
        r"b|b|h(a)/g\f/e\d",
    ]


@pytest.mark.parametrize(
    ("step", "axis", "cells"),
    [
        (6, r"b|b|h/g\f/e\d", "bbh(a)gfed"),
        (8, r"b|b|h/h\h/g\f/e\d", "bbh(bbd)h(bc)h(a)gfed"),
        (
            13,
            r"b|b|h\h/h\h/h\h/h\h/g\f/e\d",
            "bbh(bbh(bc)h(a)gfed)h(bbh(a)gfed)h(bbgfed)h(bbfed)h(bbed)h(bbd)h(bc)h(a)gfed",
        ),
    ],
)
def test_stages_of_figure_23_1(step, axis, cells):
    # 줄기의 벽과 전체 세포를 그림에서 따로 읽었다. 기울어진 가지의 벽은 비교하지 않는다
    word = grow(step)[-1]
    assert re.sub(r"[|/\\]", "", word) == cells
    while "(" in word:
        word = re.sub(r"\([^()]*\)", "", word)
    assert word == axis


def test_grammar_generates_exactly_the_palindromes():
    words = {"".join(w) for n in range(11) for w in product("01", repeat=n)}
    generated = language(PALINDROMES, "n", 10)
    assert generated == {w for w in words if w == w[::-1]}
    # 원서 154쪽: 길이 1은 두 개, 2는 두 개, 3은 네 개
    assert [sum(len(w) == n for w in generated) for n in (1, 2, 3)] == [2, 2, 4]


def test_figure_23_4():
    rules = [("p", "q1"), ("q", "r1"), ("r", "s0"), ("s", "")]
    assert language(rules, "p", 5) == {"011"}  # 받아들인 110을 뒤집은 것


def test_transitions_become_a_grammar_for_the_reverse():
    # 156쪽의 변환을 2장 그림 2.2에 적용한다. 상태 0, ..., 5를 a, ..., f로 쓴다
    names = "abcdef"
    rules = [(names[FINAL], "")]
    rules += [(names[q], names[r] + t) for (q, t), r in FIGURE_2_2.items()]
    words = ("".join(w) for n in range(14) for w in product("01", repeat=n))
    accepted = {w[::-1] for w in words if accepts(FIGURE_2_2, w)}
    assert language(rules, "a", 13) == accepted
