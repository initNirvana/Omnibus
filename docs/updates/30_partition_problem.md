# 30장. 분할 문제 (The Partition Problem)

- 원서: 30장, 201–206쪽 (1993년판)
- 상태: `기록 경신, 미해결`
- 한 줄 요약: 원서의 $O(n \cdot \mathrm{sum})$ 유사다항 알고리즘은 2017년 $\tilde{O}(n + t)$와 2024–2026년 $\tilde{O}(n + \sqrt{wt})$로 크게 개선되었고 지수 공간 장벽도 깨졌으나, 다항 시간 해법 존재 여부는 여전히 미해결이다.

## 원서의 말

원서는 NP-완전 문제에 대해 정확한 다항 시간 알고리즘을 찾았다고 착각하는 일이 종종 있었지만 "지금까지 그런 사람들은 모두 틀린 것으로 드러났다(So far, such people have turned out to be wrong!)"고 적는다(201쪽). 대표 사례로 양의 정수 $n$개를 합이 같은 두 부분집합으로 나누는 분할 문제를 들고, 동적 계획법 알고리즘 `PARTITIONFIND`의 실행 시간이 $O(n \cdot \mathrm{sum})$임을 보인다(201–204쪽).

이진 입력 크기 $s = \sum \log_2 x_i$ 기준으로는 $n \cdot \mathrm{sum}$이 $s$의 다항식으로 유계되지 않으므로, 이 알고리즘은 진정한 다항 시간이 아니라 입력 길이와 최댓값 $x$의 다항식인 **유사다항 시간(pseudopolynomial time)** 알고리즘($O(s^2 x)$)이다(204–205쪽). 원서는 같은 알고리즘이 더 일반적인 부분집합 합(Subset Sum) 문제(목표 합 $B$)도 유사다항 시간에 푼다고 덧붙인다(206쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | 메르텐스(Mertens)가 통계역학 분석을 통해 무작위 수 분할 문제에 급격한 상전이(phase transition)가 존재함을 보였다. 원소 수 $n$과 입력 숫자의 비트 길이 비율에 따라 해가 풍부해 쉬운 영역과 해가 드물어 극도로 어려운 영역이 날카롭게 갈리며, 이것이 분할 문제의 유사다항적 성질을 반영함을 규명했다. | [Mertens, *Phase Transition in the Number Partitioning Problem* (PRL 81, 4281 / arXiv:cond-mat/9807077)](https://arxiv.org/abs/cond-mat/9807077) | 초록 확인 |
| 2017 | 코일리아리스(Koiliaris)와 쉬(Xu)가 분할 정복과 고속 푸리에 변환(FFT) 기반 다항식 곱셈을 이용해 결정적 부분집합 합 알고리즘의 복잡도를 원서(벨만, 1957)의 $O(nt)$에서 $\tilde{O}(\min\{\sqrt{n}t, t^{4/3}, \sigma\})$로 처음 돌파했다(SODA 2017; 2019년 *ACM TALG* 게재). | [Koiliaris & Xu, *A Faster Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:1507.02318)](https://arxiv.org/abs/1507.02318) | 초록 확인 |
| 2017 | 브링만(Bringmann)이 색칠 코딩과 계층 분할을 도입해 목표 합 $t$에 대해 거의 선형인 무작위 $\tilde{O}(n + t)$ 유사다항 알고리즘을 제시했다(SODA 2017). | [Bringmann, *A Near-Linear Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:1610.04712)](https://arxiv.org/abs/1610.04712) | 초록 확인 |
| 2019 | 아부드(Abboud)·브링만·헤르멜린·샤브타이가 $k$-SAT에서 부분집합 합으로의 조밀 환원을 증명해, 강한 지수 시간 가설(SETH)이 참이라면 임의의 $\varepsilon > 0$에 대해 $t^{1-\varepsilon} \cdot 2^{o(n)}$ 시간 알고리즘이 불가능함을 보였다(SODA 2019; *ACM TALG*). $\tilde{O}(n + t)$가 $t$에 대한 의존성 면에서 조건부로 거의 최적임이 드러났다. | [Abboud et al., *SETH-Based Lower Bounds for Subset Sum and Bicriteria Path* (arXiv:1704.04546)](https://arxiv.org/abs/1704.04546) | 초록 확인 |
| 2021 | 네데를로프(Nederlof)와 벵그지츠키(Węgrzycki)가 직교 벡터(Orthogonal Vectors) 문제로의 환원을 통해 최악의 경우 부분집합 합 문제에서 42년간 유지된 슈뢰펠-샤미르(1979)의 $O^*(2^{0.5n})$ 시간·$O^*(2^{0.25n})$ 공간 장벽을 깨고, $O^*(2^{0.5n})$ 시간·$O^*(2^{0.249999n})$ 공간 무작위 알고리즘을 제시했다(STOC 2021). | [Nederlof & Węgrzycki, *Improving Schroeppel and Shamir's Algorithm for Subset Sum via Orthogonal Vectors* (arXiv:2010.08576)](https://arxiv.org/abs/2010.08576) | 초록 확인 |
| 2024–2026 | 천(Chen)·롄(Lian)·마오(Mao)·장(Zhang)이 최댓값 $w$와 목표 합 $t$에 대해 $\tilde{O}(n + \sqrt{wt})$ 시간 유사다항 알고리즘을 발표했다(2024년 2월 프리프린트·FOCS 2024; 2026년 4월 개정판에서 해 복원 결합 정리). $t \gg w$ 구간에서 $\tilde{O}(n + t)$를 개선하며 미해결 질문인 $\tilde{O}(n + w)$ 가능성에 진전을 이루었다. | [Chen et al., *An Improved Pseudopolynomial Time Algorithm for Subset Sum* (arXiv:2402.14493)](https://arxiv.org/abs/2402.14493) | 초록 확인 |

## 2026년 12월 현재

원서가 제시한 $O(n \cdot \mathrm{sum})$ 표 채우기 동적 계획법은 2017년 이후 FFT와 색칠 코딩, 가산 조합론 기법에 의해 완전히 경신되었다. 목표 합 $t$ 기준으로는 무작위 $\tilde{O}(n + t)$가 SETH 하에서 사실상 최적임이 밝혀졌고, 최댓값 $w$가 목표 합보다 훨씬 작은 경우에는 2024–2026년 $\tilde{O}(n + \sqrt{wt})$까지 줄어들었다. 최악의 경우 지수 알고리즘에서도 공간 복잡도가 $O^*(2^{0.249999n})$로 개선되었다.

그러나 원서 201쪽이 지적한 근본적 경계는 그대로다. 분할 문제와 부분집합 합 문제는 여전히 NP-완전이며, 이진 입력 길이 $s$에 대한 다항 시간 알고리즘은 존재하지 않는다(P vs NP 미해결). 유사다항 영역에서도 최댓값 $w$만에 거의 선형인 $\tilde{O}(n + w)$ 알고리즘의 존재 여부와, 최악의 경우 지수 시간 $O^*(2^{0.5n})$의 돌파 여부가 미해결 과제로 남아 있다.
