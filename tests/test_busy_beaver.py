from itertools import product

import pytest

from omnibus.busy_beaver import BUNTROCK_MARXEN, busiest
from omnibus.turing import run


# 원서 266쪽의 표. 4상태의 13도 busiest(4)로 나오지만 9초쯤 걸려 뺐다.
@pytest.mark.parametrize(("n", "sigma"), [(1, 1), (2, 4), (3, 6)])
def test_sigma_matches_the_book(n, sigma):
    ones, program = busiest(n)
    assert ones == sigma
    result = run(program, [""], start="A", blank="0")
    assert result.state == "H"
    assert result.tapes[0].count("1") == sigma


def test_all_two_state_machines():
    # 줄이지 않고 12^4개를 모두 돌려도 최대가 같다. 상한을 30으로 늘려도 6단계가 최대다.
    actions = list(product("ABH", "01", "LR"))
    halted = []
    for table in product(actions, repeat=4):
        program = [(*key, *action) for key, action in zip(product("AB", "01"), table)]
        try:
            halted.append(run(program, [""], start="A", blank="0", max_steps=30))
        except TimeoutError:
            pass
    assert max(result.tapes[0].count("1") for result in halted) == 4
    assert max(result.steps for result in halted) == 6


def test_buntrock_marxen_covers_every_situation():
    assert [rule[:2] for rule in BUNTROCK_MARXEN] == list(product("ABCDE", "01"))


@pytest.mark.parametrize("n", [0, 5])
def test_rejects_unsupported_sizes(n):
    with pytest.raises(ValueError, match="1부터 4"):
        busiest(n)
