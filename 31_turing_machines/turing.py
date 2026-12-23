"""31장 Turing Machines: 튜링 기계 실행기.

프로그램은 원서처럼 (현재 상태, 읽은 기호, 다음 상태, 쓸 기호, 방향)의 목록이다.
테이프가 n개면 기호와 방향도 n개씩이라 명령 하나의 길이는 2 + 3n이다.

>>> flip = [("q", "0", "q", "1", "R"), ("q", "1", "q", "0", "R")]
>>> run(flip, ["0110"], start="q")
Result(state='q', tapes=('1001',), steps=4)
"""

from collections.abc import Iterable, Sequence
from typing import NamedTuple

BLANK = "#"
MOVES = {"L": -1, "R": 1, "S": 0}


class Result(NamedTuple):
    state: str
    tapes: tuple[str, ...]  # 양 끝의 빈칸은 뺀다
    steps: int


def run(
    program: Iterable[tuple[str, ...]],
    tapes: Sequence[str],
    start: str,
    heads: Sequence[int] | None = None,
    blank: str = BLANK,
    max_steps: int = 1_000_000,
) -> Result:
    """맞는 명령이 없어 멈출 때까지 실행한다.

    heads는 각 테이프에서 머리가 시작하는 위치이고, 생략하면 모두 0이다.
    max_steps번 안에 멈추지 않으면 TimeoutError를 낸다.
    """
    n = len(tapes)
    rules = {}
    for rule in program:
        if len(rule) != 2 + 3 * n:
            raise ValueError(f"테이프 {n}개짜리 명령이 아니다: {rule}")
        if rule[: n + 1] in rules:
            raise ValueError(f"같은 상황의 명령이 둘 이상이다: {rule[: n + 1]}")
        moves = tuple(MOVES[move] for move in rule[2 * n + 2 :])
        rules[rule[: n + 1]] = rule[n + 1], rule[n + 2 : 2 * n + 2], moves

    cells = [dict(enumerate(tape)) for tape in tapes]
    positions = list(heads or [0] * n)
    state = start
    steps = 0
    while True:
        read = (cells[i].get(positions[i], blank) for i in range(n))
        rule = rules.get((state, *read))
        if rule is None:
            return Result(state, tuple(_contents(c, blank) for c in cells), steps)
        if steps == max_steps:
            raise TimeoutError(f"{max_steps}번 안에 멈추지 않았다")
        state, written, moves = rule
        for i in range(n):
            cells[i][positions[i]] = written[i]
            positions[i] += moves[i]
        steps += 1


def _contents(cells: dict[int, str], blank: str) -> str:
    if not cells:
        return ""
    span = range(min(cells), max(cells) + 1)
    return "".join(cells.get(i, blank) for i in span).strip(blank)
