"""57장 Linear Programming: 심플렉스 방법.

원서 375~380쪽의 화학 공장 문제다. x1 + 5x2 ≤ 8, 2x1 + 3x2 ≤ 6, 3x1 + x2 ≤ 6이고
x1, x2 ≥ 0일 때 z = 2x1 + x2를 최대로 만든다.

원서 380쪽은 두 번째 피벗에서 가장 큰 비가 s1 식의 14/18이라며 s1을 내보낸다.
그러나 379쪽의 표에서 s2 식의 비가 (7/3)/2 = 7/6으로 더 크므로 s2가 나가야 한다.
인쇄된 대로 하면 s2 = -1이 되어 영역을 벗어나고, 원서의 답 12/7, 6/7도 나오지 않는다.

>>> for t in simplex([2, 1], [[1, 5], [2, 3], [3, 1]], [8, 6, 6]):
...     print(*t.basis, "|", *t.point, "|", t.z)
s1 s2 s3 | 0 0 | 0
s1 s2 x1 | 2 0 | 4
s1 x2 x1 | 12/7 6/7 | 30/7
"""

from collections.abc import Sequence
from fractions import Fraction
from typing import NamedTuple

type Number = int | Fraction


class Tableau(NamedTuple):
    """한 단계의 연립방정식.

    rows의 첫 행은 -z 식이고 나머지는 basis 순서대로다. 각 행은 columns 순서의
    계수 뒤에 우변의 상수를 붙인 것이다.
    """

    columns: list[str]
    basis: list[str]
    rows: list[list[Fraction]]

    @property
    def z(self) -> Fraction:
        return -self.rows[0][-1]

    @property
    def point(self) -> list[Fraction]:
        """기저에 없는 변수를 0으로 두었을 때의 x1, x2, ..."""
        values = {v: row[-1] for v, row in zip(self.basis, self.rows[1:], strict=True)}
        return [values.get(v, Fraction(0)) for v in self.columns if v[0] == "x"]


def initial_tableau(
    c: Sequence[Number], a: Sequence[Sequence[Number]], b: Sequence[Number]
) -> Tableau:
    """식마다 여유 변수를 하나씩 더해 원서 379쪽의 첫 연립방정식을 만든다."""
    if len(a) != len(b) or any(len(row) != len(c) for row in a):
        raise ValueError("a, b, c의 크기가 맞지 않는다")
    if min(b, default=0) < 0:
        raise ValueError("우변이 음수면 원점이 영역 밖이라 시작할 수 없다")
    slacks = [f"s{i + 1}" for i in range(len(b))]
    rows = [[*c, *(0 for _ in b), 0]]
    for i, row in enumerate(a):
        rows.append([*row, *(int(i == j) for j in range(len(b))), b[i]])
    columns = [f"x{j + 1}" for j in range(len(c))] + slacks
    return Tableau(columns, slacks, [[Fraction(v) for v in row] for row in rows])


def pivot(t: Tableau, entering: str, leaving: str) -> Tableau:
    """가우스 소거로 기저의 leaving을 entering으로 바꾼다."""
    col = t.columns.index(entering)
    r = t.basis.index(leaving) + 1
    pivot_row = [v / t.rows[r][col] for v in t.rows[r]]
    rows = [
        pivot_row
        if i == r
        else [v - row[col] * p for v, p in zip(row, pivot_row, strict=True)]
        for i, row in enumerate(t.rows)
    ]
    return Tableau(t.columns, [entering if v == leaving else v for v in t.basis], rows)


def simplex(
    c: Sequence[Number], a: Sequence[Sequence[Number]], b: Sequence[Number]
) -> list[Tableau]:
    """ax ≤ b, x ≥ 0에서 cx를 최대로 만드는 과정의 단계별 표. 마지막이 최적해다.

    목적식의 계수가 가장 큰 변수가 들어오고, 계수/상수의 비가 가장 큰 식의 변수가
    나간다(379쪽). 목적식에 양의 계수가 없으면 멈춘다(380쪽). 원서에 없는 규칙은 셋이다.

    - 비가 같으면 앞의 것을 고른다.
    - 비는 계수가 양수인 식에서만 비교한다. 그런 식이 없으면 z가 끝없이 커진다.
    - 상수가 0이면 z가 늘지 않고 같은 기저로 되돌아올 수 있어, 그때는 포기한다.
    """
    steps = [initial_tableau(c, a, b)]
    seen = set()
    while max((t := steps[-1]).rows[0][:-1]) > 0:
        if frozenset(t.basis) in seen:
            raise ValueError("같은 기저가 되풀이되어 끝나지 않는다")
        seen.add(frozenset(t.basis))
        objective = t.rows[0][:-1]
        col = objective.index(max(objective))
        # 상수가 0이어도 되도록 가장 큰 계수/상수 대신 가장 작은 상수/계수를 찾는다
        ratios = {
            v: row[-1] / row[col]
            for v, row in zip(t.basis, t.rows[1:], strict=True)
            if row[col] > 0
        }
        if not ratios:
            raise ValueError("z가 끝없이 커져 최댓값이 없다")
        leaving = min(ratios, key=lambda v: ratios[v])
        steps.append(pivot(t, t.columns[col], leaving))
    return steps
