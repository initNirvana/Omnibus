# 26장. 비결정성 (Nondeterminism)

- 원서: 26장, 174–180쪽 (1993년판)
- 상태: 미해결
- 한 줄 요약: 비결정적 선형 유계 오토마타가 결정적인 것보다 강력한지, P와 NP가 같은지는 2026년 12월에도 모두 미해결이다.

## 원서의 말

원서는 비결정적 오토마타가 현실에 존재하지는 않지만 이론에서는 매우 쓸모 있고, 컴퓨터 과학의 가장 심오한 미해결 문제 중 하나로 이어진다고 밝힌다(`174–175쪽`). 이어 촘스키 위계의 네 모델에서 비결정성이 어떤 차이를 만드는지 비교한다.

- **유한 오토마타**: 비결정적 모델(NFA)과 결정적 모델(DFA)이 받아들이는 언어는 같다. 그러나 상태가 $n$개인 NFA를 DFA로 바꾸면 최악의 경우 상태가 $2^n$개까지 늘어난다(`176–177쪽`).
- **푸시다운 오토마타**: 비결정적 모델(NPDA)이 결정적 모델(DPDA)보다 강력하다(`177–178쪽`).
- **선형 유계 오토마타**: "비결정적 선형 유계 오토마타가 결정적인 것보다 더 강력한지 판별하는 것은 오랫동안 풀리지 않은 문제이다. 아무도 모른다(It has been a problem of long standing to decide whether nondeterministic linear bounded automata are more powerful than deterministic ones. No one knows.)"라고 적는다(`178쪽`).
- **튜링 기계**: 비결정성이 있어도 받아들이는 언어는 늘지 않는다. 전이를 고르는 대신 입력 옆에 추측 문자열(증명서)을 두는 동치 정의가 있고, 이 정의가 `NP`로 이어진다(`178–179쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | Sénizergues가 결정적 푸시다운 오토마타 두 개가 같은 언어를 받아들이는지 판정할 수 있음을 증명했다(ICALP 1997, 정식판 2001년). 비결정적 모델에서는 판정할 수 없으므로, 두 모델은 받아들이는 언어뿐 아니라 이 점에서도 갈린다. | [Sénizergues, ICALP 1997](https://bibtex.github.io/ICALP-1997-Senizergues.html), [정식판, Theoretical Computer Science 2001](https://doi.org/10.1016/S0304-3975%2800%2900285-1) | 초록 확인 |
| 1999 | Kitaev가 원서 179쪽의 추측 문자열을 양자 상태로 넓힌 복잡도 클래스 `QMA`를 정의했다. 물리학의 국소 해밀토니안 문제가 QMA-완전임도 보였다(2002년 Aharonov와 Naveh가 정리). | [Aharonov & Naveh, arXiv:quant-ph/0210077](https://arxiv.org/abs/quant-ph/0210077) | 초록 확인 |
| 2005 | Reingold가 무향 그래프에서 두 점이 이어지는지를 결정적 로그공간에서 풀어 `SL = L`을 증명했다(2008년 JACM 게재). 로그공간에서는 대칭적인 비결정성이 결정성보다 강력하지 않다. | [Reingold, JACM 2008](https://doi.org/10.1145/1391289.1391291) | 초록 확인 |
| 2011 | Kapoutsis가 양방향 유한 오토마타의 상태 수와 로그공간 문제를 연결했다. 상태가 $s$개인 비결정적 기계를 길이 $s$ 이하의 입력에서 결정적 기계로 흉내 낸다고 하자. 이때 상태가 $s$의 다항식 개로 충분하다는 것과 `NL ⊆ L/poly`는 서로 필요충분조건이다. | [Kapoutsis, Two-Way Automata Versus Logarithmic Space (정식판 2013)](https://link.springer.com/article/10.1007/s00224-013-9465-0) | 초록 확인 |
| 2025 | Williams가 여러 테이프를 쓰는 결정적 튜링 기계가 시간 $t$에 하는 계산을 $O(\sqrt{t \log t})$ 공간으로 흉내 낼 수 있음을 증명했다(STOC 2025, 2026년 JACM 게재). 비결정성이 아니라 결정적 시간과 공간의 관계를 개선한 결과다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779), [JACM 2026](https://doi.org/10.1145/3798104) | 초록 확인 |
| 2026 | OpenAI가 양방향 유한 오토마타에서 비결정성을 없애는 비용의 하한을 공개했다(논문 날짜는 9월 25일). 상태가 $n$개인 비결정적 기계가 어떤 언어를 받아들인다고 하자. 그 여집합을 받아들이려면 비결정적 기계라도 상태가 $\frac{1}{2}2^{\lfloor(n-4)/127\rfloor}-1$개 이상 필요한 경우가 있다고 한다. 결정적 기계로 바꿀 때도 상태가 지수적으로 늘어난다. 알파벳이 $n$과 함께 커지는 경우의 결과이며, Lean 증명이 있으나 동료심사 전이고 검증 중이다. | [OpenAI, Two-way complementation](https://github.com/openai/math/tree/main/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026), [Lean 범위](https://github.com/openai/math/blob/main/lean/docs/129.md) | 초록 확인 |
| 2026 | OpenAI가 같은 시기에 `L = RL = BPL`이라는 결과도 공개했다. 로그공간에서 무작위성이 결정성보다 강력하지 않다는 주장이다. Lean 증명이 있으나 동료심사 전이며 검증 중이다. | [OpenAI, L = RL = BPL](https://github.com/openai/math/tree/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026) | 초록 확인 |
| 2026 | 11월에 Hoza가 `NL = UL`을 증명했다고 발표했다. NL은 비결정적 기계가 로그공간으로 푸는 문제의 모임이다. UL은 그 기계에 답으로 가는 갈래가 많아야 하나라는 조건을 붙인 모임이다. 이런 조건을 붙여도 풀 수 있는 문제가 줄지 않는다는 뜻이다. 이틀 뒤 다른 개발자들이 AI의 도움으로 이 증명을 Lean으로 옮겨 확인했으나 동료심사 전이며 검증 중이다. | [Hoza, ECCC TR26-323](https://eccc.weizmann.ac.il/report/2026/323/), [cslib-frontier의 Lean 증명](https://github.com/cslib-community/cslib-frontier/pull/7163) | 2차 출처 |

## 2026년 12월 현재

원서 178쪽이 말한 선형 유계 오토마타 문제(`DSPACE(n) =? NSPACE(n)`, [7장](07_chomsky_hierarchy.md) 참조)와 175·179쪽이 가리키는 `P =? NP`([41장](41_np_completeness.md) 참조)는 모두 미해결이다. 로그공간에서 비결정성이 도움이 되는지를 묻는 `L =? NL`도 풀리지 않았다. 2026년의 `NL = UL`이 맞더라도 이 물음의 답은 아니다.

비결정성을 제한한 경우에는 답이 나왔다. 대칭적인 비결정성은 로그공간에서 힘을 더해 주지 않는다(`SL = L`). 원서 177쪽의 지수적 상태 증가가 양방향 오토마타에서도 일어나는지는 Sakoda와 Sipser가 1978년에 물은 문제다. 2026년 OpenAI는 알파벳이 함께 커지는 경우에는 지수적으로 늘어난다는 증명을 내놓았고, 검증이 남아 있다.
