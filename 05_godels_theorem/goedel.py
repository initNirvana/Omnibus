"""5장 Gödel's Theorem: 괴델 수.

기호에 붙이는 번호는 Omnibus가 아니라 어니스트 네이글과 제임스 뉴먼의
"괴델의 증명" 109쪽을 따른다. 변항 하나에 번호 하나를 주는 것도 그 책의 방식이다.
식을 소수의 거듭제곱으로 바꾸는 방법은 두 책이 같다.

>>> encode("0=0")  # 2**6 * 3**5 * 5**6
243000000
>>> decode(243000000)
'0=0'
"""

import re
from collections.abc import Iterator
from itertools import count
from math import prod

SIGNS = {sign: number for number, sign in enumerate("~∨⊃∃=0s(),+×", start=1)}
SIGN_OF = {number: sign for sign, number in SIGNS.items()}

# 변항의 번호는 12보다 큰 소수의 거듭제곱이다. 숫자 변항은 1제곱, 문장 변항은 2제곱,
# 술어 변항은 3제곱이다. 세 글자를 다 쓰면 x`, y`처럼 `를 붙인다.
VARIABLES = {1: "xyz", 2: "pqr", 3: "PQR"}

TOKEN = re.compile(r"[~∨⊃∃=0s(),+×]|[xyzpqrPQR]`*")


def primes(start: int = 2) -> Iterator[int]:
    """start 이상의 소수를 차례로 만든다."""
    return (n for n in count(start) if all(n % d for d in range(2, int(n**0.5) + 1)))


def encode(formula: str) -> int:
    """식을 괴델 수로 바꾼다."""
    tokens = TOKEN.findall(formula)
    if "".join(tokens) != formula:
        raise ValueError(f"쓸 수 없는 기호가 있다: {formula!r}")

    numbers = dict(SIGNS)
    for power, letters in VARIABLES.items():
        names = dict.fromkeys(token for token in tokens if token[0] in letters)
        for name, prime in zip(names, primes(13), strict=False):
            numbers[name] = prime**power
    return prod(
        prime ** numbers[token] for prime, token in zip(primes(), tokens, strict=False)
    )


def decode(number: int) -> str:
    """괴델 수를 식으로 되돌린다.

    변항의 원래 이름은 괴델 수에 남지 않으므로 소수 13, 17, 19에 차례로 x, y, z를 붙인다.
    """
    if number < 1:
        raise ValueError(f"괴델 수가 아니다: {number}")

    symbols = []
    for prime in primes():
        if number == 1:
            break
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        symbols.append(SIGN_OF.get(exponent) or _variable(exponent))
    return "".join(symbols)


def _variable(number: int) -> str:
    for power, letters in VARIABLES.items():
        for index, prime in enumerate(primes(13)):
            if prime**power == number:
                return letters[index % 3] + "`" * (index // 3)
            if prime**power > number:
                break
    raise ValueError(f"괴델 수가 아니다: 지수 {number}에 해당하는 기호가 없다")
