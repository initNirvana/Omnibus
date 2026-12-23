# 7장. 촘스키 위계 (The Chomsky Hierarchy)

- 원서: 7장, 42–48쪽 (1993년판)
- 상태: 미해결
- 한 줄 요약: 결정적 선형 유계 오토마타와 비결정적 선형 유계 오토마타의 능력은 같을까? 원서가 아무도 모른다고 한 이 문제는 지금도 미해결이다.

## 원서의 말

원서는 수많은 계산 모델이 결국 유한 오토마타, 푸시다운 오토마타, 선형 유계 오토마타(LBA), 튜링 기계라는 네 모델 중 하나와 동치가 되는 경향이 있다고 정리한다(`42–43쪽`). 푸시다운 오토마타는 결정적 모델(DPDA)과 비결정적 모델(NPDA)로 나누고, 각각 결정적 문맥 자유 언어와 문맥 자유 언어를 받아들인다고 설명한다(`46쪽`).

튜링 기계에서는 비결정적 기계와 동치인 결정적 기계를 만들 수 있다. 그러나 원서는 선형 유계 오토마타를 두고 "안타깝게도 결정적 선형 유계 오토마타가 비결정적 선형 유계 오토마타와 동치인지 아무도 모른다(Unfortunately, no one knows whether deterministic linear bounded automata are equivalent to nondeterministic ones)"라고 적는다(`47쪽`). 복잡도 이론에서는 이 질문을 `DSPACE(n) =? NSPACE(n)`으로 쓰고 첫째 LBA 문제라고 부른다. 입력 길이에 비례하는 공간만 쓸 때 비결정성이 도움이 되느냐고 묻는 문제다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | Sénizergues가 결정적 푸시다운 오토마타(원서 46쪽) 두 개가 같은 언어를 받아들이는지 판정할 수 있음을 증명했다(ICALP 1997, 정식판 2001년, 2002년 괴델상). 일반 문맥 자유 언어에서는 판정할 수 없는 문제다. | [Sénizergues, ICALP 1997](https://bibtex.github.io/ICALP-1997-Senizergues.html), [정식판, Theoretical Computer Science 2001](https://doi.org/10.1016/S0304-3975%2800%2900285-1) | 초록 확인 |
| 1997 | Kondacs와 Watrous가 양자 유한 오토마타의 능력을 분석했다. 한 방향 모델은 정규 언어의 일부만 받아들이지만, 양방향 모델은 정규 언어가 아닌 $\{a^n b^n\}$도 받아들인다. 원서의 네 단계에 들어맞지 않는 모델이다. | [Kondacs & Watrous, FOCS 1997](https://doi.org/10.1109/SFCS.1997.646094), [Brodsky & Pippenger, arXiv:quant-ph/9903014](https://arxiv.org/abs/quant-ph/9903014) | 초록 확인 |
| 2005 | Reingold가 무향 그래프에서 두 점이 이어지는지 알아내는 문제를 로그 크기의 공간만 쓰는 결정적 알고리즘으로 풀어 `SL = L`을 증명했다(2008년 JACM 게재). 이로써 로그공간에서는 대칭적인 비결정성을 없앨 수 있음이 밝혀졌다. | [Reingold, JACM 2008](https://doi.org/10.1145/1391289.1391291) | 초록 확인 |
| 2023 | Cook과 Mertz가 트리 평가 문제(Tree Evaluation)를 $O(\log n \cdot \log\log n)$ 공간으로 푸는 알고리즘을 발표했다(STOC 2024). 이미 쓰고 있는 공간을 다시 활용하는 기법으로, 2025년 결과의 바탕이 되었다. | [Cook & Mertz, ECCC TR23-174](https://eccc.weizmann.ac.il/report/2023/174/) | 2차 출처 |
| 2025 | Williams가 여러 테이프를 쓰는 튜링 기계가 시간 $t$ 동안 하는 계산을 $O(\sqrt{t \log t})$ 공간으로 흉내 낼 수 있음을 증명했다(STOC 2025, 2026년 JACM 게재). 종전 기록은 1975년의 $O(t/\log t)$였다. $O(n)$ 공간(LBA 수준)으로 풀리지만 $n^{2-\varepsilon}$ 시간에는 풀 수 없는 문제가 있다는 결과도 따라 나온다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779), [JACM 2026](https://doi.org/10.1145/3798104) | 초록 확인 |
| 2026 | OpenAI가 두 가지 결과를 공개했다(논문 날짜는 9월). 하나는 로그공간에서 무작위성이 도움이 되지 않는다는 `L = RL = BPL`이다. 다른 하나는 테이프가 하나인 튜링 기계가 시간 $T$ 동안 하는 계산을 $T^{2/5}$에 로그 거듭제곱을 곱한 공간으로 흉내 내는 방법이다. 둘 다 Lean 증명이 있으나 동료심사 전이며 검증 중이다. | [OpenAI, L = RL = BPL](https://github.com/openai/math/tree/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026)([Lean 범위](https://github.com/openai/math/blob/main/lean/docs/103.md)), [OpenAI, One-Tape Time](https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026)([Lean 범위](https://github.com/openai/math/blob/main/lean/docs/137.md)) | 초록 확인 |

## 2026년 12월 현재

원서 47쪽의 질문에는 아직 인정된 답이 없다. 풀었다고 주장하는 [심사 전 논문](https://arxiv.org/abs/2110.05942)이 있지만 검증되었다는 자료는 찾지 못했다.

함께 제기된 둘째 LBA 문제는 원서보다 앞선 1987년에 풀렸다. 비결정적 선형 유계 오토마타가 받아들이는 언어는 여집합을 취해도 같은 부류에 남는다([Immerman, SIAM J. Comput. 1988](https://people.cs.umass.edu/~immerman/pub/space.pdf)).

원서가 나온 뒤에는 결정적 푸시다운 오토마타의 동치성을 판정할 수 있다는 사실이 밝혀졌다. 시간과 공간의 관계를 다룬 결과도 2025년에 50년 만에 크게 나아졌다. 하지만 어느 것도 첫째 LBA 문제의 답은 아니다.
