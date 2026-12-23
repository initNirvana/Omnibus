# 26장. 비결정성 (Nondeterminism)

- 원서: 26장, 174–180쪽 (1993년판)
- 상태: `미해결`
- 한 줄 요약: 비결정적·결정적 선형 유계 오토마타의 능력 동치성(`DSPACE(n) =? NSPACE(n)`)과 다항시간 비결정성(`P =? NP`)은 여전히 미해결이며, 대칭 로그공간(`SL = L`) 해소와 양방향 NFA 상태 하한 프리프린트 등 주변 경계가 진전되었다.

## 원서의 말

원서는 비결정적 오토마타가 현실에 존재하지는 않지만 이론적으로 매우 유용하며, 컴퓨터 과학의 가장 심오한 미해결 문제 중 하나로 이어진다고 밝힌다(`174–175쪽`). 이어 촘스키 위계의 4단계 모델 각각에서 비결정성이 미치는 효과를 비교한다.

- **유한 오토마타**: NFA와 DFA는 수리하는 언어 집합은 같지만, 상태 $n$개인 NFA를 등가 DFA로 변환하려면 최악의 경우 상태 수가 $2^n$개까지 지수적으로 늘어난다(`176–177쪽`).
- **푸시다운 오토마타**: 비결정적 버전(NPDA)이 결정적 버전(DPDA)보다 엄밀히 강력하다(`177–178쪽`).
- **선형 유계 오토마타**: **"비결정적 선형 유계 오토마타가 결정적인 것보다 더 강력한지 판별하는 것은 오랫동안 풀리지 않은 문제이다. 아무도 모른다(It has been a problem of long standing to decide whether nondeterministic linear bounded automata are more powerful than deterministic ones. No one knows.)"**라고 명시한다(`178쪽`).
- **튜링 기계**: 비결정성이 언어 수리 능력(계산 가능성)을 넓히지는 못한다. 다만 전이 선택 대신 입력 옆에 추측 문자열(증명서)을 두는 동치 정의가 비결정적 다항시간 복잡도(`NP`) 정의의 핵심이 된다(`178–179쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1999 | Kitaev가 원서 179쪽의 '추측 문자열(증명서) 검증' 개념을 양자 상태 증명서로 일반화한 복잡도 클래스 `QMA`(Quantum Merlin–Arthur)를 정립하고 국소 해밀토니안 문제의 QMA-완전성을 보였다(2002년 Aharonov–Naveh 서베이 정리). | [Aharonov & Naveh, arXiv:quant-ph/0210077](https://arxiv.org/abs/quant-ph/0210077) | 초록 확인 |
| 2001 | 결정적 푸시다운 오토마타(DPDA)의 동치성 문제가 결정 가능함을 증명했다(1997년 STOC 발표). 비결정적 PDA는 동치성이 결정 불가능하므로, 푸시다운 오토마타에서 비결정성은 언어 수리력뿐 아니라 동치성 판정 가능성까지 가르는 경계임이 확정되었다. | [Sénizergues, Theoretical Computer Science 2001](https://doi.org/10.1016/S0304-3975(00)00285-1) | 2차 출처 |
| 2005 | 무향 그래프 연결성을 결정적 로그공간에서 해결해 `SL = L`을 증명했다(2008년 JACM 게재). 대칭적 비결정성은 로그공간에서 결정성보다 강력하지 않음을 보였다. | [Reingold, JACM 2008](https://doi.org/10.1145/1391289.1391291) | 2차 출처 |
| 2005–2014 | 단방향 NFA→DFA의 지수 상태 폭발(원서 177쪽)을 양방향 오토마타로 확장한 사코다–십서(Sakoda–Sipser, 1978) 문제(2NFA→2DFA 변환의 상태 폭발 여부)와 공간 복잡도(`L vs NL`) 사이의 구조적 연계를 체계화했다. | [Kapoutsis, Two-Way Automata Versus Logarithmic Space (2012–2014)](https://en.wikipedia.org/wiki/Two-way_finite_automaton) | 2차 출처 |
| 2025 | 다중 테이프 튜링 기계의 결정적 시간 $t$ 계산을 $O(\sqrt{t \log t})$ 공간으로 시뮬레이션함을 증명해(STOC 2025), 결정적 시간과 공간 계층의 경계를 크게 좁혔다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779) | 초록 확인 |
| 2026 | OpenAI가 Lean 형식화를 동반한 프리프린트(9월 25일)에서 가변 알파벳 하 $n$-상태 양방향 NFA의 여집합(및 2-방향 결정화)에 $\frac{1}{2}2^{\lfloor(n-4)/127\rfloor}-1$ 이상의 지수적 상태 하한을 주장했다. 같은 주에 `L = RL = BPL` 프리프린트도 공개했다. 모두 동료심사와 검증이 진행 중이다. | [OpenAI, An exponential state lower bound for two-way nondeterministic complementation (2026)](https://github.com/openai/math/tree/main/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026) | 초록 확인 |

## 2026년 12월 현재

원서 178쪽이 직접 지목한 선형 유계 오토마타의 비결정성 문제(`DLBA =? NLBA`, 즉 `DSPACE(n) =? NSPACE(n)`)와 175·179쪽이 가리키는 다항시간 비결정성 문제(`P =? NP`, 41장 참조)는 2026년 12월 현재 모두 미해결이다. 로그공간 비결정성(`L =? NL`) 역시 여전히 풀리지 않았다.

다만 비결정성의 위력을 가르는 주변 경계에서는 중요한 성과가 쌓였다. 대칭 비결정성은 로그공간에서 결정성으로 붕괴(`SL = L`)되었고, 양자 증명서 검증 모델(`QMA`)이 이론 컴퓨터 과학의 핵심 축으로 자리 잡았다. 또한 1978년 이래 미해결이던 양방향 유한 오토마타의 비결정성 상태 폭발(사코다–십서 문제)에 대해서는 2026년 9월 가변 알파벳 하 지수 하한을 주장하는 프리프린트가 공개되어 학계 검증을 받고 있다.
