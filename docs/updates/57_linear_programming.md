# 57장. 선형 계획법 (Linear Programming)

- 원서: 57장, 374–381쪽 (1993년판)
- 상태: 진전, 검증 중
- 한 줄 요약: 심플렉스 방법은 최악의 경우 지수적으로 느리지만 실제로는 빠르다. 그 까닭을 2001년에 나온 평활 분석이 이론으로 설명했다.

## 원서의 말

원서는 George B. Dantzig의 심플렉스 방법을 가장 잘 알려진 선형 계획법(LP) 알고리즘으로 소개한다(`374쪽`). 원서 `378쪽`은 이름을 "Danzig"으로 적고 발견한 해를 1951년이라고 했지만, 실제로는 [1947년에 고안했다](https://gauss.dartmouth.edu/~m16s07/dantzig.pdf). 최악의 성능에 대해서는 "매우 일어나기 어렵지만 실제로는 매우 나쁠 수 있다. 어떤 경우 필요한 피벗 횟수가 변수 수에 대해 지수적이다(its worst-case performance, though very unlikely, can be very bad indeed: In some cases the number of pivots needed is exponential in the number of variables!)"라고 적는다(`380쪽`).

또 선형 계획법이 현실적인 시간에 풀 수 없는 문제가 아닌지 의심받던 1979년에 아르메니아 수학자 L. G. Khachiyan(원서 표기 "Kachian")이 언제나 다항 단계 안에 끝나는 타원체법(ellipsoid algorithm)을 발견했다고 설명한다(`380쪽`). 1984년에 나온 [Karmarkar의 내부점법](https://link.springer.com/article/10.1007/BF02579150)은 다루지 않는다. 내부점법은 다면체의 모서리가 아니라 안쪽을 지나가는 다항 시간 방법이다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | Smale이 다음 세기의 수학 문제 18개를 꼽았다. 그 가운데 아홉째 문제에서 강한 다항 시간(strongly polynomial) LP 알고리즘이 있는지를 물었다. 계산 횟수가 변수와 제약의 수로만 정해지고 입력 숫자의 길이와는 무관한 알고리즘을 말한다. | [Smale, Mathematical Intelligencer 1998](https://doi.org/10.1007/BF03025291) | 2차 출처 |
| 2001 | Spielman과 Teng이 평활 분석(smoothed analysis)을 내놓았다. 최악의 입력도 아주 조금 무작위로 흔들면 심플렉스 방법이 평균 다항 시간에 끝난다는 결과다. 원서 380쪽의 "최악은 나쁘지만 매우 드물다"를 이론으로 설명했다. | [Spielman & Teng, arXiv:cs/0111050](https://arxiv.org/abs/cs/0111050) | 초록 확인 |
| 2010 | Santos가 1957년에 나온 허쉬 추측(Hirsch conjecture)의 반례를 찾았다(2012년 게재). 면이 $n$개인 $d$차원 다면체에서 두 꼭짓점은 모서리 $n-d$개 이내로 이어진다는 추측이다. 반례는 43차원이고 면이 86개다. | [Santos, arXiv:1006.2814](https://arxiv.org/abs/1006.2814), [Annals of Mathematics 2012](https://annals.math.princeton.edu/2012/176-1/p07) | 초록 확인 |
| 2017 | Allamigeon 등이 내부점법의 한 갈래인 로그 장벽 방법이 최악의 경우 $\Omega(2^r)$번 반복해야 하는 문제를 만들었다(변수 $2r$개, 부등식 $3r+1$개). 이 방법은 강한 다항 시간이 아니라는 뜻이다. | [Allamigeon et al., arXiv:1708.01544](https://arxiv.org/abs/1708.01544) | 초록 확인 |
| 2017 | Dadush와 Huiberts가 심플렉스 방법의 평활 분석을 더 단순하게 고치고 단계 수의 한계도 낮췄다. | [Dadush & Huiberts, arXiv:1711.05667](https://arxiv.org/abs/1711.05667) | 초록 확인 |
| 2018–2019 | Cohen, Lee, Song이 LP를 현재의 행렬 곱셈과 거의 같은 시간 $O^*(n^\omega \log(n/\delta))$에 푸는 무작위 알고리즘을 발표했다. $\delta$는 허용 오차다. van den Brand가 이듬해 무작위성을 없앴다. | [Cohen, Lee & Song, arXiv:1810.07896](https://arxiv.org/abs/1810.07896), [van den Brand, arXiv:1910.11957](https://arxiv.org/abs/1910.11957) | 초록 확인 |
| 2021 | Applegate 등이 큰 LP를 풀기 위한 PDLP를 발표했다(NeurIPS 2021). 심플렉스 방법이나 내부점법과 달리 행렬을 분해하지 않고 행렬과 벡터의 곱만 되풀이한다. | [Applegate et al., arXiv:2106.04756](https://arxiv.org/abs/2106.04756) | 초록 확인 |
| 2025 | Bach와 Huiberts가 평활 분석으로 구한 단계 수의 한계를 다시 낮췄다. 흔드는 크기에 따라 단계 수가 변하는 정도는 이제 더 줄일 여지가 거의 없다. 이어 동료들과 함께, 무작위로 흔드는 대신 실제 프로그램이 쓰는 허용 오차 같은 조건을 넣어도 심플렉스 방법이 다항 시간에 끝남을 보였다. | [Bach & Huiberts, arXiv:2504.04197](https://arxiv.org/abs/2504.04197), [Bach et al., arXiv:2510.21613](https://arxiv.org/abs/2510.21613) | 초록 확인 |
| 2026 | 11월 24일 OpenAI가 강한 다항 시간 LP 알고리즘을 공개했다. 맞다면 Smale의 아홉째 문제가 풀린다. 논문은 실수 계수를 다루지만 Lean 증명은 입력이 유리수인 경우만 확인했다. 12월 9일 Li 등은 이 방법을 고쳐 제약이 $m$개, 변수가 $n$개일 때 계산 횟수를 $O(nm^2 + m^{50})$으로 줄였다고 발표했다. 모두 동료심사 전이며 검증 중이다. | [OpenAI, Strongly polynomial linear programming](https://github.com/openai/math/tree/main/preprints/Strongly-polynomial-linear-programming-November-24-2026), [Lean 범위](https://github.com/openai/math/blob/main/lean/docs/380.md), [Li et al., arXiv:2612.15390](https://arxiv.org/abs/2612.15390) | 초록 확인 |
| 2026 | 같은 날 OpenAI가 다항 허쉬 추측도 거짓이라는 증명을 공개했다. 두 꼭짓점 사이의 가장 짧은 경로가 면 수의 어떤 다항식보다도 길어지는 다면체들이 있다는 것이다. 맞다면 모서리를 따라가는 심플렉스 방법은 어떤 피벗 규칙을 써도 다항 단계를 보장할 수 없다. 반대로 상한 쪽에서는 12월 22일 Anthropic(Claude)이 $d$차원, 면 $n$개 다면체의 지름 상한을 1992년 Kalai–Kleitman의 $n^{O(\log d)}$에서 $n^{O(\sqrt{\log d})}$로 낮추고 전체 증명을 Lean으로 검증했다고 공개했다. 둘 다 동료심사 전이며 검증 중이다. | [OpenAI, Superpolynomial graph diameter](https://github.com/openai/math/tree/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026), [Anthropic, 000219](https://github.com/anthropics/crypto-notes/tree/main/notes/000219-polyhedron-diameter-bound), [Kalai의 해설 (11월)](https://gilkalai.wordpress.com/2026/11/28/the-polynomial-hirsch-conjecture-is-false-and-other-big-news-on-linear-programming/), [Kalai의 소개 (12월 25일)](https://gilkalai.wordpress.com/2026/12/25/updates-december-9-december-23-2026/) | 원문 확인 (Anthropic), 초록 확인 (OpenAI) |
| 2026 | 12월 15일 Jiang, Kyng, Zöcklein이 내부점법의 기존 $n^{2+1/18}$ 가법 항을 없애 진정한 행렬 곱셈 시간 $n^{\omega+o(1)}\log(1/\epsilon)$에 LP를 푸는 알고리즘을 발표했다. 12월 22일에는 Baligacs, Disser, Mosis가 순환 없는 유일 싱크 방향(AUSO, 조합적 LP 추상화 모형)에서 싱크를 찾는 데 초다항 횟수의 질의가 필요함을 보여 2001년 Szabó–Welzl 문제에 부정적 답을 냈다. 모두 동료심사 전이며 검증 중이다. | [Jiang, Kyng & Zöcklein, arXiv:2612.24403](https://arxiv.org/abs/2612.24403), [Baligacs, Disser & Mosis, arXiv:2612.37748](https://arxiv.org/abs/2612.37748) | 초록 확인 |

## 2026년 12월 현재

심플렉스 방법이 최악의 경우 지수적으로 느릴 수 있다는 원서의 말은 그대로 사실이다. 그래도 실제로 빠른 까닭은 이제 이론으로 설명할 수 있다. 1979년의 타원체법 뒤로 내부점법이 발전해, 이론상의 시간은 행렬 곱셈과 비슷한 수준까지 내려왔다.

2026년 11월의 두 결과는 검증이 남아 있다. 다면체 이론의 전문가 Kalai는 블로그에서 둘을 새 정리로 소개했다. 다항 허쉬 추측이 거짓이라도 꼭짓점을 따라가는 강한 다항 시간 알고리즘이 없다는 뜻은 아니라는 Ilan Adler의 말도 함께 전했다. 문제를 지름이 작은 다면체로 바꿔 푸는 방법이 있기 때문이다.

공개 Lean 라이브러리 cslib-frontier는 12월 19일 OpenAI의 다항 허쉬 추측 반증을 자기 정의에 맞게 옮겼다. 심플렉스 방법이 어떤 피벗 규칙을 써도 다항 단계를 보장할 수 없다는 결론까지 [Lean으로 확인했다](https://github.com/cslib-community/cslib-frontier/pull/18472). 강한 다항 시간 알고리즘은 [일부만 옮겼다](https://github.com/cslib-community/cslib-frontier/pull/18511). 12월 26일에는 원서 380쪽의 Khachiyan 타원체법으로 선형 계획법이 다항 시간(P) 문제임을 [Lean으로 형식화했다](https://github.com/cslib-community/cslib-frontier/pull/22783). 최적화 회사 MOSEK도 [해설](https://docs.mosek.com/whitepapers/strong_poly_explain.pdf)을 냈지만, 강한 다항 시간 증명을 독립적으로 검증한 것은 아니라고 밝혔다. 정식 심사가 끝났다는 자료는 찾지 못했다.
