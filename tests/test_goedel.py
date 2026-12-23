import pytest

from omnibus.goedel import decode, encode


def test_encode_multiplies_prime_powers():
    assert encode("0=0") == 2**6 * 3**5 * 5**6


def test_each_kind_of_variable_starts_from_13():
    assert encode("xpP") == 2**13 * 3 ** (13**2) * 5 ** (13**3)


def test_same_variable_gets_same_number():
    assert encode("x=x") == 2**13 * 3**5 * 5**13


@pytest.mark.parametrize("formula", ["", "0=0", "(∃x)(x=sy)", "(∃pPx)(x=sy)", "xyzx`"])
def test_decode_reverses_encode(formula):
    assert decode(encode(formula)) == formula


def test_decode_names_variables_in_order():
    assert decode(encode("z=y")) == "x=y"


def test_encode_rejects_unknown_symbol():
    with pytest.raises(ValueError, match="쓸 수 없는 기호"):
        encode("0=1")


# 3: 소수 2를 건너뜀, 2**14: 14는 소수의 거듭제곱이 아님, 2**49: 7은 상항 번호와 겹침
@pytest.mark.parametrize("number", [0, -1, 3, 2**14, 2**49])
def test_decode_rejects_other_numbers(number):
    with pytest.raises(ValueError, match="괴델 수가 아니다"):
        decode(number)
