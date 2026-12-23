from fractions import Fraction as F
from itertools import combinations
from random import Random

import pytest

from simplex import pivot, simplex

C = [2, 1]
A = [[1, 5], [2, 3], [3, 1]]
B = [8, 6, 6]


def vertices(a, b):
    """두 변수일 때 경계선의 교점 중 모든 부등식을 만족하는 점."""
    lines = [(*row, v) for row, v in zip(a, b, strict=True)]
    lines += [(-1, 0, 0), (0, -1, 0)]
    points = set()
    for (p, q, u), (r, s, v) in combinations(lines, 2):
        if det := p * s - q * r:
            x, y = F(u * s - q * v, det), F(p * v - u * r, det)
            if all(i * x + j * y <= k for i, j, k in lines):
                points.add((x, y))
    return points


def test_tableaux_match_page_379():
    first, second, _ = simplex(C, A, B)
    assert first.columns == ["x1", "x2", "s1", "s2", "s3"]
    assert first.basis == ["s1", "s2", "s3"]
    assert first.rows == [
        [2, 1, 0, 0, 0, 0],
        [1, 5, 1, 0, 0, 8],
        [2, 3, 0, 1, 0, 6],
        [3, 1, 0, 0, 1, 6],
    ]
    assert second.basis == ["s1", "s2", "x1"]
    assert second.rows == [
        [0, F(1, 3), 0, 0, F(-2, 3), -4],
        [0, F(14, 3), 1, 0, F(-1, 3), 6],
        [0, F(7, 3), 0, 1, F(-2, 3), 2],
        [1, F(1, 3), 0, 0, F(1, 3), 2],
    ]


def test_optimum_matches_page_380_and_the_vertices():
    last = simplex(C, A, B)[-1]
    assert (last.point, last.z) == ([F(12, 7), F(6, 7)], F(30, 7))
    # 그림 57.2와 57.3의 다섯 꼭짓점
    corners = {(0, 0), (0, F(8, 5)), (F(6, 7), F(10, 7)), (F(12, 7), F(6, 7)), (2, 0)}
    assert vertices(A, B) == corners
    assert max(corners, key=lambda p: 2 * p[0] + p[1]) == tuple(last.point)


def test_printed_second_pivot_leaves_the_region():
    second = simplex(C, A, B)[1]
    ratios = [row[1] / row[-1] for row in second.rows[1:]]
    assert ratios == [F(14, 18), F(7, 6), F(1, 6)]
    printed = pivot(second, "x2", "s1")
    assert (printed.point, printed.z) == ([F(11, 7), F(9, 7)], F(31, 7))
    assert printed.rows[printed.basis.index("s2") + 1][-1] == -1
    assert 2 * F(11, 7) + 3 * F(9, 7) == 7  # 베트산은 6톤뿐이다


def test_random_problems_agree_with_the_vertices():
    rng = Random(57)
    for _ in range(300):
        a = [[rng.randint(1, 9), rng.randint(1, 9)] for _ in range(4)]
        b = [rng.randint(1, 30) for _ in range(4)]
        c = [rng.randint(-3, 9), rng.randint(-3, 9)]
        corners = vertices(a, b)
        steps = simplex(c, a, b)
        assert all(tuple(t.point) in corners for t in steps)
        assert steps[-1].z == max(c[0] * x + c[1] * y for x, y in corners)


@pytest.mark.parametrize("n", range(1, 8))
def test_klee_minty_needs_exponentially_many_pivots(n):
    # 380쪽: 피벗 횟수가 변수 개수에 따라 지수적으로 늘 수 있다. 이 문제는 원서에 없다
    c = [2 ** (n - 1 - j) for j in range(n)]
    a = [
        [2 ** (i - j + 1) if j < i else int(i == j) for j in range(n)] for i in range(n)
    ]
    steps = simplex(c, a, [5 ** (i + 1) for i in range(n)])
    assert len(steps) - 1 == 2**n - 1
    assert steps[-1].z == 5**n


def test_rejects_unbounded_problem():
    with pytest.raises(ValueError, match="끝없이"):
        simplex([1, 1], [[1, -1]], [1])


def test_rejects_negative_constant():
    with pytest.raises(ValueError, match="음수"):
        simplex([1], [[1]], [-1])


def test_rejects_mismatched_sizes():
    with pytest.raises(ValueError, match="크기"):
        simplex([1, 1], [[1]], [1])


def test_rejects_cycling():
    # 빌(Beale)의 예. 최댓값은 1/20이지만 원서의 규칙으로는 피벗 여섯 번마다 되돌아온다
    a = [[F(1, 4), -60, F(-1, 25), 9], [F(1, 2), -90, F(-1, 50), 3], [0, 0, 1, 0]]
    with pytest.raises(ValueError, match="되풀이"):
        simplex([F(3, 4), -150, F(1, 50), -6], a, [0, 0, 1])
