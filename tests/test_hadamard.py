from itertools import combinations

import numpy as np
import pytest

from omnibus.hadamard import hadamard


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_rows_are_orthogonal(n):
    h = hadamard(n)
    assert (h @ h.T == 2**n * np.eye(2**n)).all()


def test_rows_of_h5_differ_in_16_places():
    # 원서: 매리너 호의 부호는 어느 두 행을 골라도 정확히 16곳이 다르다
    assert {int((a != b).sum()) for a, b in combinations(hadamard(5), 2)} == {16}


def test_rejects_zero():
    with pytest.raises(ValueError, match="1 이상"):
        hadamard(0)
