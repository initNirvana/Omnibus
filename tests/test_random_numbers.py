from itertools import islice

import pytest

from omnibus.random_numbers import lcg, logistic_map


# 수열은 원서와 같은 매개변수에서 시작하지만 주기는 직접 계산한 값이다
@pytest.mark.parametrize(("m", "period"), [(100, 10), (101, 25)])
def test_lcg_period(m, period):
    values = list(islice(lcg(k=19, c=51, m=m, seed=25), period + 1))
    assert values[-1] == values[0]
    assert len(set(values)) == period


def test_lcg_matches_second_sequence_in_book():
    values = list(islice(lcg(k=19, c=51, m=101, seed=25), 10))
    assert values == [25, 21, 46, 16, 52, 29, 97, 76, 81, 75]


def test_logistic_map():
    values = list(islice(logistic_map(r=4, seed=0.8), 1000))
    assert values[1] == pytest.approx(0.64)
    assert all(0 <= x <= 1 for x in values)
