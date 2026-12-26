# 30장. 분할 문제 (The Partition Problem)

- 원서: 30장, 201–206쪽 (1993년판)
- 상태: 검증 중, 진전
- 한 줄 요약: 표를 채우는 원서의 풀이는 훨씬 빨라졌다. 2026년에는 최악의 경우에도 $2^{n/2}$보다 빠르다는 풀이가 나와 검증을 기다린다.

## 원서의 말

원서는 NP-완전 문제를 다항 시간에 정확히 푸는 알고리즘을 찾았다고 믿은 사람이 가끔 있었지만 "지금까지 그런 사람들은 모두 틀린 것으로 드러났다(So far, such people have turned out to be wrong!)"고 적는다(201쪽). 양의 정수 $n$개를 합이 같은 두 묶음으로 나누는 분할 문제가 그런 문제의 예다. 표를 채우는 알고리즘 `PARTITIONFIND`는 $O(n \cdot \mathrm{sum})$ 시간에 이 문제를 푼다(201–204쪽).

수를 2진수로 적은 길이 $s = \sum \log_2 x_i$를 입력 길이로 삼으면 $n \cdot \mathrm{sum}$은 $s$의 어떤 다항식보다도 커질 수 있다. 그래서 이 알고리즘은 다항 시간이 아니라 유사다항 시간(pseudopolynomial time) 알고리즘($O(s^2 x)$)이다. 걸리는 시간이 입력 길이와 가장 큰 수 $x$의 다항식으로 나타난다(204–205쪽). 같은 알고리즘으로 부분집합 합(Subset Sum) 문제도 푼다. 골라서 더한 값이 $B$가 되는 묶음을 찾는 문제다(206쪽).

## 연도별 변화 (1993–2026)

아래에서 $n$은 수의 개수, $t$는 목표 합, $w$는 가장 큰 수다. $\tilde{O}$와 $O^*$는 비교적 작은 인수를 생략한 표기다.

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | 메르텐스(Mertens)가 통계역학 방법으로 무작위 분할 문제의 상전이를 설명했다. 수의 비트 길이와 개수의 비율이 어떤 선을 넘으면 쉬운 문제가 갑자기 어려운 문제로 바뀐다. 수가 작으면 쉽다는 유사다항 성질이 여기에도 나타난다. | [Mertens, *Phase Transition in the Number Partitioning Problem* (PRL 81, 4281 / arXiv:cond-mat/9807077)](https://arxiv.org/abs/cond-mat/9807077) | 초록 확인 |
| 2017 | 코일리아리스(Koiliaris)와 쉬(Xu)가 문제를 나누어 푸는 방법으로 원서의 $O(nt)$를 $\tilde{O}(\min\{\sqrt{n}t, t^{4/3}, \sigma\})$로 줄였다. $\sigma$는 모든 수의 합이다. 무작위 선택을 쓰지 않는다(2015년 공개, SODA 2017). | [Koiliaris & Xu, *A Faster Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:1507.02318)](https://arxiv.org/abs/1507.02318) | 초록 확인 |
| 2017 | 브링만(Bringmann)이 무작위 선택을 써서 $\tilde{O}(n + t)$에 푸는 알고리즘을 냈다. 원서의 곱셈 $n \cdot t$가 거의 덧셈 $n + t$로 바뀌었다(2016년 공개, SODA 2017). | [Bringmann, *A Near-Linear Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:1610.04712)](https://arxiv.org/abs/1610.04712) | 초록 확인 |
| 2019 | 아부드(Abboud) 등이 강한 지수 시간 가설(SETH)이 참이면 $\varepsilon > 0$을 어떻게 잡아도 $t^{1-\varepsilon} \cdot 2^{o(n)}$ 시간에는 풀 수 없다는 것을 보였다. SETH는 논리식 만족 문제를 풀 때 모든 경우를 따지는 것보다 크게 빠른 방법은 없다는 가정이다. 이 가정이 맞으면 $t$를 기준으로 $\tilde{O}(n + t)$보다 크게 빨라질 수 없다(2017년 공개, SODA 2019). | [Abboud et al., *SETH-Based Lower Bounds for Subset Sum and Bicriteria Path* (arXiv:1704.04546)](https://arxiv.org/abs/1704.04546) | 초록 확인 |
| 2021–2024 | 네데를로프(Nederlof)와 벵그지츠키(Węgrzycki)가 최악의 경우에 필요한 메모리를 줄였다. 시간은 $O^*(2^{0.5n})$ 그대로 두고 메모리를 1979년 슈뢰펠과 샤미르의 $O^*(2^{0.25n})$에서 $O^*(2^{0.249999n})$으로 낮춘 무작위 알고리즘이다(STOC 2021). 벨로바(Belova) 등은 2024년에 이를 $O^*(2^{0.246n})$까지 줄였다. | [Nederlof & Węgrzycki, *Improving Schroeppel and Shamir's Algorithm for Subset Sum via Orthogonal Vectors* (arXiv:2010.08576)](https://arxiv.org/abs/2010.08576), [Belova et al. (arXiv:2402.13170)](https://arxiv.org/abs/2402.13170) | 초록 확인 |
| 2024–2026 | 천(Chen) 등이 $\tilde{O}(n + \sqrt{wt})$ 시간 알고리즘을 냈다. 가장 큰 수 $w$가 목표 합 $t$보다 많이 작을 때 $\tilde{O}(n + t)$보다 빠르다. 2026년 4월 개정판은 다른 결과와 합치면 답이 되는 묶음도 찾을 수 있다고 덧붙였다. | [Chen et al., *An Improved Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:2402.14493)](https://arxiv.org/abs/2402.14493) | 초록 확인 |
| 2026 | 10월에 두 연구팀이 $w$만 놓고 보면 거의 선형인 알고리즘을 따로 발표했다. 천(Chen) 등은 임의의 $\varepsilon > 0$에 대해 $O_\varepsilon(n + w^{1+\varepsilon})$ 시간을, 진(Jin)과 마오(Mao)는 $O(n + w^{1+o(1)})$ 시간을 제시했다. 둘 다 동료 심사 전이다(검증 중). | [Chen, Mao & Zhang (arXiv:2610.12953)](https://arxiv.org/abs/2610.12953), [Jin & Mao (arXiv:2610.20742)](https://arxiv.org/abs/2610.20742) | 초록 확인 |
| 2026 | 10월에 최악의 경우에 걸리는 시간의 지수를 $1/2$ 아래로 내렸다는 논문도 두 편 나왔다. OpenAI는 $O(2^{0.49n})$ 시간을, 리(Li)와 예(Ye)는 다른 방법으로 $O(2^{0.499998n})$ 시간을 제시했다. OpenAI는 시간을 $2^{n/2}$ 수준으로 두고 메모리를 $2^{n/5}$ 수준으로 줄인 알고리즘도 냈다. 12월 24일에는 김건표(Geonpyo Kim)와 판(Chenglin Fan)이 난수를 쓰지 않는 결정론적 알고리즘으로 시간 $O(2^{(1/2 - 1/450000)n})$과 공간 $O(2^{0.24725n})$ 비트를 동시에 달성해 $2^{n/2}$ 시간과 $2^{n/4}$ 공간 장벽을 한꺼번에 넘었다고 발표했다. 모두 동료 심사 전이다(검증 중). | [OpenAI, *Subset Sum in Time $O(2^{0.49n})$* (2026-10-04)](https://github.com/openai/math/blob/main/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf), [Li & Ye (arXiv:2610.10446)](https://arxiv.org/abs/2610.10446), [OpenAI, *A Low-Space Algorithm for Worst-Case Subset Sum* (2026-09-26)](https://github.com/openai/math/blob/main/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf), [Kim & Fan (arXiv:2612.40420)](https://arxiv.org/abs/2612.40420) | 초록 확인 |
| 2026 | 10월에 OpenAI가 지수 시간 가설(ETH)이 거짓이라는 증명을 Lean 코드와 함께 냈고 Anthropic도 따로 증명을 냈다. 임팔리아초, 파투리, 윌리엄스가 공개 검토를 이끌고 있다(검증 중, 34장). 맞다면 더 강한 가정인 SETH도 거짓이 되어 2019년 하한의 근거가 사라진다. | [공개 검토 블로그](https://ethdiscussion.blog/), [Fortnow의 글 (2026-10-28)](https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html) | 2차 출처 |

## 2026년 12월 현재

원서의 $O(n \cdot \mathrm{sum})$은 $\tilde{O}(n + t)$까지 줄었고, 가장 큰 수가 작으면 더 빨라진다. 2019년 하한은 SETH가 참일 때만 성립하므로, ETH 반박이 확인되면 이 한계를 뒷받침할 다른 근거가 필요하다.

원서 201쪽의 말은 지금도 그대로 통한다. 분할 문제와 부분집합 합 문제는 NP-완전이고, 입력 길이 $s$의 다항 시간에 푸는 알고리즘은 알려지지 않았다(P 대 NP 미해결). $2^{n/2}$보다 빠르다는 2026년의 풀이가 맞더라도 여전히 지수 시간이다.
