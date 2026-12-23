from itertools import product

import pytest

from memory_circuits import decoder, encoder, multiplexer, store

# 189, 190쪽 본문: d0, d1, d2, d3은 b1b0 = 00, 01, 10, 11에 대응한다
LINES = [
    ((1, 0, 0, 0), (0, 0)),
    ((0, 1, 0, 0), (0, 1)),
    ((0, 0, 1, 0), (1, 0)),
    ((0, 0, 0, 1), (1, 1)),
]


@pytest.mark.parametrize(("d", "b"), LINES)
def test_encoder_and_decoder_are_opposites(d, b):
    assert encoder(*d) == b
    assert decoder(*b) == d


def test_encoder_needs_exactly_one_active_line():
    # 가정을 어기면 입력을 구별할 수 없다. 1인 선이 없으면 d0일 때와 출력이 같고,
    # d1과 d2가 함께 1이면 d3일 때와 같다
    assert encoder(0, 0, 0, 0) == encoder(1, 0, 0, 0)
    assert encoder(0, 1, 1, 0) == encoder(0, 0, 0, 1)


def test_multiplexer_sends_the_selected_line():
    # 19쪽 표의 (S0, S1) -> 선 번호
    selected = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}
    for (s0, s1), line in selected.items():
        for d in product((0, 1), repeat=4):
            assert multiplexer(d, s1, s0) == d[line]


@pytest.mark.parametrize("address", range(8))
def test_store_changes_only_the_addressed_word(address):
    words = [f"{8 + i:04b}" for i in range(8)]
    result = store(words, mar=f"{address:03b}", mbr="0111")
    assert result[address] == "0111"
    assert result[:address] == words[:address]
    assert result[address + 1 :] == words[address + 1 :]
