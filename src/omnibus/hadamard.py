"""12장 Error-Correcting Codes: 아다마르 행렬."""

import numpy as np
from numpy.typing import NDArray


def hadamard(n: int) -> NDArray[np.int_]:
    """크기가 2**n인 아다마르 행렬 H_n.

    원서는 H_(n+1) = H_n ⊗ H_1의 ⊗를 "cartesian product"라고 부르지만,
    성분마다 H_1을 곱해 넣는 크로네커 곱이다.

    >>> hadamard(2)
    array([[ 1,  1,  1,  1],
           [ 1, -1,  1, -1],
           [ 1,  1, -1, -1],
           [ 1, -1, -1,  1]])
    """
    if n < 1:
        raise ValueError(f"n은 1 이상이어야 한다: {n}")
    h1 = np.array([[1, 1], [1, -1]])
    h = h1
    for _ in range(n - 1):
        h = np.kron(h, h1)
    return h
