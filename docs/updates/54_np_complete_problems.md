# 54장. NP-완전 문제들 (NP-Complete Problems)

- 원서: 54장, 357–362쪽 (1993년판)
- 상태: `기록 경신, 검증 중`
- 한 줄 요약: 원서가 다룬 정점 덮개(VC)·TSP·그래프 매칭(GM) 모두 근사비·근사 불가능성·시간 복잡도 기록이 크게 경신되었고, 2026년 9월에는 VC 2-근사 불가능성과 일반 그래프 근선형 매칭 프리프린트가 공개되어 검증 중이다.

## 원서의 말

원서는 **"현재 2,000개 이상의 문제가 NP-완전으로 알려져 있으며 목록은 계속 늘어나고 있다"**고 전하고, SAT에서 정점 덮개(Vertex Cover, VC)로의 다항시간 환원을 대표 사례로 증명하며 외판원 문제(TSP) 등을 함께 거론한다(`357–360쪽`).

이어 **"아무도 어떤 NP-완전 문제에 대해서도 다항시간 알고리즘을 찾지 못했다"**고 못 박으면서, **"NP-난해 문제를 다항 시간에 풀 필요에 직면하여, 컴퓨터 과학자들은 다항 시간에 실행되는 근사 알고리즘 탐색으로 점점 더 눈을 돌리고 있다(computer scientists have been driven increasingly to searching for approximate algorithms that run in polynomial time)"**고 당시 연구 방향을 짚는다(`361쪽`). 또한 연습문제 3에서는 NP-완전 문제(VC)와 대비되는 다항시간 가해 문제로 **그래프 매칭(GM)**을 들며, 당시 **$O(n^{2.5})$** 시간 알고리즘이 알려져 있다고 기술한다(`361–362쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1996 | Sanjeev Arora가 유클리드 평면 **TSP**에 대한 다항시간 근사 스키마(PTAS)를 발견했다(FOCS 1996 / JACM 1998; Joseph Mitchell과 함께 2010년 괴델상). | [Arora, JACM 1998](https://doi.org/10.1145/290179.290180) | 2차 출처 |
| 2001–2003 | Johan Håstad가 PCP 정리를 이용해 최적 근사 불가능성(Max-3SAT $7/8+\varepsilon$ 등)을 확립했고(STOC 1997 / JACM 2001), Subhash Khot이 **유일 게임 추측(UGC)**을 제안했다(STOC 2002). 이어 Khot과 Regev는 UGC 하에서 **정점 덮개(VC)**는 고전적 2-근사보다 나은 $2-\varepsilon$ 근사가 불가능함을 증명했다(CCC 2003 / JCSS 2008). | [Håstad, JACM 2001](https://doi.org/10.1145/502090.502098), [Khot, STOC 2002](https://doi.org/10.1145/509907.510017), [Khot & Regev, JCSS 2008](https://doi.org/10.1016/j.jcss.2007.06.019) | 2차 출처 |
| 2004 | Marcin Mucha와 Piotr Sankowski가 일반 그래프 **최대 매칭(GM)**을 행렬 곱셈 시간 $O(n^\omega)$에 구하는 무작위 알고리즘을 발표해(FOCS 2004), 밀집 그래프에서 원서 362쪽의 $O(n^{2.5})$ 기록을 돌파했다. | [Mucha & Sankowski, FOCS 2004](https://doi.org/10.1109/FOCS.2004.40) | 2차 출처 |
| 2005 | Irit Dinur와 Samuel Safra가 UGC 가정 없이 `P ≠ NP`만으로 **정점 덮개(VC)**의 $1.3606$ 미만 근사 불가능성을 증명했다. | [Dinur & Safra, Annals of Mathematics 2005](https://annals.math.princeton.edu/2005/162-1/p08) | 초록 확인 |
| 2006 | Applegate, Bixby, Chvátal, Cook이 **Concorde** 솔버로 벨 연구소 VLSI 기반 **85,900도시 TSP** 인스턴스(`pla85900`)의 정밀 최적해(최단 경로 길이 142,382,641)를 증명했다. | [Waterloo TSP, pla85900](https://www.math.uwaterloo.ca/tsp/pla85900/) | 원문 확인 |
| 2015 | László Babai가 NP-완전 문제 나무 바깥 경계에서 NP-중간 후보로 꼽히던 **그래프 동형(GI)** 문제를 준다항시간($\exp((\log n)^{O(1)})$)에 푸는 알고리즘을 발표했다(STOC 2016). | [Babai, arXiv:1512.03547](https://arxiv.org/abs/1512.03547) | 초록 확인 |
| 2017–2018 | Khot, Minzer, Safra가 2-to-2 Games 정리를 증명해 `P ≠ NP` 하 **정점 덮개(VC)** 근사 불가능성 하한을 $\sqrt{2}-\varepsilon \approx 1.4142$로 끌어올렸다(STOC 2017 / FOCS 2018). | [Khot, Minzer & Safra, STOC 2017](https://doi.org/10.1145/3055399.3055432) | 2차 출처 |
| 2018–2019 | Svensson, Tarnawski, Végh가 비대칭 TSP(ATSP) 최초 상수비 근사 알고리즘을 발표했고(STOC 2018), Traub과 Vygen이 근사비를 $22+\varepsilon$으로 개선했다(STOC 2020). | [Svensson et al., arXiv:1708.04215](https://arxiv.org/abs/1708.04215), [Traub & Vygen, arXiv:1912.00670](https://arxiv.org/abs/1912.00670) | 초록 확인 |
| 2020 | Karlin, Klein, Oveis Gharan이 대칭 메트릭 **TSP**에서 1976년 Christofides의 $3/2$ 근사비 장벽을 44년 만에 돌파하는 무작위 $3/2 - \varepsilon$ ($\varepsilon > 10^{-36}$) 알고리즘을 발표했다(STOC 2021). | [Karlin, Klein & Oveis Gharan, arXiv:2007.01409](https://arxiv.org/abs/2007.01409) | 초록 확인 |
| 2022 | Chen·Kyng·Liu·Peng·Probst Gutenberg·Sachdeva가 최대 유량과 이분 그래프 매칭을 근선형 시간 $O(m^{1+o(1)})$에 해결했다(FOCS 2022). 같은 해 Harris와 Narayanaswamy는 매개변수 **정점 덮개(VC)** 정밀 알고리즘(FPT)을 $O^*(1.25284^k)$로 개선했다(SODA 2024). | [Chen et al., arXiv:2203.00671](https://arxiv.org/abs/2203.00671), [Harris & Narayanaswamy, arXiv:2205.08022](https://arxiv.org/abs/2205.08022) | 초록 확인 |
| 2026 | OpenAI가 UGC 없이 `P ≠ NP`만으로 **정점 덮개(VC)**의 $2-\varepsilon$ 근사 불가능성을 주장하는 프리프린트(및 `The Unique Games Theorem`, 9월 23일)와, 일반 그래프 **최대 매칭(GM)**을 근선형 시간 $(n+m)^{1+o(1)}$에 구하는 무작위 알고리즘 프리프린트(9월 24일)를 공개했다. 동료심사와 학계 검증이 진행 중이다. | [OpenAI, Factor-Two Hardness for Vertex Cover (2026)](https://github.com/openai/math/tree/main/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026), [OpenAI, Almost-Linear-Time Maximum-Cardinality Matching (2026)](https://github.com/openai/math/tree/main/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026) | 초록 확인 |

## 2026년 12월 현재

원서 357쪽이 언급한 "2,000개 이상"의 NP-완전 문제 목록은 단백질 접기, 퍼즐·비디오 게임, 조합 최적화 전반을 포괄하며 계속 확장되었고, 어떤 NP-완전 문제에도 다항시간 해법이 없다는 사실은 변하지 않았다. 동시에 NP-완전 나무의 바깥 경계에서는 소수 판별(2002년 AKS, `P` 확정)과 그래프 동형(2015년 Babai, 준다항시간)의 지위가 크게 이동했다.

원서 361쪽이 주목한 근사 알고리즘 분야는 PCP 정리와 근사 불가능성 이론의 발전으로 양쪽 한계가 정밀하게 좁혀졌다. 본문의 주인공인 정점 덮개(VC)는 `P ≠ NP` 하 근사 불가능성이 $1.3606 \to \sqrt{2}-\varepsilon$로 올라갔고 2026년 9월에는 $2-\varepsilon$ 최적 하한 프리프린트가 검증 중이며, TSP는 유클리드 PTAS·비대칭 상수비 근사·메트릭 $3/2-\varepsilon$ 돌파와 85,900도시 정밀 해법이 달성되었다. 원서 362쪽의 그래프 매칭(GM) $O(n^{2.5})$ 기록도 $O(n^\omega)$를 거쳐 이분 그래프 근선형 시간(2022년) 및 일반 그래프 근선형 시간 프리프린트(2026년 검증 중)로 크게 단축되었다.
