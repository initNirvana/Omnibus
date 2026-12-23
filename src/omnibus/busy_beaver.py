"""39장 Noncomputable Functions: 바쁜 비버.

Σ(n)은 상태가 n개인 기계가 0으로 찬 테이프에서 시작해 멈출 때까지 남길 수 있는
1의 최대 개수다. 멈추는 명령(원서의 E0 → H1R)도 1을 쓰고 한 단계로 센다.

원서 266쪽 표의 Σ(5) ≥ 4098은 2024년에 등호로 증명되었다. 5상태 기계의 최대 단계
수는 47,176,870이다(The bbchallenge Collaboration, arXiv:2509.12337).

>>> from omnibus.turing import run
>>> ones, program = busiest(2)
>>> ones
4
>>> run(program, [""], start="A", blank="0")
Result(state='H', tapes=('1111',), steps=6)
"""

from itertools import product

from omnibus.turing import MOVES

type Rule = tuple[str, str, str, str, str]

# 267쪽의 Buntrock-Marxen 기계. 11,798,826단계 만에 1을 4098개 남기고 멈춘다.
# 1의 개수는 최대지만, 단계 수가 최대인 47,176,870단계짜리와는 다른 기계다.
#   run(BUNTROCK_MARXEN, [""], start="A", blank="0", max_steps=12_000_000)
BUNTROCK_MARXEN: list[Rule] = [
    ("A", "0", "B", "1", "L"),
    ("A", "1", "A", "1", "L"),
    ("B", "0", "C", "1", "R"),
    ("B", "1", "B", "1", "R"),
    ("C", "0", "A", "1", "L"),
    ("C", "1", "D", "1", "R"),
    ("D", "0", "A", "1", "L"),
    ("D", "1", "E", "1", "R"),
    ("E", "0", "H", "1", "R"),
    ("E", "1", "C", "0", "R"),
]

# 멈추는 n상태 기계의 최대 단계 수. n = 2, 3은 Lin과 Rado(1965), 4는 Brady(1983)가 증명했다.
MAX_STEPS = {1: 1, 2: 6, 3: 21, 4: 107}


def busiest(n: int) -> tuple[int, list[Rule]]:
    """Σ(n)과, 그만큼 1을 남기는 기계 하나를 찾는다.

    빈 명령표로 시작해, 정하지 않은 상황을 만날 때만 가능한 명령으로 갈라진다.
    MAX_STEPS[n]단계 안에 멈추지 않는 기계는 영원히 돈다고 보고 버린다. 따라서 찾은
    기계는 그 자체로 Σ(n)의 하한을 보이지만, 최댓값이라는 결론은 위의 증명에 기댄다.
    """
    if n not in MAX_STEPS:
        raise ValueError(f"n은 1부터 4까지만 된다: {n}")
    best: tuple[int, list[Rule]] = 0, []
    stack: list[tuple[dict[tuple[str, str], Rule], dict[int, str], str, int, int]]
    stack = [({}, {}, "A", 0, 0)]
    while stack:
        rules, cells, state, position, steps = stack.pop()
        while steps < MAX_STEPS[n]:
            read = cells.get(position, "0")
            rule = rules.get((state, read))
            if rule is None:
                break
            _, _, state, cells[position], move = rule
            position += MOVES[move]
            steps += 1
        else:
            continue

        # 여기서 멈춘다면 1을 쓰는 것이 가장 좋다.
        ones = [*cells.values()].count("1") + (read == "0")
        if ones > best[0]:
            best = ones, [*rules.values(), (state, read, "H", "1", "R")]

        # 멈추는 명령이 들어갈 자리 하나는 남겨야 한다.
        if len(rules) == 2 * n - 1:
            continue
        # 상태 이름만 바꾼 기계를 거르려고, 새 상태는 이름순으로 하나만 연다.
        seen = {"A"} | {rule[2] for rule in rules.values()}
        states = "ABCD"[: min(len(seen) + 1, n)]
        # 좌우를 뒤집은 기계를 거르려고, 첫 이동은 오른쪽으로 고정한다.
        for after, write, move in product(states, "01", "LR" if rules else "R"):
            rule = (state, read, after, write, move)
            stack.append(
                ({**rules, (state, read): rule}, cells.copy(), state, position, steps)
            )
    return best
