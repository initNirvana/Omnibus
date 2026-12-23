# 9장. 수학적 연구: 만델브로트 집합 (Mathematical Research)

- 원서: 9장, 56–62쪽 (1993년판)
- 상태: `미해결, 진전`
- 한 줄 요약: 만델브로트 집합 경계의 하우스도르프 차원이 분수가 아니라 정확히 2임이 확정되었고 국소 연결성(MLC) 추측도 Feigenbaum 점(2026 출판)까지 진전되었으나 완전 해결은 아직이며, 섭동 기법과 GPU로 딥 줌 렌더링 한계가 크게 바뀌었다.

## 원서의 말

원서는 1905년 Pierre Fatou의 복소 동역학($z = z^2 + c$)과 $|z|>2$ 발산 판정법을 소개하며, 컴퓨터가 있어도 발산까지 임의로 오래 걸리는 "까다로운 경우가 무한히 많이 남는다(an infinity of tough cases will always remain)"고 지적한다(56–59쪽). 또한 Adrien Douady와 John Hubbard가 증명한 연결성 정리를 소개하면서 만델브로트 집합을 "분수 차원을 가진 대상(an object with a fractional dimension)"인 프랙탈로 서술한다(59쪽).

이어 150×150 화소, 최대 100회 반복의 기본 알고리즘을 제시하고, 150×150 그림 하나를 계산하는 데도 일반적으로 오랜 시간이 걸리며 고배율 확대 시 반복 횟수를 훨씬 늘려야 해 어셈블리·특수 산술 프로세서·병렬 기계에 의존해야 할 수 있다고 적는다(60–62쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | Mikhail Lyubich가 이차 다항식의 동역학·모듈라이·강성 이론을 정립해, 유한 재규격화 가능 점에 대한 Yoccoz 정리(1990년대 초)를 넘어 무한 재규격화 가능 영역으로 국소 연결성(MLC) 연구를 확장했다. | [Lyubich, Acta Math. 1997 / arXiv:math/9309215](https://arxiv.org/abs/math/9309215) | 초록 확인 |
| 1998 | Mitsuhiro Shishikura가 만델브로트 집합 경계($\partial M$)의 하우스도르프 차원이 분수가 아니라 정확히 **2**임을 증명한 논문을 *Annals of Mathematics*에 출판했다(프리프린트 1991년). 이는 원서(59쪽)의 "분수 차원" 설명을 정밀하게 수정하는 결과다. | [Shishikura, arXiv:math/9201282](https://arxiv.org/abs/math/9201282) · [Ann. Math. 1998](https://doi.org/10.2307/121009) | 초록 확인 |
| 2005 | Peter Hertling이 계산 가능 해석학(computable analysis) 틀에서 만델브로트 집합의 계산 가능성을 분석해, 쌍곡성 추측(hyperbolicity conjecture)이 참이면 만델브로트 집합과 거리 함수가 계산 가능함을 보였다(온라인 공개 2004년). | [Hertling, Math. Logic Q. 2005](https://doi.org/10.1002/malq.200310124) | 2차 출처 |
| 2012 | Xavier Buff와 Arnaud Chéritat가 양의 르베그 측도(양의 넓이)를 갖는 이차 줄리아 집합의 존재를 *Annals of Mathematics*에 증명했다. 반면 만델브로트 집합 경계 $\partial M$의 넓이가 0인지 여부는 미해결로 남았다. | [Buff & Chéritat, Ann. Math. 2012](https://annals.math.princeton.edu/2012/176-2/p01) | 초록 확인 |
| 2013 | K. I. Martin이 *SuperFractalThing*과 함께 섭동 이론(perturbation theory)과 급수 근사(series approximation)를 만델브로트 렌더링에 대중화했다. 기준 궤도 하나만 임의 정밀도로 계산하고 인접 화소는 하드웨어 부동소수점 차이로 계산해 초고배율 렌더링 속도를 수백 배 이상 높였다. | [Claude Heiland-Allen, Deep zoom theory and practice](https://mathr.co.uk/blog/2021-05-14_deep_zoom_theory_and_practice.html) | 원문 확인 |
| 2018 | Dzmitry Dudko와 Mikhail Lyubich가 유계 유형의 일부 위성(satellite) 재규격화 매개변수에서 만델브로트 집합의 국소 연결성(MLC)을 증명했다. | [Dudko & Lyubich, arXiv:1808.10425](https://arxiv.org/abs/1808.10425) | 초록 확인 |
| 2026 | Dzmitry Dudko와 Mikhail Lyubich가 유계 유형의 무한 재규격화 가능 이차 다항식(고전적 Feigenbaum 점 포함)에 대해 사전 경계(a priori bounds)와 만델브로트 집합의 국소 연결성(MLC)을 증명한 논문(프리프린트 2023년)을 *Publications Mathématiques de l'IHÉS*에 출판했다. | [Dudko & Lyubich, Publ. Math. IHÉS 2026](https://doi.org/10.5802/pmihes.2) · [arXiv:2309.02107](https://arxiv.org/abs/2309.02107) | 초록 확인 |

## 2026년 12월 현재

원서(59쪽)가 Douady와 Hubbard의 연결성 정리를 소개하며 다룬 복소 동역학 분야는 지난 30여 년간 크게 진전되었지만, 핵심 미해결 문제인 **만델브로트 집합의 국소 연결성(MLC) 추측**, **경계 $\partial M$의 넓이가 0인지 여부**, 그리고 **쌍곡성 추측**(및 이에 연동된 무조건적 계산 가능성)은 2026년 12월 현재 여전히 완전히 풀리지 않았다. 다만 2026년 출판된 Dudko–Lyubich의 Feigenbaum 점 MLC 증명으로 오랫동안 난관으로 꼽히던 핵심 계층 하나가 해결되었다.

원서(59쪽)의 "분수 차원" 서술과 달리, 만델브로트 집합 경계의 하우스도르프 차원은 평면과 같은 정수 2임이 1998년 공식 출판으로 확정되었다.

계산 측면에서는 원서(61–62쪽)가 150×150 화소 그림 하나에도 오랜 시간이 걸린다고 적었던 한계가 GPU 병렬화와 섭동 이론(2013)·후속 이변수 선형 근사(BLA) 기법으로 근본적으로 바뀌어, 일반 개인용 컴퓨터에서도 극한 배율의 만델브로트 집합을 탐색할 수 있게 되었다.
