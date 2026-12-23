"""17장 The Random Access Machine: RAL 실행기, STOR 프로그램, 튜링 기계 흉내.

메모리는 {주소: 정수}이고, 적지 않은 주소에는 원서대로 0이 있다. 명령은 1번부터 센다.
그림 17.2의 메모리에서 STOR를 실행하면 9번지의 2가 중복이라고 답한다.

>>> execute(STOR, stor_memory([3, 4, 2, 2])).memory[2]
9
"""

from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from typing import NamedTuple


class Result(NamedTuple):
    memory: dict[int, int]
    line: int  # 멈춘 명령의 번호
    steps: int  # 멈추게 한 명령은 세지 않는다


def execute(
    program: Sequence[str], memory: Mapping[int, int], max_steps: int = 1_000_000
) -> Result:
    """HLT나 실행할 수 없는 명령을 만나 멈출 때까지 실행한다.

    원서 111, 112쪽대로 음수 주소나 없는 명령 번호를 쓰는 명령은 실행할 수 없다.
    마지막 명령을 지나쳐도 멈춘다. 이 규칙은 원서에 없어 직접 정했다.
    max_steps번 안에 멈추지 않으면 TimeoutError를 낸다.

    >>> execute(["LDA 1", "ADD 1", "STA -8"], {1: 5})
    Result(memory={1: 5}, line=3, steps=2)
    """
    code = [(op, int(*arg)) for op, *arg in map(str.split, program)]
    cells = defaultdict(int, memory)
    ac = steps = 0
    line = 1
    while line <= len(code):
        op, x = code[line - 1]
        if op in ("LDI", "STI") and x >= 0:
            x = cells[x]
        if op == "HLT" or x < 0 or (op in ("JMP", "JMZ") and not 1 <= x <= len(code)):
            break
        if steps == max_steps:
            raise TimeoutError(f"{max_steps}번 안에 멈추지 않았다")
        steps += 1
        line += 1
        match op:
            case "LDA" | "LDI":
                ac = cells[x]
            case "STA" | "STI":
                cells[x] = ac
            case "ADD":
                ac += cells[x]
            case "SUB":
                ac -= cells[x]
            case "JMP":
                line = x
            case "JMZ":
                line = x if ac == 0 else line
            case _:
                raise ValueError(f"RAL에 없는 명령이다: {op}")
    return Result(dict(cells), line, steps)


# 원서 112쪽. 인쇄된 그대로다
LISTING = """
LDI 3, ADD 4, STA 5, LDI 5, JMZ 9, LDA 3, STA 2, HLT, LDA 1,
STI 5, LDA 3, SUB 4, JMZ 8, LDA 3, ADD 1, STA 3, JMP 1
"""
STOR = LISTING.split(",")


def stor_memory(a: Sequence[int]) -> dict[int, int]:
    """그림 17.2처럼 배열 a를 6번지부터 놓고 STOR가 쓸 메모리를 만든다.

    STOR가 멈추면 2번지에 처음으로 다시 나온 수의 주소가 있고, 중복이 없으면 0이 있다.
    a는 비어 있지 않은 양의 정수 배열이어야 한다. 0이나 음수가 있으면 B의 주소가
    a나 변수와 겹치고, 비어 있으면 a의 끝을 지나쳐 읽어 답이 틀릴 수 있다.
    """
    return {1: 1, 2: 0, 3: 6, 4: 5 + len(a), 5: 0, **dict(enumerate(a, start=6))}


def turing_to_ral(rules: Iterable[tuple[int, int, int, int, str]]) -> list[str]:
    """번호로 쓴 튜링 기계의 명령마다 같은 일을 하는 RAL 명령 묶음을 만든다.

    메모리는 원서 114쪽 그림 17.3처럼 1번지가 머리의 위치, 2번지가 상태, 3번지부터가
    테이프다. 테이프가 끝이 없어 상수를 둘 곳은 0번지뿐이다. 여기에 1을 두고 되풀이해
    더하거나 빼서 다른 상수를 만든다. 0번지를 쓰는 것은 원서에 없어 직접 정했다.
    왼쪽 끝을 넘으면 머리의 위치를 2로 남기고 멈춘다.
    """
    ral = ["JMP 3", "HLT"]
    for state, read, new_state, written, move in rules:
        body = ["LDA 0", "SUB 0", *["ADD 0"] * written, "STI 1"]
        body += ["LDA 0", "SUB 0", *["ADD 0"] * new_state, "STA 2"]
        if move == "R":
            body += ["LDA 1", "ADD 0", "STA 1"]
        elif move == "L":
            body += ["LDA 1", "SUB 0", "STA 1", "SUB 0", "SUB 0", "JMZ 2"]
        body.append("JMP 3")
        following = len(ral) + state + read + 6 + len(body) + 1
        for load, value in (("LDA 2", state), ("LDI 1", read)):
            ral += [load, *["SUB 0"] * value]
            ral += [f"JMZ {len(ral) + 3}", f"JMP {following}"]
        ral += body
    return [*ral, "HLT"]


def simulate(
    program: Sequence[tuple[str, ...]], tape: str, start: str, head: int = 0
) -> tuple[str, str]:
    """31장 형식의 테이프 하나짜리 프로그램을 RAM으로 실행해 (상태, 테이프)를 구한다.

    테이프는 오른쪽으로만 끝이 없다. 머리가 왼쪽 끝을 넘으면 ValueError를 낸다.

    >>> flip = [("q", "0", "q", "1", "R"), ("q", "1", "q", "0", "R")]
    >>> simulate(flip, "0110", start="q")
    ('q', '1001')
    """
    states = list(dict.fromkeys([start, *(q for r in program for q in (r[0], r[2]))]))
    # 적지 않은 메모리가 0이므로 빈칸 #이 0번이다
    symbols = list(dict.fromkeys(["#", *tape, *(s for r in program for s in r[1:4:2])]))
    rules = [
        (states.index(q), symbols.index(s), states.index(p), symbols.index(w), move)
        for q, s, p, w, move in program
    ]
    memory = {0: 1, 1: head + 3, 2: 0}
    memory |= {i: symbols.index(s) for i, s in enumerate(tape, start=3)}
    memory = execute(turing_to_ral(rules), memory).memory
    if memory[1] == 2:
        raise ValueError("머리가 테이프의 왼쪽 끝을 넘었다")
    cells = (symbols[memory.get(i, 0)] for i in range(3, max(memory) + 1))
    return states[memory[2]], "".join(cells).strip("#")
