# 54장. NP-완전 문제들 (NP-Complete Problems)

- 원서: 54장, 357–362쪽 (1993년판)
- 상태: 기록 경신, 검증 중
- 한 줄 요약: NP-완전 문제의 다항시간 해법은 여전히 없다. 정점 덮개와 외판원 문제를 얼마나 가깝게 근사할 수 있는지는 훨씬 정밀하게 밝혀졌다.

## 원서의 말

원서는 NP-완전으로 알려진 문제가 2,000개를 넘고 목록이 계속 늘고 있다고 전한다. SAT를 정점 덮개(Vertex Cover, VC)로 바꾸는 과정을 대표 사례로 증명하고 외판원 문제(TSP) 등을 함께 거론한다(`357–360쪽`).

이어 어떤 NP-완전 문제에서도 다항시간 알고리즘을 찾은 사람은 없다고 말한다. 그래서 "컴퓨터 과학자들은 다항 시간에 실행되는 근사 알고리즘 탐색으로 점점 더 눈을 돌리고 있다(computer scientists have been driven increasingly to searching for approximate algorithms that run in polynomial time)"라고 적는다(`361쪽`). 연습문제 3에서는 VC와 달리 다항시간에 풀리는 문제로 그래프 매칭(GM)을 들고, $O(n^{2.5})$ 시간 알고리즘이 알려져 있다고 적는다(`361–362쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1996 | Arora가 평면 위의 거리를 쓰는 TSP에서는 최적값에 원하는 만큼 가까운 답을 다항 시간에 구할 수 있음을 보였다(정식판 1998년). | [Arora, JACM 1998](https://doi.org/10.1145/290179.290180) | 초록 확인 |
| 1997 | Håstad가 여러 문제에서 근사의 한계를 정확히 찾았다(정식판 2001년). 절마다 변수가 3개인 식에서 되도록 많은 절을 만족시키는 문제는 최적값의 $7/8$보다 나은 비율을 보장하기가 NP-난해(NP의 모든 문제만큼 어려움)다. | [Håstad, JACM 2001](https://doi.org/10.1145/502090.502098) | 2차 출처 |
| 2002–2003 | Khot이 근사의 한계를 설명하는 유일 게임 추측(UGC)을 내놓았다. Khot과 Regev는 이 추측이 참이면 VC를 2보다 작은 고정된 배수로 근사하는 일이 그 배수가 무엇이든 NP-난해임을 보였다(정식판 2008년). 2배 이내의 근사는 쉽게 얻을 수 있다. | [Khot, STOC 2002](https://doi.org/10.1145/509907.510017), [Khot & Regev, JCSS 2008](https://cs.nyu.edu/~khot/papers/vc_hard.pdf) | 2차 출처 |
| 2002 | Dinur와 Safra가 UGC를 가정하지 않고도 VC를 $1.3606$배 이내로 근사하는 것이 NP-난해임을 증명했다(2005년 게재). | [Dinur & Safra, Annals of Mathematics 2005](https://annals.math.princeton.edu/2005/162-1/p08) | 초록 확인 |
| 2004 | Mucha와 Sankowski가 일반 그래프의 최대 매칭을 행렬 곱셈 시간 $O(n^\omega)$에 구하는 무작위 알고리즘을 발표했다. $\omega < 2.38$이므로 원서 362쪽의 $O(n^{2.5})$보다 빠르다. | [Mucha & Sankowski, FOCS 2004](https://web.eecs.umich.edu/~pettie/matching/Mucha-Sankowski-maximum-matching-matrix-multiplication.pdf) | 초록 확인 |
| 2006 | Applegate 등이 Concorde 프로그램으로 85,900개 지점 TSP의 최적해(길이 142,382,641)를 확정했다. 벨 연구소의 칩 설계에서 나온 문제다. | [Waterloo TSP, pla85900](https://www.math.uwaterloo.ca/tsp/pla85900/) | 원문 확인 |
| 2015–2026 | Babai가 두 그래프가 같은 모양인지 판별하는 그래프 동형 문제를 다항 시간보다 조금 긴 준다항시간 $\exp((\log n)^{O(1)})$에 푸는 알고리즘을 발표했다. 2017년 1월에 오류가 발견되어 며칠 뒤 고쳤다. 2026년 11월에는 Hajiaghayi와 JafariRaviz가 이를 $n^{O(\log n)}$ 시간으로 줄였다고 발표했고, 12월 하순에는 Chen과 Li(12월 21일), 그리고 Hajiaghayi와 JafariRaviz(12월 23일)가 각각 결정론적 $n^{o(\log n)} = 2^{o(\log^2 n)}$ 시간 알고리즘을 내놓았다(모두 심사 전, 검증 중). 이 문제는 다항 시간에 풀리는지도, NP-완전인지도 알려지지 않았다. | [Babai, arXiv:1512.03547](https://arxiv.org/abs/1512.03547), [2017년 수정 안내](https://people.cs.uchicago.edu/~laci/update.html), [Hajiaghayi & JafariRaviz, arXiv:2611.01399](https://arxiv.org/abs/2611.01399), [Chen & Li, arXiv:2612.35979](https://arxiv.org/abs/2612.35979), [Hajiaghayi & JafariRaviz, arXiv:2612.39483](https://arxiv.org/abs/2612.39483) | 초록 확인 |
| 2017–2026 | 가는 길과 오는 길의 거리가 다를 수 있는 TSP에서 Svensson 등이 처음으로 상수 배 근사를 얻었다. Traub과 Vygen은 이를 $22+\varepsilon$배로 줄였다. 2026년에는 Vygen이 15배 미만을, Hajiaghayi와 Yun이 약 12.26배를 얻었다고 발표했다(둘 다 심사 전). | [Svensson et al., arXiv:1708.04215](https://arxiv.org/abs/1708.04215), [Traub & Vygen, arXiv:1912.00670](https://arxiv.org/abs/1912.00670), [Vygen, arXiv:2603.14334](https://arxiv.org/abs/2603.14334), [Hajiaghayi & Yun, arXiv:2611.18498](https://arxiv.org/abs/2611.18498) | 초록 확인 |
| 2018 | Khot, Minzer, Safra가 여러 해에 걸친 공동 연구 끝에 UGC보다 약한 2-to-2 게임 추측의 증명을 마쳤다. 그 결과 VC를 근사하기가 NP-난해라고 증명된 배수가 $\sqrt{2}$(약 1.414)까지 올라갔다. | [Khot, Minzer & Safra, Annals of Mathematics 2023](https://annals.math.princeton.edu/2023/198-1/p01), [2017년 논문의 정식판](https://theoryofcomputing.org/articles/v021a010) | 초록 확인 |
| 2020–2026 | Karlin, Klein, Oveis Gharan이 두 방향의 거리가 같고 삼각 부등식을 지키는 TSP에서 $3/2-\varepsilon$배 근사를 얻었다($\varepsilon > 10^{-36}$). 1976년 Christofides의 $3/2$배를 처음으로 개선했다. 2026년에는 Song이 $\varepsilon$을 약 $2.78 \times 10^{-18}$까지 키웠다고 발표했다(심사 전). | [Karlin, Klein & Oveis Gharan, arXiv:2007.01409](https://arxiv.org/abs/2007.01409), [Song, arXiv:2609.34600](https://arxiv.org/abs/2609.34600) | 초록 확인 |
| 2022 | Chen 등이 최대 유량 문제를 간선 수에 거의 비례하는 $m^{1+o(1)}$ 시간에 풀었다. 이분 그래프의 매칭은 최대 유량 문제로 바꿀 수 있어 같은 시간에 풀린다. 같은 해 Harris와 Narayanaswamy는 크기 $k$인 VC를 찾는 시간을 $O^*(1.25284^k)$로 줄였다(STACS 2024). | [Chen et al., arXiv:2203.00671](https://arxiv.org/abs/2203.00671), [Harris & Narayanaswamy, arXiv:2205.08022](https://arxiv.org/abs/2205.08022) | 초록 확인 |
| 2026 | 10월에 OpenAI가 유일 게임 추측을 증명했다고 발표했다(논문 날짜는 9월 23일). 관련 논문은 VC를 2보다 작은 고정된 배수로 근사하는 것이 추측 없이도 NP-난해라고 주장한다. 일반 그래프의 최대 매칭을 $(n+m)^{1+o(1)}$ 시간에 구하는 무작위 알고리즘도 함께 공개했다. 모두 동료심사 전이며 검증 중이다. | [OpenAI, Vertex Cover](https://github.com/openai/math/tree/main/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026), [유일 게임의 Lean 범위](https://github.com/openai/math/blob/main/lean/docs/102.md), [OpenAI, Matching](https://github.com/openai/math/tree/main/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026) | 초록 확인 |
| 2026 | 10월에 Fei, Minzer, Wang이 3-채색의 근사도 어렵다는 결과를 발표했다. 세 가지 색으로 칠할 수 있는 그래프라도 색을 $k$가지까지 써서 칠하는 방법을 찾기는 NP-난해하다는 내용이다. $k$를 얼마로 고정하든 마찬가지다. 심사 전이며 검증 중이다. | [Fei, Minzer & Wang, arXiv:2610.12378](https://arxiv.org/abs/2610.12378) | 초록 확인 |

## 2026년 12월 현재

어떤 NP-완전 문제에도 다항시간 해법은 알려져 있지 않다. 그런 해법이 있는지는 [41장](41_np_completeness.md)의 `P =? NP`와 같은 문제다. 소수 판별은 2002년에 다항시간 문제로 밝혀졌다([50장](50_detecting_primes.md) 참조).

원서 361쪽이 주목한 근사 쪽에서는 많은 것이 밝혀졌다. VC는 2배 이내로 근사할 수 있고, $\sqrt{2}$보다 가까운 근사는 NP-난해다. 2026년 OpenAI의 주장이 맞으면 2배보다 나은 고정된 배수도 얻기 어렵다. 유일 게임 추측과 VC 결과에는 Lean 증명이 있다. 유일 게임 증명은 추측을 내놓은 Khot을 비롯해 Håstad, Minzer, Moshkovitz가 [자세히 살펴보았다](https://scottaaronson.blog/?p=10232). Moshkovitz는 11월에 이 증명의 [해설 논문](https://eccc.weizmann.ac.il/report/2026/353/)도 냈다. 매칭 결과에서는 공개된 Lean 증명을 찾지 못했다.
