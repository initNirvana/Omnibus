"""50장 Detecting Primes: 라빈의 확률적 소수 판별.

>>> is_prime(2**31 - 1)
True
>>> is_prime(2**32 + 1)  # 641 * 6700417
False
"""

from math import gcd
from random import randint


def is_witness(w: int, n: int) -> bool:
    """w가 n이 합성수라는 증거인지 확인한다.

    다음 중 하나를 만족하면 증거다.

    1. w^(n-1) mod n이 1이 아니다.
    2. m = (n-1) / 2^k가 정수이고 1 < gcd(w^m - 1, n) < n인 k가 있다.

    원서 336쪽에는 조건 1이 등호로, 조건 2의 w^m이 w^n으로 잘못 인쇄되어 있다.
    """
    if pow(w, n - 1, n) != 1:
        return True
    m = n - 1
    while m % 2 == 0:
        m //= 2
        if 1 < gcd(pow(w, m, n) - 1, n) < n:
            return True
    return False


def is_prime(n: int, trials: int = 40) -> bool:
    """2부터 n-1까지의 수에서 무작위로 trials개를 골라 증거가 없으면 소수로 본다.

    False는 항상 맞다. 합성수를 소수라고 할 확률은 2^-trials보다 작다.
    """
    if n < 4:
        return n in (2, 3)
    return not any(is_witness(randint(2, n - 1), n) for _ in range(trials))
