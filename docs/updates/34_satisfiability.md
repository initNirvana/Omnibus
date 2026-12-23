# 34장. 충족 가능성 (Satisfiability)

- 원서: 34장, 230–236쪽 (1993년판)
- 상태: `진전, 검증 중`
- 한 줄 요약: 실용적으로는 CDCL SAT 솔버가 수백만 변수 문제와 오랜 수학 난제까지 해결하는 수준으로 발전했고, 이론적으로는 3-SAT 지수 밑이 $1.307$ 미만으로 줄어든 데 이어 2026년 10월 ETH를 반증하는 준지수 시간 알고리즘 프리프린트가 공개되어 검증 중이다.

## 원서의 말

원서는 부울 논리식의 곱의 합(CNF) 충족 가능성 문제(SAT)에 대해, $2^n$가지 배정을 모두 시험하는 전수 탐색은 극히 작은 문제를 제외하면 기다릴 수 없을 정도로 느리다고 서술한다(`231–232쪽`). 이어 1960년대 초 Davis–Putnam 알고리즘(실제로는 재귀 분기 형태인 DPLL의 단순화 버전)을 소개하면서, **"현재 $n$-변수 충족 가능성 문제를 지수 시간 미만으로 푸는 것이 보장된 알고리즘은 알려져 있지 않다. 특히 다항 시간에 푸는 것이 보장된 알고리즘은 없다(There is no algorithm known at present that is guaranteed to solve an n-variable satisfiability problem in less than exponential time. Specifically, there is no algorithm which is guaranteed to solve it in polynomial time)"**라고 정리한다(`232–233쪽`).

또한 그래프 3-채색 문제를 SAT로 다항시간 환원하는 절차를 보이며 SAT를 수학적 아이디어를 표현하는 중심 언어로 소개하고, **"충족 가능성 문제에 대한 빠른 알고리즘 해법은 아예 존재하지 않을 것이라고 강하게 의심할 만하다"**고 결론짓는다(`233–235쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1996 | Lov Grover가 비구조적 탐색을 $O(2^{n/2})$ 쿼리로 수행하는 양자 알고리즘을 발표해, 일반 SAT 전수 탐색의 양자 이차 가속을 보였다. | [Grover, arXiv:quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043) | 초록 확인 |
| 1996 | Marques-Silva와 Sakallah가 **GRASP**에서 충돌 기반 절 학습(**CDCL**, Conflict-Driven Clause Learning)을 도입해(1996년 ICCAD 발표, 1999년 IEEE TC 게재), 원서의 DPLL에서 현대 SAT 솔버로 도약하는 기반을 열었다. | [Marques-Silva & Sakallah, IEEE TC 1999](https://doi.org/10.1109/12.769433) | 2차 출처 |
| 1999 | Uwe Schöning이 단순 확률적 지역 탐색으로 3-SAT 최악 시간 상한을 $O((4/3)^n) \approx O(1.334^n)$으로 단축했다(FOCS 1999 / Algorithmica 2002). 같은 해 Impagliazzo와 Paturi는 3-SAT이 최악 $2^{\Omega(n)}$ 시간을 요구한다는 **지수 시간 가설(ETH)**을 정식화했다(CCC 1999 / JCSS 2001). | [Schöning, Algorithmica 2002](https://doi.org/10.1007/s00453-001-0094-7), [Impagliazzo & Paturi, JCSS 2001](https://doi.org/10.1006/jcss.2000.1727) | 2차 출처 |
| 2001–2003 | **Chaff**(Moskewicz 등, DAC 2001)가 2-watched literals와 VSIDS 휴리스틱으로 대규모 산업용 SAT 풀이를 실현했고, **MiniSat**(Eén & Sörensson, SAT 2003)이 현대 CDCL 솔버의 표준 아키텍처를 확립했다. | [Moskewicz et al., DAC 2001](https://doi.org/10.1145/378239.379017), [Eén & Sörensson, MiniSat Papers](http://minisat.se/Papers.html) | 2차 출처 |
| 2011 | Timon Hertli가 PPSZ 알고리즘(Paturi–Pudlák–Saks–Zane 1998/2005)의 3-SAT 상한 $O(1.308^n)$을 유일 해 가정이 없는 일반 3-SAT으로 확장했다(FOCS 2011 / SICOMP 2014). | [Hertli, arXiv:1103.2165](https://arxiv.org/abs/1103.2165) | 초록 확인 |
| 2014 | Ding, Sly, Sun이 충분히 큰 $k$에 대해 무작위 $k$-SAT의 충족 가능성 임계값 추측(satisfiability threshold conjecture)을 엄밀 증명했다(2022년 *Annals of Mathematics* 게재). | [Ding, Sly & Sun, arXiv:1411.0650](https://arxiv.org/abs/1411.0650), [Annals of Mathematics 2022](https://annals.math.princeton.edu/2022/196-1/p01) | 초록 확인 |
| 2016 | Heule, Kullmann, Marek이 Cube-and-Conquer SAT 솔버로 1980년대부터 미해결이던 **불리언 피타고라스 삼중수 문제**를 해결했다($\{1,\dots,7824\}$는 2-채색 가능, $7825$부터 불가; 200 TB DRAT 기계 검증 증명). | [Heule, Kullmann & Marek, arXiv:1605.00723](https://arxiv.org/abs/1605.00723) | 초록 확인 |
| 2017–2019 | Heule이 100년 난제 **슈어 수 5 ($S(5) = 160$)**를 2 PB SAT 증명으로 해결했고(2017), Brakensiek·Heule·Mackey·Narváez가 90년 난제 **7차원 켈러 추측**이 참임을 SAT 솔버로 증명했다(2019). | [Heule, arXiv:1711.08076](https://arxiv.org/abs/1711.08076), [Brakensiek et al., arXiv:1910.03740](https://arxiv.org/abs/1910.03740) | 초록 확인 |
| 2019–2022 | Hansen–Kaplan–Zamir–Zwick(STOC 2019)이 Biased-PPSZ로 Unique 3-SAT 상한을 $O(1.306995^n)$으로 낮추었고, Dominik Scheder(2022, 2024년 *TheoretiCS*)가 표준 PPSZ 분석 개선으로 $O(1.306973^n)$을 달성했다. | [Scheder, arXiv:2207.11071](https://arxiv.org/abs/2207.11071) | 초록 확인 |
| 2026 | 9월 OpenAI가 모든 고정 $k$에 대한 무작위 $k$-SAT 임계값 존재 프리프린트를 공개했다. 이어 **10월 26일** OpenAI와 Anthropic이 각각 독립적으로 Lean 4 형식화를 동반해, 고정 폭 `#k-SAT`을 결정적 **준지수 시간**(OpenAI: $(n+m)^{O_k(1)} 2^{n/(\log n)^{1/2+o(1)}}$, Anthropic: $2^{O(n\log\log n/\sqrt{\log n})}$)에 풀어 **ETH를 반증**했다는 프리프린트를 공개했다. Impagliazzo·Paturi·Ryan Williams가 이끄는 독립 작업반이 검증 중이다. | [OpenAI, The Exponential Time Hypothesis is False (2026)](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026), [Anthropic, A 2^{o(n)} Time Algorithm for 3-SAT (2026)](https://github.com/anthropics/formal-math/tree/main/eth) | 초록 확인 |

## 2026년 12월 현재

원서 233쪽의 "다항 시간 알고리즘이 없다"는 서술과 235쪽의 `P ≠ NP` 전망은 2026년 12월 현재도 여전히 유효하다. 그러나 두 측면에서 원서 시대의 인식은 크게 바뀌었다.

첫째, 실용 면에서 CDCL 솔버(GRASP→Chaff→MiniSat→현대 솔버)와 기계 검증 증명(DRAT)의 발전 덕분에, 원서가 작은 인스턴스 외에는 풀기 어렵다고 본 SAT는 수백만 변수의 하드웨어·소프트웨어 검증과 불리언 피타고라스 삼중수·슈어 수 5·켈러 추측 같은 순수 수학 난제를 실제로 푸는 도구가 되었다. 원서 233쪽이 강조한 "수학적 아이디어를 표현하는 언어"라는 통찰이 계산 도구의 성숙으로 실현된 셈이다.

둘째, 이론 최악 시간 복잡도 면에서도 3-SAT 지수 밑이 $2$에서 $1.307$ 미만으로 낮아졌으며, 2026년 10월에는 아예 원서 233쪽의 "지수 시간 미만($2^{o(n)}$) 보장 알고리즘이 없다"는 명제와 지수 시간 가설(ETH) 자체를 반증하는 준지수 시간 결정적 알고리즘 프리프린트가 OpenAI와 Anthropic에서 동시 공개되었다. 이 결과는 순수 점근 상한으로 실용 솔버나 `P vs NP`를 해결하지는 않으며, 2026년 12월 현재 학계의 정밀 검증이 진행 중이다.
