"""8장 Random Numbers: 의사 난수 생성기.

두 생성기 모두 끝없이 값을 만들므로 islice로 필요한 만큼만 꺼낸다.

>>> from itertools import islice
>>> list(islice(lcg(k=19, c=51, m=100, seed=25), 12))
[25, 26, 45, 6, 65, 86, 85, 66, 5, 46, 25, 26]
"""

from collections.abc import Iterator


def lcg(k: int, c: int, m: int, seed: int) -> Iterator[int]:
    """선형 합동 생성기: x = (k * x + c) mod m."""
    x = seed
    while True:
        yield x
        x = (k * x + c) % m


def logistic_map(r: float, seed: float) -> Iterator[float]:
    """로지스틱 맵: x = r * x * (1 - x).

    seed는 0과 1 사이의 값이고, r이 3.57에서 4 사이일 때 대체로 난수처럼 보인다.
    """
    x = seed
    while True:
        yield x
        x = r * x * (1 - x)
