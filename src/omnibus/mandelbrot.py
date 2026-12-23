"""9장 Mathematical Research: 만델브로트 집합."""

import numpy as np
from numpy.typing import NDArray


def escape_counts(
    x_range: tuple[float, float],
    y_range: tuple[float, float],
    size: int,
    max_iter: int = 100,
) -> NDArray[np.int_]:
    """평면의 각 점 c에서 z = z**2 + c의 크기가 2를 넘을 때까지 반복한 횟수.

    max_iter번 안에 넘지 않은 점은 집합에 속한다고 보고 0으로 둔다.
    행은 y, 열은 x이고 둘 다 작은 값부터 시작한다.
    """
    c = np.linspace(*x_range, size) + 1j * np.linspace(*y_range, size)[:, np.newaxis]
    z = np.zeros_like(c)
    counts = np.zeros(c.shape, dtype=np.int_)
    bounded = np.ones(c.shape, dtype=np.bool_)
    for n in range(1, max_iter + 1):
        z[bounded] = z[bounded] ** 2 + c[bounded]
        escaped = bounded & (np.abs(z) > 2)
        counts[escaped] = n
        bounded &= ~escaped
    return counts
