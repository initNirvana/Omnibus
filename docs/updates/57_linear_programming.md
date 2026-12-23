# 57장. 선형 계획법 (Linear Programming)

- 원서: 57장, 374–381쪽 (1993년판)
- 상태: `진전, 검증 중`
- 한 줄 요약: 심플렉스의 실용적 고속성은 평활 분석으로 해명되었고 내부점법은 행렬 곱셈 시간까지 내려왔으며, 2026년 11월에는 다항 허쉬 추측 반증과 강다항시간 LP 해법(스메일 9번째 문제) 프리프린트가 공개되어 검증 중이다.

## 원서의 말

원서는 George B. Dantzig(원서는 "Danzig"으로 오기, 1947년 발견·1951년 출판)의 심플렉스 방법이 가장 잘 알려진 선형 계획법(LP) 알고리즘이라고 소개한다(`374, 378쪽`). 이어 심플렉스 방법의 최악 성능에 대해, **"매우 일어나기 어렵지만 실제로는 매우 나쁠 수 있다: 어떤 경우 필요한 피벗 횟수가 변수 수에 대해 지수적이다(its worst-case performance, though very unlikely, can be very bad indeed: In some cases the number of pivots needed is exponential in the number of variables!)"**라고 적는다(`380쪽`).

또한 선형 계획법이 계산 불가능한지 의심하던 시기에 아르메니아 수학자 L. G. Khachiyan(원서 표기 "Kachian", 1979)이 항상 다항 단계에 실행되는 타원체법(ellipsoid algorithm)을 발견했다고 설명한다(`380쪽`). 1984년 Karmarkar의 내부점법(interior-point method)은 1993년판 원서에도 언급되지 않았다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | Stephen Smale이 21세기 18대 수학 난제 중 **스메일의 9번째 문제**로, 입력 수치의 비트 길이에 의존하지 않고 변수 수와 제약 수만의 다항 단계로 LP를 푸는 **강다항시간(strongly polynomial-time)** 알고리즘 존재 여부를 제기했다. | [Smale, Mathematical Intelligencer 1998](https://doi.org/10.1007/BF03025291) | 2차 출처 |
| 2001 | Daniel Spielman과 Shang-Hua Teng이 **평활 분석(Smoothed Analysis)**을 도입해(STOC 2001 / JACM 2004, 2008년 괴델상), 최악 입력에 미세한 무작위 섭동을 가하면 심플렉스 방법(shadow-vertex 규칙)이 다항 시간에 종료함을 증명했다. 원서 380쪽의 "최악은 지수적이나 실제로는 극히 드물다"에 대한 이론적 해명이다. | [Spielman & Teng, arXiv:cs/0111050](https://arxiv.org/abs/cs/0111050) | 초록 확인 |
| 2010 | Francisco Santos가 1957년 이래 심플렉스 최단 경로 길이의 선형 상한으로 여겨진 **허쉬 추측(Hirsch Conjecture)**을 43차원 86개 면 다면체 반례로 반증했다(2012년 *Annals of Mathematics* 게재). | [Santos, arXiv:1006.2814](https://arxiv.org/abs/1006.2814), [Annals of Mathematics 2012](https://annals.math.princeton.edu/2012/176-1/p07) | 초록 확인 |
| 2017 | Allamigeon, Benchimol, Gaubert, Joswig가 열대 기하학을 이용해 표준 원시-쌍대 로그-배리어 **내부점법**이 최악 $\Omega(2^r)$회 반복을 요구해 강다항시간이 될 수 없음을 증명했다(2018년 SIAGA). 같은 해 Dadush와 Huiberts는 심플렉스 평활 분석을 대폭 단순화·개선했다(STOC 2018 / JACM 2020). | [Allamigeon et al., arXiv:1708.01544](https://arxiv.org/abs/1708.01544), [Dadush & Huiberts, arXiv:1711.05667](https://arxiv.org/abs/1711.05667) | 초록 확인 |
| 2018–2019 | Cohen, Lee, Song이 확률적 중심 경로 내부점법으로 $n$변수 일반 LP를 현재 **행렬 곱셈 시간** $O^*((n^\omega + n^{2.5-\alpha/2} + n^{2+1/6})\log(n/\delta))$에 푸는 알고리즘을 발표했고(STOC 2019 / JACM 2021), Jan van den Brand가 이를 결정적 알고리즘으로 개선했다(SODA 2020). | [Cohen, Lee & Song, arXiv:1810.07896](https://arxiv.org/abs/1810.07896), [van den Brand, arXiv:1910.11957](https://arxiv.org/abs/1910.11957) | 초록 확인 |
| 2021 | Applegate 등(Google Research)이 행렬 분해 없이 행렬-벡터 곱만 사용하는 1차 방법 **PDLP**(Primal-Dual Hybrid Gradient)를 발표했다(NeurIPS 2021). 이후 GPU 구현과 결합해 기존 심플렉스·내부점법의 메모리 한계를 넘는 초대규모 LP 실용 풀이로 확산되었다. | [Applegate et al., arXiv:2106.04756](https://arxiv.org/abs/2106.04756) | 초록 확인 |
| 2026 | 11월 24일 OpenAI가 Lean 형식화를 동반한 두 편의 프리프린트를 공개했다. 하나는 단순 유리수 다면체의 그래프 지름이 면 수 $n$의 임의 다항식보다 빠르게 증가함을 보여 **다항 허쉬 추측 반증**(어떤 심플렉스 피벗 규칙도 최악 다항 단계를 보장할 수 없음)을 주장했고, 다른 하나는 실수 계수 LP를 결정적 **강다항시간**에 풀어 **스메일의 9번째 문제 해결**(유리수 RAM 모델 부분 Lean 형식화 포함)을 주장했다. 동료심사와 학계 검증이 진행 중이다. | [OpenAI, Strongly polynomial linear programming (2026)](https://github.com/openai/math/tree/main/preprints/Strongly-polynomial-linear-programming-November-24-2026), [OpenAI, Superpolynomial graph diameter of simple polytopes (2026)](https://github.com/openai/math/tree/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026) | 초록 확인 |

## 2026년 12월 현재

원서가 심플렉스의 최악 지수성과 하치얀 타원체법의 다항시간성만 다루던 1993년과 달리, 지난 30여 년간 선형 계획법의 이론과 실무는 크게 발전했다. 평활 분석은 심플렉스 방법이 실전에서 빠른 이유를 이론적으로 설명했고, 내부점법의 이론 시간 복잡도는 현재 행렬 곱셈 시간 수준까지 내려왔다. 실용 현장에서도 수정 심플렉스·내부점법에 더해 1차 방법(PDLP)이 초대규모 문제를 담당하고 있다.

한편 선형 계획법 이론의 양대 난제였던 다항 허쉬 추측(심플렉스 피벗 규칙의 다항 시간 존재 여부)과 스메일의 9번째 문제(강다항시간 LP 알고리즘 존재 여부)는 2026년 11월 말 OpenAI가 각각 반증과 해법 프리프린트(및 부분 Lean 형식화)를 공개하면서 중대한 분기점을 맞았다. 2026년 12월 현재 최적화 학계의 독립 검증과 동료심사가 진행 중이다.
