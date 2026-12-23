from itertools import pairwise

import numpy as np
import pytest

from splines import chord_knots, coefficients, segments, slopes, spline

# 원서 117쪽 그림 18.1에서 눈으로 읽은 제어점의 대략적인 위치
POINTS = np.array([[0, 121], [137, 68], [238, 93], [299, 192], [397, 156], [433, 0]])
UNIFORM = np.linspace(0, 1, len(POINTS))
KNOTS = pytest.mark.parametrize("knots", [UNIFORM, chord_knots(POINTS)])


def test_printed_coefficients_solve_the_four_conditions():
    # 행은 원서 118쪽의 조건 (1)~(4), 열은 a, b, c, d
    conditions = [[1, 0, 0, 0], [1, 1, 1, 1], [0, 1, 0, 0], [0, 1, 2, 3]]
    x0, x1, s0, s1 = np.eye(4)
    assert (conditions @ coefficients(x0, x1, s0, s1) == np.eye(4)).all()


def test_weights_of_the_two_vertices_sum_to_one():
    # x0에 곱해지는 식과 x1에 곱해지는 식을 더하면 상수 1이다
    x0, x1, s0, s1 = np.eye(4)
    weights = coefficients(x0, x1, s0, s1)
    assert (weights[:, 0] + weights[:, 1] == [1, 0, 0, 0]).all()


@KNOTS
def test_slopes_come_from_parabolas(knots):
    for i, slope in enumerate(slopes(POINTS, knots)):
        near = slice(max(0, min(i - 1, len(POINTS) - 3)), None)
        t, x = knots[near][:3], POINTS[near][:3]
        a, b, _ = np.polyfit(t - knots[i], x, 2)[::-1]
        assert a == pytest.approx(POINTS[i], abs=1e-9)
        assert slope == pytest.approx(b)


@KNOTS
def test_same_curve_as_solving_in_t(knots):
    # 원서 119쪽의 방법: 0과 1 대신 구간의 양 끝 t를 조건 (1)~(4)에 넣는다
    s = slopes(POINTS, knots)
    for i, (t0, t1) in enumerate(pairwise(knots)):
        conditions = [
            [1, t0, t0**2, t0**3],
            [1, t1, t1**2, t1**3],
            [0, 1, 2 * t0, 3 * t0**2],
            [0, 1, 2 * t1, 3 * t1**2],
        ]
        abcd = np.linalg.solve(conditions, [POINTS[i], POINTS[i + 1], s[i], s[i + 1]])
        t = np.linspace(t0, t1, 9)
        expected = np.vander(t, 4, increasing=True) @ abcd
        assert spline(POINTS, knots, t) == pytest.approx(expected, abs=1e-6)


@KNOTS
def test_passes_through_vertices_with_continuous_slope(knots):
    a, b, c, d = segments(POINTS, knots)
    h = np.diff(knots)[:, None]
    assert spline(POINTS, knots, knots) == pytest.approx(POINTS)
    assert (a + b + c + d)[:-1] == pytest.approx(a[1:])
    assert ((b + 2 * c + 3 * d) / h)[:-1] == pytest.approx((b / h)[1:])


def test_second_derivative_jumps():
    # 손으로 계산: 앞 구간은 -u/2 + u²/2, 다음 구간은 u/2 + 2u² - 3u³/2
    x = np.array([[0], [0], [1], [0], [0]])
    _, _, c, d = segments(x, np.arange(5.0))
    assert (2 * c + 6 * d)[0] == 1
    assert (2 * c)[1] == 4


def test_vertices_on_a_line_give_a_line():
    s = np.array([0, 1, 3, 4, 9])
    points = np.stack([2 * s + 1, -3 * s + 5], axis=1)
    t = np.linspace(0, 1, 50)
    x, y = spline(points, np.linspace(0, 1, 5), t).T
    assert 3 * x + 2 * y == pytest.approx(np.full(50, 13))
    # 간격을 거리에 맞추면 직선 위를 일정한 빠르기로 움직인다
    x, _ = spline(points, chord_knots(points), t).T
    assert x == pytest.approx(1 + 18 * t)


def test_uniform_spacing_overshoots_after_a_large_gap():
    # 원서 119쪽: 균일 간격은 제어점 사이가 갑자기 멀어지면 잘 맞지 않는다
    points = np.array([[0], [10], [11]])
    t = np.linspace(0, 1, 101)
    assert spline(points, np.linspace(0, 1, 3), t).max() > 11.5
    assert spline(points, chord_knots(points), t).max() == pytest.approx(11)


@pytest.mark.parametrize("knots", [[0, 1], [0, 1, 1], [0, 2, 1]])
def test_rejects_bad_knots(knots):
    with pytest.raises(ValueError, match="knots"):
        segments(np.array([[0], [1], [2]]), np.array(knots, dtype=float))


def test_rejects_two_points():
    with pytest.raises(ValueError):
        segments(np.array([[0], [1]]), np.array([0.0, 1.0]))
