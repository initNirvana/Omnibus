"""3장 Systems of Logic: 불 함수의 완전한 기저.

연산 몇 개로 모든 불 함수를 만들 수 있으면 그 연산들을 완전한 기저라고 한다.
최소 완전 기저를 모두 구하면 17개다. 원서 18쪽 그림 3.1에는 15개만 있고
{x'+y, x'·y+x·y'}와 {x'·y, x·y+x'·y'}를 잇는 두 선이 빠졌다. 0 = x⊕x이고
1 = (x≡x)이므로, 그림에 있는 {x'+y, 0}과 {x'·y, 1}이 완전하면 이 둘도 완전하다.

>>> [sum(len(base) == size for base in minimal_bases()) for size in (1, 2, 3)]
[2, 9, 6]

그림 3.3의 멀티플렉서는 그림 28.3과 연결이 같아서 28장의 memory_circuits.py에 있다.
"""

from collections.abc import Iterable, Sequence
from itertools import combinations, product

# (x, y)가 (0, 0), (0, 1), (1, 0), (1, 1)일 때의 값
type Table = tuple[int, ...]

X: Table = (0, 0, 1, 1)
Y: Table = (0, 1, 0, 1)

# 16쪽 표의 순서와 식이다.
FUNCTIONS = {
    "x+y": lambda x, y: x | y,
    "x·y": lambda x, y: x & y,
    "x'": lambda x, y: 1 - x,
    "y'": lambda x, y: 1 - y,
    "x'·y+x·y'": lambda x, y: (1 - x) & y | x & (1 - y),
    "x·y+x'·y'": lambda x, y: x & y | (1 - x) & (1 - y),
    "x'+y": lambda x, y: (1 - x) | y,
    "x·y'": lambda x, y: x & (1 - y),
    "x+y'": lambda x, y: x | (1 - y),
    "x'·y": lambda x, y: (1 - x) & y,
    "x": lambda x, y: x,
    "y": lambda x, y: y,
    "(x·y)'": lambda x, y: 1 - (x & y),
    "(x+y)'": lambda x, y: 1 - (x | y),
    "0": lambda x, y: 0,
    "1": lambda x, y: 1,
}
TABLES: dict[str, Table] = {
    name: tuple(f(x, y) for x, y in zip(X, Y)) for name, f in FUNCTIONS.items()
}

# 18쪽: x와 y를 바꾸면 같은 연산이 되는 셋과 투영 둘을 뺀 11개다.
OPERATIONS = [name for name in TABLES if name not in ("y'", "x+y'", "x·y'", "x", "y")]


def closure(names: Iterable[str]) -> set[Table]:
    """x와 y에서 시작해 주어진 연산만 되풀이해서 만들 수 있는 두 변수 함수를 구한다.

    >>> sorted(closure(["x'"]))
    [(0, 0, 1, 1), (0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 0, 0)]
    """
    operations = [TABLES[name] for name in names]
    made = {X, Y}
    while True:
        new = {
            tuple(operation[2 * a + b] for a, b in zip(f, g))
            for operation in operations
            for f, g in product(made, repeat=2)
        }
        if new <= made:
            return made
        made |= new


def is_complete(names: Iterable[str]) -> bool:
    """완전한 기저인지 확인한다.

    두 변수 함수를 모두 만들면 ·와 '도 만들 수 있으므로 변수가 몇 개든 충분하다.

    >>> is_complete(["x·y", "x'"]), is_complete(["x·y"]), is_complete(["(x·y)'"])
    (True, False, True)
    """
    return len(closure(names)) == 16


def minimal_bases() -> list[frozenset[str]]:
    """어느 연산을 빼도 완전하지 않게 되는 완전한 기저를 작은 것부터 모두 구한다."""
    bases: list[frozenset[str]] = []
    for size in range(1, len(OPERATIONS) + 1):
        for names in map(frozenset, combinations(OPERATIONS, size)):
            if not any(base <= names for base in bases) and is_complete(names):
                bases.append(names)
    return bases


def and_gate(*inputs: int) -> int:
    return int(all(inputs))


def or_gate(*inputs: int) -> int:
    return int(any(inputs))


def not_gate(x: int) -> int:
    return 1 - x


def nand_gate(*inputs: int) -> int:
    return not_gate(and_gate(*inputs))


def product_form(zero_rows: Iterable[Sequence[int]], inputs: Sequence[int]) -> int:
    """함숫값이 0인 행들로 만든 15~17쪽의 식을 ·와 '만 써서 계산한다.

    행마다 0인 변수에 '를 붙여 곱한 뒤 전체에 '를 붙이고, 그 식들을 모두 곱한다.
    0인 행이 없는 함수는 원서에 설명이 없다. 여기서는 빈 곱이라 1이 되고,
    식으로 쓰려면 (x·x')'가 필요하다.

    16쪽의 F = (X'·Y')'·(X·Y')'이다.

    >>> [product_form([(0, 0), (1, 0)], row) for row in product((0, 1), repeat=2)]
    [0, 1, 0, 1]
    """
    factors = []
    for row in zero_rows:
        literals = [v if bit else not_gate(v) for bit, v in zip(row, inputs)]
        factors.append(not_gate(and_gate(*literals)))
    return and_gate(*factors)


def seat_belt_warning(a: int, b: int) -> int:
    """그림 3.2: 시동을 켰는데(a) 안전벨트를 매지 않았으면(b가 0) 1이다.

    15쪽 진리표의 첫 열 제목 S는 A여야 한다.
    """
    return and_gate(a, not_gate(b))


def not_from_nand(x: int) -> int:
    """그림 3.4의 아래쪽: 입력이 하나인 NAND."""
    return nand_gate(x)


def and_from_nand(x: int, y: int) -> int:
    """그림 3.4의 위쪽: NAND의 출력을 다시 입력이 하나인 NAND에 넣는다."""
    return nand_gate(nand_gate(x, y))
