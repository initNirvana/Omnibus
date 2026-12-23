"""18장 Spline Curves: 제어점을 모두 지나는 3차 스플라인.

이웃한 두 제어점 사이마다 3차식 x(t) = a + bt + ct² + dt³을 하나씩 둔다. 좌표마다
따로 계산하므로 점이 몇 차원이든 식이 같다.

>>> points = np.array([[0, 0], [1, 2], [3, 1], [4, 3]])
>>> spline(points, np.linspace(0, 1, 4), np.array([0, 1 / 2, 1]))
array([[0. , 0. ],
       [2. , 1.5],
       [4. , 3. ]])
"""

import numpy as np
from numpy.typing import NDArray

type Floats = NDArray[np.float64]


def coefficients(x0: Floats, x1: Floats, s0: Floats, s1: Floats) -> Floats:
    """0에서 값이 x0이고 미분이 s0, 1에서 값이 x1이고 미분이 s1인 3차식의 a, b, c, d.

    원서 118쪽의 식이고, 조건 (1)~(4)의 해가 맞다.
    """
    return np.array([x0, s0, 3 * (x1 - x0) - 2 * s0 - s1, 2 * (x0 - x1) + s0 + s1])


def chord_knots(points: NDArray) -> Floats:
    """제어점마다 매길 0에서 1까지의 매개변수. 이웃한 값의 간격은 두 점의 거리에 비례한다."""
    distance = np.linalg.norm(np.diff(points, axis=0), axis=1).cumsum()
    return np.concatenate([[0], distance / distance[-1]])


def slopes(points: NDArray, knots: Floats) -> Floats:
    """제어점마다 이웃한 세 점 (t, x)를 지나는 포물선의 미분을 구한다.

    원서는 앞뒤 점이 없는 양 끝의 기울기를 정하지 않았다. 여기서는 끝의 세 점을
    지나는 포물선을 쓰기로 했다. 그래서 점이 3개 이상이어야 한다.
    """
    return np.gradient(points, knots, axis=0, edge_order=2)


def segments(points: NDArray, knots: Floats) -> Floats:
    """구간마다 계수 a, b, c, d를 구한다. 결과의 모양은 (4, 구간 수, 차원)이다.

    원서 119쪽은 0과 1 대신 구간의 양 끝을 넣어 계수를 다시 구하라고 한다. 여기서는
    u = (t - 시작) / 길이로 바꿔 118쪽의 식을 그대로 쓴다. u로 미분한 값은 t로 미분한
    값에 구간의 길이를 곱한 것이다. 어느 쪽으로 해도 곡선은 같다.
    """
    length = np.diff(knots)
    if len(knots) != len(points) or (length <= 0).any():
        raise ValueError("knots는 제어점마다 하나씩이고 계속 커져야 한다")
    s, h = slopes(points, knots), length[:, None]
    return coefficients(points[:-1], points[1:], h * s[:-1], h * s[1:])


def spline(points: NDArray, knots: Floats, t: Floats) -> Floats:
    """매개변수 t마다 곡선 위의 점을 구한다. i번째 제어점은 t = knots[i]일 때 지난다.

    균일 3차 스플라인은 knots가 np.linspace(0, 1, 제어점 수)인 경우다.
    """
    a, b, c, d = segments(points, knots)
    i = np.searchsorted(knots[1:-1], t, side="right")
    u = ((t - knots[i]) / np.diff(knots)[i])[:, None]
    return a[i] + u * (b[i] + u * (c[i] + u * d[i]))
