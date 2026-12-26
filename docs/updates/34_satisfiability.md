# 34장. 충족 가능성 (Satisfiability)

- 원서: 34장, 230–236쪽 (1993년판)
- 상태: 진전, 검증 중
- 한 줄 요약: 절의 길이를 고정한 충족 가능성 문제를 지수 시간보다 빨리 푼다는 알고리즘이 2026년 10월에 나와 검증 중이다.

## 원서의 말

원서는 합의 곱 꼴(CNF) 논리식의 충족 가능성 문제(SAT)에서 $2^n$가지 배정을 모두 시험하는 방법은 아주 작은 문제가 아니면 기다릴 수 없을 만큼 느리다고 서술한다(`231–232쪽`). 이어 1960년대 초의 Davis–Putnam 알고리즘을 소개한다. 책에 실린 것은 실제로는 변수의 값을 하나씩 정하며 되돌아가는 DPLL을 단순화한 방법이다. 그러고는 "현재 $n$-변수 충족 가능성 문제를 지수 시간 미만으로 푸는 것이 보장된 알고리즘은 알려져 있지 않다(There is no algorithm known at present that is guaranteed to solve an n-variable satisfiability problem in less than exponential time)"라고 적고, 다항 시간을 보장하는 알고리즘도 없다고 덧붙인다(`233쪽`).

또 그래프 3-채색 문제를 SAT로 바꾸는 방법을 보이며, 이런 논리식을 수학적 아이디어를 표현하는 언어로 볼 수 있다고 소개한다. 마지막에는 빠른 알고리즘이 아예 존재하지 않으리라고 강하게 의심할 만하다고 말한다(`233–235쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1996 | Grover가 정렬되지 않은 $N$개 중 하나를 $O(\sqrt{N})$번 만에 찾는 양자 알고리즘을 발표했다. SAT의 배정 $2^n$가지를 뒤지는 데 쓰면 약 $2^{n/2}$번이면 된다. | [Grover, arXiv:quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043) | 초록 확인 |
| 1996 | Marques-Silva와 Sakallah의 GRASP가 막힌 원인을 분석해 새 절로 적어 두는 방법을 썼다(정식판 1999년). 같은 실패를 되풀이하지 않게 하는 이 방법은 오늘날 CDCL이라 부르는 풀이 방식의 바탕이다. | [GRASP 기술 보고서 1996](https://my.eng.utah.edu/~kalla/ECE6745/CSE-TR-292-96.pdf), [IEEE TC 1999](https://doi.org/10.1109/12.769433) | 초록 확인 |
| 1999 | Impagliazzo와 Paturi가 지수 시간 가설(ETH)에 이름을 붙였다. 절마다 변수가 3개인 3-SAT에도 $2^{\Omega(n)}$ 시간이 필요하다는 가설이다. | [Impagliazzo & Paturi, CCC 1999](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturi_1999_ccc.pdf) | 원문 확인 |
| 1999 | Schöning이 아무 배정에서 시작해 값을 무작위로 고쳐 나가는 단순한 방법으로 3-SAT을 $O((4/3)^n)$, 곧 약 $O(1.334^n)$ 시간에 풀었다(정식판 2002년). | [Schöning, Algorithmica 2002](https://doi.org/10.1007/s00453-001-0094-7) | 2차 출처 |
| 2001–2003 | Moskewicz 등의 Chaff가 어려운 시험 문제에서 GRASP를 비롯한 기존 풀이기보다 10~100배 빨랐다. 논문은 당시의 완전한 풀이기 대부분이 원서의 Davis–Putnam 알고리즘에서 갈라져 나왔다고 적는다. 2003년에는 고쳐 쓰기 쉬운 풀이기 MiniSat이 나왔다. | [Moskewicz et al., DAC 2001](https://cs357.stanford.edu/MMZZM01.pdf), [Eén & Sörensson, MiniSat Papers](http://minisat.se/Papers.html) | 초록 확인 |
| 2011 | Hertli가 PPSZ라는 무작위 알고리즘을 조금 고쳐 일반 3-SAT을 $O(1.308^n)$ 시간에 풀었다. 그전에는 해가 하나뿐일 때만 이 시간이 보장되었다. | [Hertli, arXiv:1103.2165](https://arxiv.org/abs/1103.2165) | 초록 확인 |
| 2014 | 무작위로 만든 식은 변수에 비해 절이 어느 문턱보다 적으면 거의 항상 풀리고, 많으면 거의 항상 풀리지 않는다고 추측되었다. Ding, Sly, Sun이 절의 길이 $k$가 충분히 클 때 이를 증명했다(2022년 게재). | [Ding, Sly & Sun, arXiv:1411.0650](https://arxiv.org/abs/1411.0650), [Annals of Mathematics 2022](https://annals.math.princeton.edu/2022/196-1/p01) | 초록 확인 |
| 2016 | Heule, Kullmann, Marek이 SAT 풀이기로 불 피타고라스 세 쌍 문제를 풀었다. $1$부터 $7824$까지는 $a^2+b^2=c^2$인 세 수가 한 묶음에 들지 않게 둘로 나눌 수 있지만 $7825$까지는 불가능하다. 증명 파일은 거의 200TB였다. | [Heule, Kullmann & Marek, arXiv:1605.00723](https://arxiv.org/abs/1605.00723) | 원문 확인 |
| 2017–2019 | Heule이 SAT 풀이기로 한 세기 묵은 문제의 답인 다섯째 슈어 수가 $160$임을 보였다. 증명은 2PB였다. 2019년에는 Brakensiek 등이 켈러 추측이 7차원에서 참임을 확인했다. | [Heule, arXiv:1711.08076](https://arxiv.org/abs/1711.08076), [Brakensiek et al., arXiv:1910.03740](https://arxiv.org/abs/1910.03740) | 초록 확인 |
| 2019–2026 | 해가 하나뿐인 3-SAT(Unique 3-SAT)의 기록이 낮아졌다. Hansen 등이 $O(1.306995^n)$을 얻었고(STOC 2019), Scheder가 PPSZ를 다시 분석해 $O(1.306973^n)$을 보였다(2022년 공개, 2024년 게재). 2026년 7월에는 Jiang과 Cai가 같은 PPSZ를 더 정밀하게 분석해 $O(1.306970^n)$으로 낮췄다고 발표했다. 해가 여럿일 수 있는 일반 3-SAT에서는 $O(1.307032^n)$이다. 이 논문은 심사 전이다. | [Hansen et al., STOC 2019](https://people.csail.mit.edu/virgi/6.1420/papers/fasterksat.pdf), [Scheder, arXiv:2207.11071](https://arxiv.org/abs/2207.11071), [Jiang & Cai, arXiv:2607.10697](https://arxiv.org/abs/2607.10697) | 초록 확인 |
| 2026 | 10월에 Carenini와 OpenAI가 서로 다른 방법으로 얻은 증명을 공개했다. 3 이상의 모든 고정된 $k$에 무작위 $k$-SAT의 문턱이 있다는 내용이다. OpenAI는 Carenini가 먼저라고 밝혔다. OpenAI 쪽에는 Lean 증명이 있다. 이어 12월에는 Achlioptas와 Vorobyev가 모든 $k \ge 3$의 문턱값 $\alpha_{\mathrm{SAT}}(k)$을 정확히 결정해(예: $\alpha_{\mathrm{SAT}}(3) = 4.266784\dots$) 통계물리학 예측과 일치함을 보였고 Lean 4로도 검증했다고 발표했다. 모두 동료 심사 전이며 검증 중이다. | [Carenini, ECCC TR26-229](https://eccc.weizmann.ac.il/report/2026/229/), [OpenAI, Lean 범위](https://github.com/openai/math/blob/main/lean/docs/235.md), [Achlioptas & Vorobyev, arXiv:2612.21251](https://arxiv.org/abs/2612.21251) | 초록 확인 (Achlioptas 등), 2차 출처 (Carenini·OpenAI) |
| 2026 | 10월 26일 OpenAI와 Anthropic이 각각 ETH가 거짓이라는 논문을 공개했다. 충족 가능성 문제는 절의 길이를 고정하면 약 $2^{n/\sqrt{\log n}}$ 꼴의 시간에 풀린다는 내용이다. 검증 중이며, 확인된 범위는 아래에 적었다. | [OpenAI](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026), [Anthropic](https://github.com/anthropics/formal-math/tree/main/eth) | 초록 확인 |

## 2026년 12월 현재

다항 시간 알고리즘이 있는지는 여전히 모른다([41장](41_np_completeness.md) 참조). 원서의 Davis–Putnam 알고리즘을 이어받은 풀이기는 크게 빨라져 수학의 미해결 문제까지 푸는 도구가 되었다.

"지수 시간 미만을 보장하는 알고리즘이 없다"는 233쪽의 말은 절의 길이가 고정된 경우에 뒤집힐 수 있다. 2026년 ETH 주장은 다음 범위까지 확인되었다.

- **기계 확인**: 두 회사 모두 증명을 검사하는 프로그램인 Lean으로 쓴 증명을 냈다. OpenAI의 Lean 증명은 논문보다 [조금 약한 시간 한계](https://github.com/openai/math/blob/main/lean/docs/378.md)를 확인한다. Lean에 적은 명제가 ETH와 같은 뜻인지는 [사람이 읽고 확인해야 한다](https://github.com/anthropics/formal-math/tree/main/eth).
- **사람의 확인**: ETH를 세운 Impagliazzo와 Paturi, 그리고 Ryan Williams가 [공개 검토](https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/)를 이끌고 있다. 이들은 자신들의 참여가 보증은 아니라고 밝혔다. Williams는 이후 [해설](https://people.csail.mit.edu/rrw/ai-findings/eth-notes.pdf)에서 ETH가 거짓이라고 적었다. 다른 연구자들의 증명과 해설도 나왔다. [Mazor와 Pass](https://eccc.weizmann.ac.il/report/2026/347/)는 11월에 두 회사와 다른 기법으로 ETH를 반박했다고 발표했다. [Gaspers](https://arxiv.org/abs/2612.34699)는 12월에 두 회사의 알고리즘을 일반화하며 짧은 증명을 내놓았다. 두 글도 심사 전이다. 검토 모임의 최종 결론이나 학술지 심사 결과는 찾지 못했다.
- **한계**: 다항 시간 알고리즘이 아니며 `P =? NP`의 답도 아니다. Anthropic의 [논문](https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf)은 절의 수가 변수의 5배일 때 변수가 $10^{10000}$개를 넘어야 증명된 시간이 전수 탐색보다 나아진다고 적는다. [후속 논문](https://arxiv.org/abs/2610.41622)은 이 알고리즘을 고쳐 이득이 나기 시작하는 크기를 낮췄다. 절과 변수의 수가 같을 때 절 약 $2^{33858}$개에서 약 $2^{420}$개로 줄었다고 한다.
