"""28장 Encoders and Multiplexers: 인코더, 디코더, 멀티플렉서와 간단한 메모리.

그림의 게이트 하나를 호출 하나로 옮겼다. 게이트의 입력도 그림의 위에서 아래 순서다.
그림의 연결은 모두 본문의 설명과 맞는다.

다만 189, 190쪽은 인코더를 2 X 4, 디코더를 4 X 2라고 써서 둘이 뒤바뀌었다.
그림 28.1의 3 X 8 디코더와 191쪽의 8 X 3 인코더처럼 입력 수를 먼저 쓰면
인코더가 4 X 2, 디코더가 2 X 4다.
"""

from collections.abc import Sequence

from boolean_bases import and_gate, not_gate, or_gate


def encoder(d0: int, d1: int, d2: int, d3: int) -> tuple[int, int]:
    """그림 28.2의 왼쪽: 1이 들어온 선의 번호를 (b1, b0)으로 낸다.

    정확히 한 선만 1이라고 가정한다. d0은 그림에서도 어느 게이트에도 닿지 않는다.

    >>> encoder(0, 0, 1, 0)
    (1, 0)
    """
    b0 = or_gate(d1, d3)
    b1 = or_gate(d2, d3)
    return b1, b0


def decoder(b1: int, b0: int) -> tuple[int, int, int, int]:
    """그림 28.2의 오른쪽: 번호가 b1b0인 선만 1인 (d0, d1, d2, d3)을 낸다.

    >>> decoder(1, 0)
    (0, 0, 1, 0)
    """
    not_b0 = not_gate(b0)
    not_b1 = not_gate(b1)
    return (
        and_gate(not_b0, not_b1),
        and_gate(b0, not_b1),
        and_gate(b1, not_b0),
        and_gate(b0, b1),
    )


def multiplexer(d: Sequence[int], s1: int, s0: int) -> int:
    """그림 28.3: 입력 넷 중 번호가 s1s0인 것을 내보낸다. 20쪽 그림 3.3과 같은 회로다.

    19쪽에는 S0 = 0, S1 = 1일 때 출력이 1번 선에 달렸다고 되어 있지만 2번 선이다.

    >>> multiplexer([0, 1, 0, 0], s1=1, s0=0), multiplexer([0, 0, 1, 0], s1=1, s0=0)
    (0, 1)
    """
    d0, d1, d2, d3 = d
    not_s1 = not_gate(s1)
    not_s0 = not_gate(s0)
    return or_gate(
        and_gate(d0, not_s1, not_s0),
        and_gate(d1, not_s1, s0),
        and_gate(d2, s1, not_s0),
        and_gate(d3, s1, s0),
    )


def store(words: Sequence[str], mar: str, mbr: str) -> list[str]:
    """그림 28.1: MBR의 내용을 MAR이 가리키는 단어에 저장한 뒤의 메모리다.

    MBR은 모든 단어에 이어져 있고, 디코더에서 1을 받은 단어만 그 값을 싣는다.
    3 X 8 디코더의 내부는 원서에서 연습문제라 출력만 계산한다. 메모리에서 읽는
    방법은 본문에도 그림에도 없다.

    >>> store(["0000"] * 8, mar="101", mbr="0111")
    ['0000', '0000', '0000', '0000', '0000', '0111', '0000', '0000']
    """
    load = [int(line == int(mar, 2)) for line in range(8)]
    return [mbr if signal else word for signal, word in zip(load, words, strict=True)]
