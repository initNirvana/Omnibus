from itertools import product

import pytest

from resolution import (
    AXIOMS,
    EMPTY,
    PRINTED,
    P,
    f,
    negate,
    resolve,
    substitute,
    unify,
    unit_closure,
    variables,
)

STATES = list(product((0, 1), repeat=4))


def crossings(state):
    """절을 쓰지 않은 실제 규칙. 사람은 혼자 건너거나 하나를 태우고 건넌다."""

    def safe(m, w, g, c):
        return m == g or g not in (w, c)

    if not safe(*state):
        return set()
    man = state[0]
    boats = [{0}] + [{0, i} for i in (1, 2, 3) if state[i] == man]
    after = {tuple(v ^ (i in boat) for i, v in enumerate(state)) for boat in boats}
    return {s for s in after if safe(*s)}


def crossings_by_clauses(axioms, state):
    """절 3~6에 P(state)를 도출하고, 남은 E는 절 2로 지운다."""
    found = set()
    for number in (3, 4, 5, 6):
        for clause in resolve(axioms[number], frozenset({P(*state)})):
            found |= positions({clause} | resolve(clause, axioms[2]))
    return found


def distances(moves):
    """0000에서 너비 우선 탐색으로 구한 이동 횟수."""
    distance = {(0, 0, 0, 0): 0}
    queue = [(0, 0, 0, 0)]
    for state in queue:
        for after in moves(state) - distance.keys():
            distance[after] = distance[state] + 1
            queue.append(after)
    return distance


def positions(clauses):
    return {
        tuple(literal[1:])
        for clause in clauses
        if len(clause) == 1
        for literal in clause
        if literal[0] == "P"
    }


def test_resolution_on_page_387():
    q, r, s = ("Q", "x", "y"), ("R", "y"), ("S", "x")
    left = frozenset({negate(P("x")), q, r})
    right = frozenset({P("x"), negate(s)})
    assert resolve(left, right) == {frozenset({q, r, negate(s)})}


def test_unification_on_page_387():
    a = ("a",)
    s = unify(P(a, f("x")), P("x", "y"))
    assert s is not None
    assert substitute(P(a, f("x")), s) == substitute(P("x", "y"), s) == P(a, f(a))


def test_separate_variables_give_a_more_general_resolvent():
    # 원서의 대입 x = a를 두 절에 함께 쓰면 R(a)만 남는다
    left = frozenset({P(("a",), f("x")), ("R", "x")})
    right = frozenset({negate(P("x", "y"))})
    assert resolve(left, right) == {frozenset({("R", "x")})}


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("x", f("x")),
        (P("x", "y"), P(f("y"), f("x"))),  # 두 단계를 거쳐 자기 자신을 포함한다
        (P(0), P(1)),
        (P("x", "x"), P(0, 1)),
        (P("x"), ("Q", "x")),
        (P("x"), P("x", "y")),
    ],
)
def test_not_unifiable(a, b):
    assert unify(a, b) is None


def test_equality_axioms_do_not_contradict():
    # 변수가 자기 자신을 포함하는지 확인하지 않으면 E(x, x)와 ~E(x, f(x))에서 모순이 나온다
    assert resolve(PRINTED[1], PRINTED[2]) == set()


def test_diagram_on_page_389():
    first = frozenset({P(1, 0, 1, 0)})
    assert resolve(PRINTED[4], PRINTED[7]) == {first}

    lifted = frozenset(
        {
            negate(P("x", f("x"), "x", f("x"))),
            P(f("x"), f("x"), "x", f("x")),
        }
    )
    assert resolve(PRINTED[6], PRINTED[2]) == {lifted}
    assert {substitute(literal, {"x": 1}) for literal in lifted} == {
        negate(P(1, 0, 1, 0)),
        P(0, 0, 1, 0),
    }
    assert resolve(lifted, first) == {frozenset({P(0, 0, 1, 0)})}


@pytest.mark.parametrize("state", STATES)
def test_corrected_clauses_allow_exactly_the_real_crossings(state):
    assert crossings_by_clauses(AXIOMS, state) == crossings(state)


def test_printed_clauses_miss_two_crossings():
    missing = {
        (state, after)
        for state in STATES
        for after in crossings(state) ^ crossings_by_clauses(PRINTED, state)
    }
    assert missing == {
        ((0, 0, 1, 0), (1, 0, 1, 0)),
        ((1, 1, 0, 1), (0, 1, 0, 1)),
    }


def test_corrected_clauses_solve_the_puzzle():
    derived = unit_closure(AXIOMS.values())
    distance = distances(crossings)
    assert EMPTY in derived
    assert positions(derived) == distance.keys()
    assert distance[1, 1, 1, 1] == 7
    assert (0, 1, 1, 0) not in distance  # 388쪽: 참이면 곤란한 배치


def test_printed_clauses_do_not_reach_the_goal():
    derived = unit_closure(PRINTED.values())
    assert EMPTY not in derived
    reached = distances(lambda state: crossings_by_clauses(PRINTED, state))
    assert positions(derived) == reached.keys()
    assert reached.keys() == distances(crossings).keys() - {(0, 1, 0, 1), (1, 1, 1, 1)}


@pytest.mark.parametrize("axioms", [PRINTED, AXIOMS])
def test_clauses_alone_are_satisfiable_without_values_of_f(axioms):
    # 기호 1을 2로 해석하는 모형. f(0) = 1을 절로 적지 않으면 막을 수 없다
    flip = {0: 1, 1: 0, 2: 0}

    def value(term, s):
        if isinstance(term, tuple):
            return flip[value(term[1], s)]
        return s[term] if isinstance(term, str) else {0: 0, 1: 2}[term]

    def holds(literal, s):
        if literal[0] == "~":
            return not holds(literal[1], s)
        values = [value(term, s) for term in literal[1:]]
        return values[0] == values[1] if literal[0] == "E" else 2 not in values

    for clause in axioms.values():
        names = sorted(set().union(*map(variables, clause)))
        for values in product(flip, repeat=len(names)):
            s = dict(zip(names, values, strict=True))
            assert any(holds(literal, s) for literal in clause)
