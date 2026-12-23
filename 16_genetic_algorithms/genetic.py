"""16장 Genetic Algorithms: 함수의 최댓값 찾기와 외판원 경로의 부호.

원서 105쪽은 단순한 함수면 10~20세대에 좋은 추정이 나온다고 한다. 최댓값의 위치와의
차이가 1/64보다 작으면 성공이라는 원서의 기준으로 seed 0~1999에서 잰 성공률은 이렇다.

    함수            위치   10세대  20세대  100세대
    -(x-0.3)²       0.3    86%     93%     94%
    -8x²+8x-1       1/2    60%     68%     71%
    8x²+8x-1        1       0%      0%      0%

- 100세대가 지나도 실패가 남는 것은 011111(31/64)과 100000(1/2)처럼 이웃한 수의
  비트가 많이 달라서다. 10개가 모두 011111이 되면 한 비트만 바꿔서는 나아지지 않는다.
- 107쪽 연습문제 2의 8x²+8x-1은 [0, 1]에서 증가하기만 한다. 최댓값이 x=1에 있는데
  여섯 비트로는 63/64까지만 쓸 수 있어 가장 좋은 답도 차이가 정확히 1/64다.
  첫 항의 음수 부호가 빠졌다고 보면 1/2에서 최댓값 1을 갖지만, 이것은 추측이다.
"""

from collections.abc import Callable
from random import Random

GENES = 6
CITIES = "ABCDEFGHI"


def value(chromosome: str) -> float:
    """염색체를 소수점 아래의 2진수로 읽는다.

    >>> value("010111") == 23 / 64
    True
    """
    return int(chromosome, 2) / 2 ** len(chromosome)


def mutate(chromosome: str, gene: int) -> str:
    """0부터 센 gene번째 비트를 뒤집는다.

    >>> mutate("011110", 3)
    '011010'
    """
    flipped = "1" if chromosome[gene] == "0" else "0"
    return chromosome[:gene] + flipped + chromosome[gene + 1 :]


def crossover(a: str, b: str, point: int) -> tuple[str, str]:
    """앞의 point개 뒤에서 잘라 뒷부분을 서로 바꾼다.

    >>> crossover("110010", "010001", 3)
    ('110001', '010010')
    """
    return a[:point] + b[point:], b[:point] + a[point:]


def breed(population: list[str], rng: Random) -> list[str]:
    """좋은 순서로 놓인 10개에서 새 염색체 다섯 개를 만든다.

    상위 여섯을 세 쌍으로 묶어 교배해 셋을 얻고, 상위 여섯과 하위 넷에서 하나씩 골라
    돌연변이로 둘을 얻는다. 원서의 15개는 교배한 자손을 하나만 남길 때 맞는다.
    둘 다 남기면 18개가 된다.
    쌍과 자르는 곳, 남길 자손, 돌연변이를 고르는 법은 원서에 없어 무작위로 정했다.
    """
    top = rng.sample(population[:6], 6)
    children = [
        crossover(a, b, rng.randint(1, GENES - 1))[0]
        for a, b in zip(top[::2], top[1::2])
    ]
    mutants = [
        mutate(rng.choice(group), rng.randrange(GENES))
        for group in (population[:6], population[6:])
    ]
    return children + mutants


def maximize(f: Callable[[float], float], generations: int, rng: Random) -> list[str]:
    """[0, 1)에서 f를 크게 하는 염색체 10개를 좋은 순서로 돌려준다."""

    def fitness(chromosome: str) -> float:
        return f(value(chromosome))

    population = [format(rng.randrange(2**GENES), f"0{GENES}b") for _ in range(10)]
    population.sort(key=fitness, reverse=True)
    for _ in range(generations):
        candidates = population + breed(population, rng)
        population = sorted(candidates, key=fitness, reverse=True)[:10]
    return population


def encode_tour(tour: str) -> str:
    """도시를 하나씩 지우며 그때 남은 순서에서 몇 번째였는지 적는다.

    원서 106쪽은 ABCDEF의 부호를 123456이라고 하지만 이 방법으로는 111111이다.

    >>> encode_tour("BDAFCE")
    '231311'
    """
    left = list(CITIES[: len(tour)])
    if sorted(tour) != left:
        raise ValueError(f"A부터 최대 I까지 한 번씩 나와야 한다: {tour}")
    code = ""
    for city in tour:
        code += str(left.index(city) + 1)
        left.remove(city)
    return code


def decode_tour(code: str) -> str:
    """encode_tour를 거꾸로 한다. n자리 부호의 i번째 숫자는 1 이상 n + 1 - i 이하다.

    원서 106쪽은 512111이 FACBDE라고 하지만 EACBDF다. FACBDE의 부호는 612111이다.

    >>> decode_tour("231311")
    'BDAFCE'
    """
    left = list(CITIES[: len(code)])
    tour = ""
    for digit in map(int, code):
        if not 1 <= digit <= len(left):
            raise ValueError(f"경로의 부호가 아니다: {code}")
        tour += left.pop(digit - 1)
    return tour
