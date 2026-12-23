import pytest

from primes import is_prime, is_witness


def test_small_numbers():
    expected = [n for n in range(2, 2000) if all(n % d for d in range(2, n))]
    assert [n for n in range(-5, 2000) if is_prime(n)] == expected


# 앞의 셋은 페르마 검사(조건 1)만으로는 잡기 어려운 카마이클 수다
@pytest.mark.parametrize("n", [561, 1105, 1729, 1373653, 2**67 - 1])
def test_composites(n):
    assert not is_prime(n)


@pytest.mark.parametrize("n", [1373677, 2**31 - 1, 2**127 - 1, 2**400 - 593])
def test_large_primes(n):
    assert is_prime(n)


def test_more_than_half_are_witnesses():
    # 원서의 정리: 합성수 n이면 2부터 n-1까지의 수 가운데 절반이 넘는 수가 증거다
    for n in (9, 15, 561, 1105):
        assert sum(is_witness(w, n) for w in range(2, n)) > (n - 2) / 2


def test_prime_has_no_witness():
    assert not any(is_witness(w, 97) for w in range(2, 97))
