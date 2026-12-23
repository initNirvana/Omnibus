import re
from itertools import product

import pytest

from finite_automata import FIGURE_2_2, FIGURE_2_3, FINAL, START, accepts

EXAMPLES = ["0101", "0100101", "0100100101", "0100100100101"]  # 원서 10쪽
WORDS = ["".join(w) for n in range(17) for w in product("01", repeat=n)]


@pytest.mark.parametrize("figure", [FIGURE_2_2, FIGURE_2_3])
def test_accepts_the_examples(figure):
    assert all(accepts(figure, word) for word in EXAMPLES)


@pytest.mark.parametrize(
    ("figure", "pattern"),
    [(FIGURE_2_2, "01(001)*01"), (FIGURE_2_3, "01(001){0,3}01")],
)
def test_language_up_to_length_16(figure, pattern):
    expected = [w for w in WORDS if re.fullmatch(pattern, w)]
    assert [w for w in WORDS if accepts(figure, w)] == expected


def counterexample(states, repeats):
    """n < repeats면 01(001)^n 01을 받아들이지만 더 큰 n에서 거부하는 기계를 찾는다.

    받아들이는 상태는 원서처럼 하나다. 필요한 전이만 그때그때 정한다. 새 상태에는
    나온 순서대로 번호를 붙이므로 이름만 다른 기계는 한 번만 본다.
    """

    def search(delta, used, n, final):
        if n == repeats + states:  # 001을 읽은 뒤의 상태가 이미 되풀이된다
            return None
        state = 0
        for symbol in "01" + "001" * n + "01":
            if (state, symbol) not in delta:
                for new in range(min(used + 1, states)):
                    extended = delta | {(state, symbol): new}
                    found = search(extended, max(used, new + 1), n, final)
                    if found:
                        return found
                return None
            state = delta[state, symbol]
        if final in (None, state):
            return search(delta, used, n + 1, state)
        return delta if n >= repeats else None

    return search({}, 1, 0, None)


def test_six_words_are_enough_for_six_states():
    # 원서 11쪽: n = 0, ..., 5에서 받아들이면 모든 n에서 받아들인다
    assert counterexample(6, 6) is None
    # 받아들이는 상태가 하나면 10쪽의 네 단어로도 충분하지만 세 단어로는 모자란다
    assert counterexample(6, 4) is None
    assert counterexample(6, 3) is not None


def test_figure_2_3_needs_more_than_six_states():
    # 상태가 많으면 처음 네 개를 받아들이고도 다섯 번째를 거부할 수 있다
    assert len({q for (q, _) in FIGURE_2_3} | {FINAL}) == 14
    assert not accepts(FIGURE_2_3, "01" + "001" * 4 + "01")


def test_both_languages_fit_in_two_states():
    # 원서 12쪽의 포함 관계는 1이 든 단어를 모두 받아들이는 기계로도 성립한다
    contains_one = {(START, "0"): START, (START, "1"): FINAL}
    contains_one |= {(FINAL, symbol): FINAL for symbol in "01"}
    for n in range(20):
        assert accepts(contains_one, "01" + "001" * n + "01")
        assert accepts(contains_one, "0110" * n + "111")
