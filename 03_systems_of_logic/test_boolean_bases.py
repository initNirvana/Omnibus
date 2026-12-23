from itertools import combinations, product

import pytest

from boolean_bases import (
    OPERATIONS,
    TABLES,
    X,
    Y,
    and_from_nand,
    closure,
    is_complete,
    minimal_bases,
    not_from_nand,
    product_form,
    seat_belt_warning,
)

NOT, AND, OR, XOR, EQUIV = "x'", "x·y", "x+y", "x'·y+x·y'", "x·y+x'·y'"
IMPLY, NONIMPLY = "x'+y", "x'·y"

# 원서 18쪽 그림 3.1의 점, 선, 색칠한 삼각형
FIGURE = {
    frozenset(base)
    for base in [
        ("(x·y)'",),
        ("(x+y)'",),
        (NOT, IMPLY),
        (NOT, NONIMPLY),
        (NOT, AND),
        (NOT, OR),
        (IMPLY, NONIMPLY),
        (IMPLY, "0"),
        (NONIMPLY, "1"),
        (AND, "0", EQUIV),
        (AND, EQUIV, XOR),
        (AND, XOR, "1"),
        (OR, "0", EQUIV),
        (OR, EQUIV, XOR),
        (OR, XOR, "1"),
    ]
}
MISSING = {frozenset({IMPLY, XOR}), frozenset({NONIMPLY, EQUIV})}


def test_page_16_table_lists_every_function():
    # 16쪽 함수 이름의 뜻대로 손으로 적은 진리표다. 순서는 표와 같다
    by_name = [
        *("0111", "0001", "1100", "1010", "0110", "1001", "1101", "0010"),
        *("1011", "0100", "0011", "0101", "1110", "1000", "0000", "1111"),
    ]
    assert ["".join(map(str, table)) for table in TABLES.values()] == by_name
    assert len(set(TABLES.values())) == 16


def test_five_functions_add_nothing_as_operations():
    assert len(OPERATIONS) == 11
    for redundant, kept in [("y'", NOT), ("x+y'", IMPLY), ("x·y'", NONIMPLY)]:
        assert closure([redundant]) == closure([kept])
    assert closure(["x", "y"]) == {X, Y}


def test_figure_misses_two_bases():
    found = set(minimal_bases())
    assert FIGURE < found
    assert found - FIGURE == MISSING


def test_minimal_bases_agree_with_posts_theorem():
    # 에밀 포스트의 정리: 연산들이 다섯 부류 중 어느 것에도 통째로 들어가지 않아야 완전하다
    below = [(0, 1), (0, 2), (1, 3), (2, 3)]
    classes = [
        {n for n, t in TABLES.items() if t[0] == 0},
        {n for n, t in TABLES.items() if t[3] == 1},
        {n for n, t in TABLES.items() if all(t[i] <= t[j] for i, j in below)},
        {n for n, t in TABLES.items() if t[0] != t[3] and t[1] != t[2]},
        {n for n, t in TABLES.items() if sum(t) % 2 == 0},
    ]
    complete = {
        frozenset(names)
        for size in range(1, 12)
        for names in combinations(OPERATIONS, size)
        if not any(set(names) <= c for c in classes)
    }
    minimal = {b for b in complete if not any(b - {name} in complete for name in b)}
    assert set(minimal_bases()) == minimal


@pytest.mark.parametrize("base", [(AND, NOT), (OR, NOT), (OR, EQUIV, XOR)])
def test_page_17_minimal_examples(base):
    assert is_complete(base)
    assert not any(is_complete(part) for part in combinations(base, len(base) - 1))


@pytest.mark.parametrize("n", [1, 2, 3])
def test_product_form_expresses_every_function(n):
    rows = list(product((0, 1), repeat=n))
    for values in product((0, 1), repeat=len(rows)):
        zeros = [row for row, value in zip(rows, values) if value == 0]
        assert tuple(product_form(zeros, row) for row in rows) == values


def test_page_17_six_variable_row():
    # 행 010110의 식 x1'·x2·x3'·x4·x5·x6'는 그 행에서만 1이다
    row = (0, 1, 0, 1, 1, 0)
    for v in product((0, 1), repeat=6):
        a, b, c, d, e, f = v
        term = (1 - a) * b * (1 - c) * d * e * (1 - f)
        assert term == (v == row)
        assert product_form([row], v) == 1 - term


def test_circuits_match_their_truth_tables():
    rows = list(product((0, 1), repeat=2))
    assert [seat_belt_warning(a, b) for a, b in rows] == [0, 0, 1, 0]
    assert [and_from_nand(x, y) for x, y in rows] == [0, 0, 0, 1]
    assert [not_from_nand(x) for x in (0, 1)] == [1, 0]
