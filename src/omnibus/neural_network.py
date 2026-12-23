"""36장 Neural Networks That Learn: 극좌표를 직교좌표로 바꾸는 법을 배우는 신경망.

원서의 POLARNET이다. 입력 뉴런 3개(r, theta, 편향), 중간 뉴런 n개, 출력 뉴런
2개(x, y)이고 synone과 syntwo가 그 사이의 시냅스 값이다.

원서의 의사코드에서 바로잡은 것 (247쪽):

- sigmoid(i) = 1 - medin(i)^2가 아니라 1 - medout(i)^2이다. 245쪽의 설명 1 - y^2과도
  맞다. 인쇄된 대로 하면 학습하다가 값이 발산한다.
- 마지막 줄의 synone(1, j)는 synone(i, j)이다. 인쇄된 대로 하면 r의 시냅스만 바뀌어
  평균 오차가 0.44 부근에서 줄지 않는다.
- 첫 시냅스 층의 반복은 2까지가 아니라 3까지다. 순전파(246쪽)는 입력을 3개 쓴다.

243쪽의 쌍곡탄젠트 식도 분모가 e^x - e^-x로 잘못 인쇄되어 있다. e^x + e^-x가 맞다.
"""

import numpy as np
from numpy.typing import NDArray

type Array = NDArray[np.float64]

BIAS = 1.0  # 원서에는 편향 뉴런의 값이 없다


def convert(synone: Array, syntwo: Array, inputs: Array) -> tuple[Array, Array]:
    """순전파(246쪽). 중간 뉴런의 출력 medout과 신경망의 출력을 돌려준다."""
    medout = np.tanh(inputs @ synone)
    return medout, medout @ syntwo


def back_propagate(
    synone: Array,
    syntwo: Array,
    inputs: Array,
    medout: Array,
    error: Array,
    rate: float,
) -> None:
    """역전파(247쪽). 오차가 줄어드는 쪽으로 두 시냅스 배열을 직접 고친다.

    원서의 순서대로 sigma는 이미 고친 syntwo로 계산한다.
    """
    syntwo += rate * np.outer(medout, error)
    sigma = syntwo @ error
    sigmoid = 1 - medout**2
    synone += rate * np.outer(inputs, sigmoid * sigma)


def train(
    trials: int = 50_000, medial: int = 40, rate: float = 0.01, seed: int = 0
) -> tuple[Array, Array, Array]:
    """무작위 점으로 학습하고 synone, syntwo, 매번의 오차 E를 돌려준다.

    E는 245쪽의 정의대로 두 오차의 제곱합의 제곱근, 곧 목표 점까지의 거리다.
    원서는 점을 뽑는 방법을 단위원 안이라고만 한다. 여기서는 r을 0부터 1까지,
    theta를 -pi부터 pi까지(라디안)에서 고르게 뽑는다. 여러 방법 가운데 그림 36.3과
    가까운 것을 골랐으므로, 학습 곡선이 비슷한 것을 독립적인 검증으로 볼 수는 없다.

    >>> synone, syntwo, errors = train(trials=100)
    >>> synone.shape, syntwo.shape, errors.shape
    ((3, 40), (40, 2), (100,))
    """
    rng = np.random.default_rng(seed)
    synone = 0.1 * rng.random((3, medial))
    syntwo = 0.1 * rng.random((medial, 2))
    errors = np.empty(trials)
    for trial in range(trials):
        r, theta = rng.random(), rng.uniform(-np.pi, np.pi)
        inputs = np.array([r, theta, BIAS])
        medout, output = convert(synone, syntwo, inputs)
        error = np.array([r * np.cos(theta), r * np.sin(theta)]) - output
        back_propagate(synone, syntwo, inputs, medout, error, rate)
        errors[trial] = np.hypot(*error)
    return synone, syntwo, errors
