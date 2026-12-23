"""31장 Turing Machines: 1진수 곱셈 프로그램.

원서 209쪽의 명령 목록이고, 빈칸은 #로 쓴다. 두 명령을 바로잡았다.

- q3,X,q4,X,L의 q4는 q9여야 한다. 210쪽 그림 31.3에는 q9로 나와 있고, 목록에는
  q9로 들어가는 명령이 없다. 인쇄된 대로면 지우기 단계에 가지 못하고 q4에서 멈춘다.
- q9,*,q10,#,S의 S는 R이어야 한다. 그림에도 S로 나와 있지만, 그러면 q10이 방금
  지운 빈칸을 읽고 바로 멈춘다. 본문은 *를 지우고 오른쪽으로 가며 나머지도 지운다고 설명한다.

그림 31.2의 4 × 3이다.

>>> run(PROGRAM, ["1111X111"], start="q0")
Result(state='q11', tapes=('111111111111',), steps=344)
"""

from turing import run

LISTING = """
q0,1,q1,1,L   q1,#,q2,*,R
q2,#,q3,#,L   q2,*,q2,*,R   q2,1,q2,1,R   q2,X,q2,X,R   q2,A,q2,A,R
q3,1,q4,#,L   q3,X,q9,X,L
q4,1,q4,1,L   q4,X,q5,X,L
q5,*,q8,*,R   q5,1,q6,A,L   q5,A,q5,A,L
q6,#,q7,1,R   q6,*,q6,*,L   q6,1,q6,1,L
q7,*,q7,*,R   q7,1,q7,1,R   q7,X,q5,X,L   q7,A,q7,A,R
q8,#,q3,#,L   q8,1,q8,1,R   q8,X,q8,X,R   q8,A,q8,1,R
q9,*,q10,#,R  q9,1,q9,1,L
q10,#,q11,#,S q10,1,q10,#,R q10,X,q10,#,R q10,A,q10,#,R
"""
PROGRAM = [tuple(rule.split(",")) for rule in LISTING.split()]


def multiply(m: int, n: int) -> int:
    """m × n을 튜링 기계로 구한다.

    머리는 m의 왼쪽 끝 1에서 시작하므로 m은 1 이상이어야 한다. n은 0이어도 된다.
    곱이 수백을 넘으면 run의 max_steps에 걸려 TimeoutError가 날 수 있다.

    >>> multiply(4, 3)
    12
    """
    if m < 1 or n < 0:
        raise ValueError(f"m은 1 이상, n은 0 이상이어야 한다: {m}, {n}")
    return len(run(PROGRAM, ["1" * m + "X" + "1" * n], start="q0").tapes[0])
