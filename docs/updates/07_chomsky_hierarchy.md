# 7장. 촘스키 위계 (The Chomsky Hierarchy)

- 원서: 7장, 42–48쪽 (1993년판)
- 상태: `미해결`
- 한 줄 요약: 결정적·비결정적 선형 유계 오토마타의 동치성(`DSPACE(n) =? NSPACE(n)`)은 2026년 12월 현재도 미해결이지만, DPDA 동치성 결정 가능성과 시간-공간 시뮬레이션 등 주변 경계에서 큰 진전이 있었다.

## 원서의 말

원서는 수많은 계산 모델이 결국 유한 오토마타, 푸시다운 오토마타, 선형 유계 오토마타(LBA), 튜링 기계라는 4개 주요 모델 중 하나와 동치인 경향이 있다고 정리한다(`42–43쪽`). 푸시다운 오토마타에서는 결정적 모델(DPDA)과 비결정적 모델(NPDA)을 나누어 각각 결정적 문맥 자유 언어와 문맥 자유 언어를 수리한다고 설명한다(`46쪽`).

이어 튜링 기계에서는 비결정적 모델과 동치인 결정적 기계를 구성할 수 있다고 설명한 뒤, 선형 유계 오토마타에 대해서는 **"안타깝게도 결정적 선형 유계 오토마타가 비결정적 선형 유계 오토마타와 동치인지 아무도 모른다(Unfortunately, no one knows whether deterministic linear bounded automata are equivalent to nondeterministic ones)"**라고 미해결 문제를 명시한다(`47쪽`). 이는 계산 복잡도 이론에서 `DSPACE(n) =? NSPACE(n)`(제2 LBA 문제)로 정식화되는 질문이다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | 양자 유한 오토마타(QFA)의 계산 능력을 규명했다. 단방향 QFA는 정규 언어의 진부분집합만 수리하는 반면, 양방향 QFA는 비정규 언어 $\{a^n b^n\}$을 수리해 고전 4단계 위계 밖의 계산 특성을 보였다. | [Kondacs & Watrous, FOCS 1997](https://doi.org/10.1109/SFCS.1997.646094) | 2차 출처 |
| 2001 | 원서 46쪽에서 구분한 결정적 푸시다운 오토마타(DPDA)의 언어 동치성 문제(`L(A) = L(B)`)가 결정 가능함을 증명했다(1997년 STOC 발표, 2002년 괴델상). 일반 문맥 자유 언어에서는 결정 불가능한 문제가 결정적 문맥 자유 언어에서는 풀린다. | [Sénizergues, Theoretical Computer Science 2001](https://doi.org/10.1016/S0304-3975(00)00285-1) | 2차 출처 |
| 2005 | 무향 그래프 연결성을 결정적 로그공간 `L`에서 해결해 `SL = L`을 증명했다(2008년 JACM 게재). 선형 공간의 하위 단계인 로그공간에서 대칭 비결정성이 결정성으로 붕괴됨을 보였다. | [Reingold, JACM 2008](https://doi.org/10.1145/1391289.1391291) | 2차 출처 |
| 2024 | 트리 평가 문제(Tree Evaluation)를 $O(\log n \cdot \log\log n)$ 공간으로 푸는 알고리즘을 발표해(STOC 2024), 공간 재사용(촉매 계산) 기반 공간 복잡도 상한 기법의 돌파구를 열었다. | [Cook & Mertz, STOC 2024 / ECCC TR23-174](https://eccc.weizmann.ac.il/report/2023/174/) | 2차 출처 |
| 2025 | 다중 테이프 튜링 기계의 시간 $t$ 계산을 $O(\sqrt{t \log t})$ 공간으로 시뮬레이션함을 증명했다(STOC 2025). 1975년 Hopcroft–Paul–Valiant의 $O(t/\log t)$를 50년 만에 대폭 개선했으며, $O(n)$ 공간(LBA 수준)에서 풀리지만 $n^{2-\varepsilon}$ 시간 이상을 요구하는 명시적 문제의 존재를 보였다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779) | 초록 확인 |
| 2026 | OpenAI가 로그공간 완전 탈무작위화(`L = RL = BPL`)와 1-테이프 튜링 기계 시간 $t$의 $O(t^{2/5})$ 공간 시뮬레이션 프리프린트를 공개했다(9월). 동료심사와 학계 검증이 진행 중이다. | [OpenAI, Exact Derandomization of Logarithmic Space (2026)](https://github.com/openai/math/tree/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026), [OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space (2026)](https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026) | 초록 확인 |

## 2026년 12월 현재

원서 47쪽이 제기한 핵심 미해결 문제인 결정적·비결정적 선형 유계 오토마타의 동치성(`DSPACE(n) =? NSPACE(n)`)은 2026년 12월 현재까지 학계에서 검증·합의된 해답이 없는 미해결 상태다. arXiv 등에 해법을 주장하는 미심사 프리프린트가 간헐적으로 올라왔으나 동료심사를 통과하지 못했다.

반면 촘스키 위계 주변의 결정 가능성과 공간 복잡도 지형은 1993년 이후 크게 정밀해졌다. 결정적 문맥 자유 언어의 동치성 결정 가능성이 증명되었고, 양자 오토마타가 고전 4대 모델의 경계와 다른 수리 능력을 보인다는 사실이 정립되었다. 또한 2024–2025년 Cook–Mertz와 Ryan Williams의 결과로 시간과 공간 사이의 시뮬레이션 관계가 50년 만에 크게 좁혀졌다.
