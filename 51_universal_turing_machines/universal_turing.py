"""51장 Universal Turing Machines: 테이프 두 개를 쓰는 범용 튜링 기계 U.

테이프 1에는 U가 실행할 기계 T의 명령 목록과 현재 상황(상태와 읽은 기호)을 적는
작업 공간이, 테이프 2에는 T의 테이프가 있다. UNIVERSAL은 341쪽 그림 51.3과 342쪽
그림 51.5를 turing.run이 실행하는 명령 목록으로 옮긴 것이다. T의 기호는 0과 1, 방향은 L과 R뿐이다.

상태도를 그대로 옮기면 동작하지 않아 다음을 바로잡았다.

1. HALT로 가는 화살표에 기호가 없다. 오른쪽 끝의 Y를 읽을 때 가게 했다.
2. 모든 전이가 떠나는 상태의 방향으로 움직인다는 규칙(341쪽)의 예외가 있다.
   X를 읽고 START로 갈 때와 Y를 읽고 WRITE로 갈 때는 왼쪽으로 움직여야 하고,
   WRITE에서 테이프 2에 쓸 때 머리 1은 s' 칸에 머물러야 한다.
3. 훑고 지나간 명령이 A와 B로 남아 T가 앞쪽 명령을 다시 쓸 수 없다.
   한 단계가 끝날 때마다 0과 1로 되돌리는 상태 RESTORE와 REWIND를 더했다.
4. 테이프 2의 빈칸을 읽는 전이가 없다. T의 기호는 0과 1뿐이므로 0으로 읽는다.

>>> beaver = [
...     ("a", "0", "b", "1", "R"),
...     ("a", "1", "b", "1", "L"),
...     ("b", "0", "a", "1", "L"),
...     ("b", "1", "halt", "1", "R"),
... ]
>>> simulate(beaver, "", start="a").tapes[1]
'1111'
"""

from collections.abc import Sequence

from turing import BLANK, Result, run

# 상태의 방향. 상태도에 없는 전이는 읽은 것을 그대로 쓰고 이 방향으로 움직인다.
DIRECTIONS = {
    # 그림 51.3: 작업 공간과 q, s가 같은 명령을 찾는다
    "START": "L",
    "NEXT": "R",
    "MATCH0": "R",
    "MATCH1": "R",
    "BACK": "L",
    "FAIL": "R",
    # 그림 51.5: q'과 s'을 작업 공간에 옮기고 T의 머리를 움직인다
    "COPY": "R",
    "CARRY0": "L",
    "CARRY1": "L",
    "PUT0": "R",
    "PUT1": "R",
    "DONE": "R",
    "WRITE0": "L",
    "WRITE1": "L",
    "LAST": "R",
    # 원서에 없는 상태
    "RESTORE": "R",
    "REWIND": "L",
}

# (상태, 테이프 1에서 읽은 기호): (다음 상태, 쓸 기호, 방향)
EDGES = {
    ("START", "0"): ("START", "A", "L"),
    ("START", "1"): ("START", "B", "L"),
    ("START", BLANK): ("NEXT", BLANK, "L"),
    ("NEXT", "A"): ("MATCH0", "0", "R"),
    ("NEXT", "B"): ("MATCH1", "1", "R"),
    ("NEXT", "Y"): ("COPY", "Y", "R"),
    ("MATCH0", "0"): ("BACK", "A", "R"),
    ("MATCH0", "1"): ("FAIL", "B", "R"),
    ("MATCH1", "0"): ("FAIL", "A", "R"),
    ("MATCH1", "1"): ("BACK", "B", "R"),
    ("BACK", BLANK): ("NEXT", BLANK, "L"),
    ("FAIL", "X"): ("START", "X", "L"),  # 규칙대로면 R
    ("FAIL", "Y"): ("HALT", "Y", "R"),  # 원서에는 기호가 없다
    ("COPY", "0"): ("CARRY0", "A", "R"),
    ("COPY", "1"): ("CARRY1", "B", "R"),
    ("CARRY0", BLANK): ("PUT0", BLANK, "L"),
    ("CARRY1", BLANK): ("PUT1", BLANK, "L"),
    ("PUT0", "0"): ("DONE", "A", "R"),
    ("PUT0", "1"): ("DONE", "A", "R"),
    ("PUT0", "Y"): ("WRITE0", "Y", "L"),  # 규칙대로면 R
    ("PUT1", "0"): ("DONE", "B", "R"),
    ("PUT1", "1"): ("DONE", "B", "R"),
    ("PUT1", "Y"): ("WRITE1", "Y", "L"),  # 규칙대로면 R
    ("DONE", "Y"): ("COPY", "Y", "R"),
    ("LAST", "Y"): ("RESTORE", "Y", "R"),  # 원서에서는 바로 START로 간다
    ("RESTORE", "A"): ("RESTORE", "0", "R"),
    ("RESTORE", "B"): ("RESTORE", "1", "R"),
    ("RESTORE", "Y"): ("REWIND", "Y", "L"),
    ("REWIND", "Y"): ("START", "Y", "L"),
}


def _expand() -> list[tuple[str, ...]]:
    """상태도에서 생략된 전이까지 펼쳐 테이프 2개짜리 명령 목록을 만든다."""
    rules = {}
    for a in BLANK + "01ABXY":
        for b in BLANK + "01":
            for state, move in DIRECTIONS.items():
                target, written, move = EDGES.get((state, a), (state, a, move))
                rules[state, a, b] = (target, written, b, move, "S")
            # LEFT와 RIGHT는 머리 2만 움직인다
            rules["LEFT", a, b] = ("READ", a, b, "S", "L")
            rules["RIGHT", a, b] = ("READ", a, b, "S", "R")
            rules["READ", a, b] = ("LAST", "1" if b == "1" else "0", b, "R", "S")
    for b in BLANK + "01":
        for a, bit in ("A", "0"), ("B", "1"):
            rules["WRITE0", a, b] = ("LEFT", a, bit, "S", "S")
            rules["WRITE1", a, b] = ("RIGHT", a, bit, "S", "S")
    return [(*key, *value) for key, value in rules.items()]


UNIVERSAL = _expand()


def encode(program: Sequence[tuple[str, ...]], start: str, scanned: str) -> str:
    """테이프 1에 작업 공간, Y, T의 명령, Y를 차례로 적고 명령 사이는 X로 나눈다.

    상태 n개를 이름순으로 ⌈log2 n⌉비트 번호로 바꾼다. 방향은 L이 0, R이 1이다.
    작업 공간에는 처음 상태와 테이프 2에서 처음 읽는 기호 scanned를 적는다.

    >>> encode([("a", "1", "c", "1", "R"), ("b", "0", "d", "0", "L")], "b", "0")
    '010Y0011011X0101100Y'
    """
    if not program:
        raise ValueError("명령이 하나는 있어야 한다")
    for q, s, r, w, d in program:
        if s not in ("0", "1") or w not in ("0", "1") or d not in ("L", "R"):
            raise ValueError(f"기호는 0과 1, 방향은 L과 R뿐이다: {(q, s, r, w, d)}")
    states = sorted({start} | {state for rule in program for state in rule[0:3:2]})
    k = (len(states) - 1).bit_length()
    code = {state: f"{i:b}".zfill(k) if k else "" for i, state in enumerate(states)}
    quintuples = (
        code[q] + s + code[r] + w + str("LR".index(d)) for q, s, r, w, d in program
    )
    return f"{code[start]}{scanned}Y{'X'.join(quintuples)}Y"


def simulate(program: Sequence[tuple[str, ...]], tape: str, start: str) -> Result:
    """U로 T를 실행한다. T의 머리는 tape의 첫 칸에서 시작한다.

    머리 1은 왼쪽 Y에서 시작한다. T에 맞는 명령이 없으면 U는 HALT 상태로 멈춘다.
    """
    tape1 = encode(program, start, tape[:1] or "0")
    return run(UNIVERSAL, [tape1, tape], "START", heads=[tape1.index("Y"), 0])
