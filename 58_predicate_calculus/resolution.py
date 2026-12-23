"""58장 Predicate Calculus: 단일화와 도출, 늑대와 염소와 양배추 문제.

변수는 문자열 "x", 0과 1은 정수, 함수와 술어는 이름을 앞에 둔 튜플이다.
상수 a는 인수가 없는 함수 ("a",)이고, 부정은 ("~", 술어)다. 절은 리터럴의 집합이다.

원서의 절 8개로는 모순이 나오지 않는다. 두 가지를 바로잡았다.

- 388쪽의 절 6은 사람이 염소와 같은 쪽에 있을 때만 혼자 건너게 한다. 그러면
  P(1,1,0,1)에서 P(0,1,0,1)로 돌아올 수 없어 P(1,1,1,1)에 닿지 못한다. 조건은
  늑대와 양배추가 같은 쪽, 염소가 반대쪽인 것뿐이므로 염소의 자리를 z로 바꾼다.
- f(0) = 1과 f(1) = 0은 본문에만 있고 절에는 없다. 389쪽의 그림은 이 값을 계산해
  쓰므로 여기서도 대입할 때 계산한다(VALUES).

>>> EMPTY in unit_closure(PRINTED.values())
False
>>> EMPTY in unit_closure(AXIOMS.values())
True
"""

from collections.abc import Iterable

type Term = str | int | tuple[Term, ...]
type Clause = frozenset[Term]
type Substitution = dict[str, Term]

EMPTY: Clause = frozenset()  # 빈 절, 곧 모순
VALUES: dict[Term, Term] = {("f", 0): 1, ("f", 1): 0}


def P(*terms: Term) -> Term:
    """사람, 늑대, 염소, 양배추의 자리가 차례로 이 값일 수 있다. 0이 출발한 쪽이다."""
    return ("P", *terms)


def E(x: Term, y: Term) -> Term:
    """x와 y가 같다."""
    return ("E", x, y)


def f(x: Term) -> Term:
    """강의 반대쪽."""
    return ("f", x)


def negate(literal: Term) -> Term:
    """리터럴의 부정. 이중 부정은 지운다."""
    if isinstance(literal, tuple) and literal[0] == "~":
        return literal[1]
    return ("~", literal)


# 388쪽에 인쇄된 절
PRINTED: dict[int, Clause] = {
    1: frozenset({E("x", "x")}),
    2: frozenset({negate(E("x", f("x")))}),
    3: frozenset(
        {negate(P("x", "x", "y", "z")), E("y", "z"), P(f("x"), f("x"), "y", "z")}
    ),
    4: frozenset({negate(P("x", "y", "x", "z")), P(f("x"), "y", f("x"), "z")}),
    5: frozenset(
        {negate(P("x", "y", "z", "x")), E("y", "z"), P(f("x"), "y", "z", f("x"))}
    ),
    6: frozenset(
        {negate(P("x", "y", "x", "y")), E("x", "y"), P(f("x"), "y", "x", "y")}
    ),
    7: frozenset({P(0, 0, 0, 0)}),
    8: frozenset({negate(P(1, 1, 1, 1))}),
}
AXIOMS = PRINTED | {
    6: frozenset({negate(P("x", "y", "z", "y")), E("z", "y"), P(f("x"), "y", "z", "y")})
}


def variables(term: Term) -> set[str]:
    """항이나 리터럴에 나오는 변수."""
    if isinstance(term, str):
        return {term}
    if isinstance(term, tuple):
        return set().union(*map(variables, term[1:]))
    return set()


def substitute(term: Term, s: Substitution) -> Term:
    """변수에 값을 대입하고, VALUES에 있는 함수는 계산한다.

    >>> substitute(P("x", f("x"), "y"), {"x": 1})
    ('P', 1, 0, 'y')
    """
    if isinstance(term, str):
        return substitute(s[term], s) if term in s else term
    if isinstance(term, tuple):
        term = (term[0], *(substitute(t, s) for t in term[1:]))
        return VALUES.get(term, term)
    return term


def unify(a: Term, b: Term, s: Substitution | None = None) -> Substitution | None:
    """a와 b를 같게 만드는 가장 일반적인 대입. 없으면 None이다.

    원서 387쪽의 예이고, 답은 x = a, y = f(a)다.

    >>> unify(P(("a",), f("x")), P("x", "y"))
    {'x': ('a',), 'y': ('f', ('a',))}

    변수를 자기 자신이 들어 있는 항과 같게 할 수는 없다.

    >>> unify("x", f("x")) is None
    True

    f(x) = 1에서 x = 0을 거꾸로 찾지는 않는다.
    """
    s = {} if s is None else s
    a, b = substitute(a, s), substitute(b, s)
    if a == b:
        return s
    if isinstance(b, str):
        a, b = b, a
    if isinstance(a, str):
        return None if a in variables(b) else s | {a: b}
    if not (isinstance(a, tuple) and isinstance(b, tuple)):
        return None
    if a[0] != b[0] or len(a) != len(b):
        return None
    for x, y in zip(a[1:], b[1:], strict=True):
        s = unify(x, y, s)
        if s is None:
            return None
    return s


def rename(term: Term) -> Term:
    """모든 변수 이름에 '를 붙인다."""
    if isinstance(term, str):
        return term + "'"
    if isinstance(term, tuple):
        return (term[0], *map(rename, term[1:]))
    return term


def resolve(c: Clause, d: Clause) -> set[Clause]:
    """c와 d에서 리터럴 한 쌍을 지워 얻는 모든 절.

    변수는 절마다 따로 묶이므로 이름이 겹치면 d의 변수를 먼저 바꾼다. 원서 387쪽의
    x = a, y = f(a)는 두 절의 x를 같은 변수로 본 것이라 가장 일반적인 대입이 아니다.

    한 번에 한 쌍만 지운다. 한 절 안의 리터럴끼리 단일화해 합치는 인수화는 없어서
    P(x) ∨ P(y)와 ~P(x) ∨ ~P(y)의 모순은 찾지 못한다.
    """
    while set().union(*map(variables, c)) & set().union(*map(variables, d)):
        d = frozenset(map(rename, d))
    return {
        frozenset(substitute(rest, s) for rest in (c - {p}) | (d - {q}))
        for p in c
        for q in d
        if (s := unify(negate(p), q)) is not None
    }


def unit_closure(clauses: Iterable[Clause]) -> set[Clause]:
    """단위 도출로 얻는 모든 절. EMPTY가 들어 있으면 모순이다.

    원서 389쪽의 단위 우선 전략을 더 좁혀, 한쪽이 리터럴 하나인 쌍만 도출한다. 그래서
    EMPTY가 없다고 모순이 없다는 뜻은 아니다. 새 절이 끝없이 나오면 멈추지 않는다.
    강 건너기 문제에서는 f를 계산하므로 절의 수가 유한하다.
    """
    derived = set(clauses)
    while (
        new := {
            resolvent
            for unit in derived
            if len(unit) == 1
            for clause in derived
            for resolvent in resolve(clause, unit)
        }
        - derived
    ):
        derived |= new
    return derived
