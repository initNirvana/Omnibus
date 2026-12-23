"""2장 Finite Automata: 유한 오토마타와 검은 상자.

10쪽 그림 2.2와 11쪽 그림 2.3의 상태도를 옮겼다. 그림에서 "?"로 가는 화살표는 적지
않았고, 그런 입력이 오면 받아들이지 않는 것으로 정했다.

그렇게 읽으면 두 그림은 원서의 예시 단어 네 개를 똑같이 받아들이지만 같은 언어는
아니다. 그림 2.2는 01(001)*01 전체를 받아들이고, 그림 2.3은 순환이 없어 그 네 개만
받아들인다.

>>> word = "01" + "001" * 4 + "01"
>>> accepts(FIGURE_2_2, word), accepts(FIGURE_2_3, word)
(True, False)
"""

Transitions = dict[tuple[int, str], int]

START, FINAL = 0, 4  # 두 그림이 같다

FIGURE_2_2: Transitions = {
    (0, "0"): 1,
    (1, "1"): 2,
    (2, "0"): 3,
    (3, "1"): 4,
    (3, "0"): 5,
    (5, "1"): 2,
}

# 원서의 상태 번호에는 11이 없다
FIGURE_2_3: Transitions = {
    (0, "0"): 1,
    (1, "1"): 2,
    (2, "0"): 3,
    (3, "1"): 4,
    (3, "0"): 5,
    (5, "1"): 6,
    (6, "0"): 7,
    (7, "1"): 4,
    (7, "0"): 8,
    (8, "1"): 9,
    (9, "0"): 10,
    (10, "1"): 4,
    (10, "0"): 12,
    (12, "1"): 13,
    (13, "0"): 14,
    (14, "1"): 4,
}


def accepts(transitions: Transitions, word: str) -> bool:
    """START에서 단어를 끝까지 읽었을 때 FINAL에 있는지 확인한다.

    >>> accepts(FIGURE_2_2, "0100101")
    True
    >>> accepts(FIGURE_2_2, "0100")
    False
    """
    state = START
    for symbol in word:
        if (state, symbol) not in transitions:
            return False
        state = transitions[state, symbol]
    return state == FINAL
