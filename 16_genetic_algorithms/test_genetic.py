from itertools import combinations, permutations, product
from random import Random

import pytest

from genetic import breed, crossover, decode_tour, encode_tour, maximize, value


def test_one_generation_makes_15_solutions():
    # 원서 105쪽: 10개에 교배로 셋, 돌연변이로 둘을 더한다
    # 상위 여섯과 하위 넷을 000000과 111111로 두면 새 염색체의 출처가 드러난다
    population = ["000000"] * 6 + ["111111"] * 4
    for seed in range(100):
        new = breed(population, Random(seed))
        assert len(population + new) == 15
        assert [c.count("1") for c in new] == [0, 0, 0, 1, 5]


@pytest.mark.parametrize("seed", range(20))
def test_best_solution_never_gets_worse(seed):
    def f(x):
        return -((x - 0.3) ** 2)

    # 같은 seed면 앞 세대가 같으므로 세대 수만 늘려 비교한다
    runs = [maximize(f, g, Random(seed)) for g in range(21)]
    assert all(len(population) == 10 for population in runs)
    best = [f(value(population[0])) for population in runs]
    assert best == sorted(best)


def test_usually_finds_a_single_peak_in_20_generations():
    # 성공률은 93%쯤이다. 기준 85%는 그 결과를 보고 여유를 두어 정했다
    best = [
        value(maximize(lambda x: -((x - 0.3) ** 2), 20, Random(seed))[0])
        for seed in range(300)
    ]
    assert sum(abs(x - 0.3) < 1 / 64 for x in best) > 0.85 * 300


def test_population_can_be_stuck_next_to_the_peak():
    # 011111에서 한 비트를 바꾼 여섯 개는 모두 1/2에서 더 멀다
    new = breed(["011111"] * 10, Random(0))
    assert new[:3] == ["011111"] * 3
    neighbors = [31 ^ (1 << bit) for bit in range(6)]
    assert min(abs(n - 32) for n in neighbors) > abs(31 - 32)


def test_printed_function_peaks_outside_the_chromosomes():
    # 원서 107쪽의 함수는 [0, 1]에서 증가한다. 차이가 1/64보다 작아야 성공이다
    points = [8 * x * x + 8 * x - 1 for x in (i / 64 for i in range(65))]
    assert points == sorted(points)
    assert 1 - value("111111") == 1 / 64


def test_tours_and_codes_match_one_to_one():
    tours = {"".join(p) for p in permutations("ABCDEF")}
    # 원서 106쪽: i번째 숫자는 7 - i를 넘지 않는다
    codes = {
        "".join(map(str, digits))
        for digits in product(*(range(1, 8 - i) for i in range(1, 7)))
    }
    assert len(tours) == len(codes) == 720
    assert {encode_tour(tour) for tour in tours} == codes
    assert {decode_tour(code) for code in codes} == tours
    assert all(decode_tour(encode_tour(tour)) == tour for tour in tours)


def test_crossed_codes_are_always_tours():
    codes = {encode_tour("".join(p)) for p in permutations("ABCDEF")}
    for a, b in combinations(codes, 2):
        for point in range(1, 6):
            assert codes.issuperset(crossover(a, b, point))


def test_crossed_tours_may_not_be_tours():
    assert crossover("BDAFCE", "ABCDEF", 3)[0] == "BDADEF"


def test_crossover_in_the_text():
    children = crossover("231311", "512121", 4)
    assert children == ("231321", "512111")
    # 원서는 둘째를 FACBDE라고 한다
    assert [decode_tour(c) for c in children] == ["BDAFEC", "EACBDF"]
    assert encode_tour("FACBDE") == "612111"


def test_standard_order_is_all_ones():
    assert encode_tour("ABCDEF") == "111111"
    with pytest.raises(ValueError, match="부호가 아니다"):
        decode_tour("123456")


def test_figure_16_2():
    # 경로는 그림의 화살표를 A부터 따라간 것이다
    figure = {"12321": "ACEDB", "11121": "ABCED", "12121": "ACBED"}
    assert {code: decode_tour(code) for code in figure} == figure
    assert crossover("12321", "11121", 2)[0] == "12121"


@pytest.mark.parametrize("tour", ["AAB", "BCD", "ABCDEFGHIJ"])
def test_rejects_invalid_tours(tour):
    with pytest.raises(ValueError, match="한 번씩"):
        encode_tour(tour)


@pytest.mark.parametrize("code", ["011111", "711111", "111112"])
def test_rejects_invalid_codes(code):
    with pytest.raises(ValueError, match="부호가 아니다"):
        decode_tour(code)
