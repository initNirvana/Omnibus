# 9장. 수학적 연구: 만델브로트 집합 (Mathematical Research)

- 원서: 9장, 56–62쪽 (1993년판)
- 상태: 미해결, 진전
- 한 줄 요약: 만델브로트 집합이 어느 점 근처에서도 이어져 있다는 국소 연결성(MLC) 추측은 아직 미해결이다. 여러 점에서는 증명되었다.

## 원서의 말

원서는 컴퓨터가 수학을 바꾼 예로 4색 정리의 컴퓨터 증명을 든다(56쪽). 이어 Pierre Fatou의 복소 동역학($z = z^2 + c$)과 $|z|>2$ 발산 판정법을 소개한다. 컴퓨터가 있어도 발산하기까지 아주 오래 걸리는 "까다로운 경우가 무한히 많이 남는다(an infinity of tough cases will always remain)"고 한다(56–59쪽). Adrien Douady와 John Hubbard의 연구에서 나온 연결성 정리를 소개하면서, 만델브로트 집합을 "분수 차원을 가진 대상(an object with a fractional dimension)"인 프랙탈이라고 부른다(59쪽).

그다음 150×150 화소, 최대 100회 반복의 기본 알고리즘을 제시한다. 그림 하나를 계산하는 데도 대체로 오래 걸리고, 크게 확대하면 반복 횟수를 훨씬 늘려야 한다. 더 빨리 그리려면 어셈블리나 특수 산술 프로세서, 병렬 기계를 써야 할 수도 있다고 적는다(60–62쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | Mikhail Lyubich가 무한 재규격화 가능한 점(아무리 확대해도 작은 복사본 안에 있는 점) 가운데 일부에서 MLC를 증명했다. 무한 재규격화 가능한 점이 아닌 나머지에서는 Yoccoz가 이미 증명했다. 첫 공개는 1993년이다. | [Lyubich, arXiv:math/9309215](https://arxiv.org/abs/math/9309215) | 초록 확인 |
| 1998 | Mitsuhiro Shishikura가 만델브로트 집합 경계($\partial M$)의 하우스도르프 차원(복잡한 도형의 차원을 재는 방법)이 정확히 2라는 증명을 출판했다. 첫 공개는 1991년이다. 원서(59쪽)의 "분수 차원"과 달리 정수다. | [Shishikura, arXiv:math/9201282](https://arxiv.org/abs/math/9201282) · [Ann. Math. 1998](https://doi.org/10.2307/121009) | 초록 확인 |
| 2004 | Peter Hertling이 만델브로트 집합을 원하는 정밀도로 계산할 수 있는지 따졌다. 쌍곡성 추측이 참이라면 어떤 점에서 집합까지의 거리를 계산할 수 있다는 결론이다. 논문은 2005년 학술지에 실렸다. | [Hertling, Math. Logic Q. 2005](https://doi.org/10.1002/malq.200310124) | 초록 확인 |
| 2005 | Georges Gonthier와 Benjamin Werner가 원서(56쪽)에 예로 나온 4색 정리의 증명을 증명 보조기(증명의 모든 단계를 검사하는 프로그램) Coq로 검증했다. | [Wikipedia, Four color theorem](https://en.wikipedia.org/wiki/Four_color_theorem) · [증명 코드](https://github.com/coq-community/fourcolor) | 2차 출처 |
| 2012 | Xavier Buff와 Arnaud Chéritat가 넓이가 0보다 큰 이차 줄리아 집합이 있음을 증명해 *Annals of Mathematics*에 실었다. 첫 공개는 2006년이다. | [Buff & Chéritat, Ann. Math. 2012](https://annals.math.princeton.edu/2012/176-2/p01) · [arXiv:math/0605514](https://arxiv.org/abs/math/0605514) | 초록 확인 |
| 2013 | K. I. Martin의 *SuperFractalThing*이 섭동 기법을 널리 알렸다. 한 점만 높은 정밀도로 계산하고, 나머지 화소는 그 점과의 차이만 낮은 정밀도로 계산해 깊이 확대한 그림도 빨리 그린다. | [Claude Heiland-Allen, Deep zoom theory and practice](https://mathr.co.uk/blog/2021-05-14_deep_zoom_theory_and_practice.html) | 원문 확인 |
| 2014 | Daniel Bittner 등이 만델브로트 집합의 넓이가 약 1.68288 이하라고 계산했다. 화소를 세어 어림한 값은 약 1.50659다. 정확한 값은 모른다. 뒤에 Geoffrey Irving이 같은 방법으로 항을 1억 3천만 개 넘게 계산해 약 1.65159 이하로 낮췄다. 도형을 칸으로 나누어 재는 다른 방법으로는 1993년에 이미 약 1.57013보다 작다는 값이 나와 있었다. | [Bittner et al., arXiv:1410.1212](https://arxiv.org/abs/1410.1212) · [Irving의 계산](https://github.com/girving/mandelbrot) | 원문 확인 |
| 2018 | Dzmitry Dudko와 Mikhail Lyubich가 큰 덩어리에 붙은 위성 복사본이 유계 유형으로 이어지는 점 일부에서 MLC를 증명했다. 이런 종류로는 첫 사례다. | [Dudko & Lyubich, arXiv:1808.10425](https://arxiv.org/abs/1808.10425) | 초록 확인 |
| 2023 | Geoffrey Irving이 만델브로트 집합의 연결성 증명을 증명 보조기 Lean으로 검증했다. 원서(59쪽)가 소개한 정리다. | [공개 글](https://leanprover-community.github.io/archive/stream/116395-maths/topic/Mandelbrot.20connectedness.html) · [증명 코드](https://github.com/girving/ray) | 원문 확인 |
| 2026 | Dudko와 Lyubich가 고전적인 점을 포함한 Feigenbaum 점들에서 MLC를 증명한 논문을 출판했다. 첫 공개는 2023년이다. 같은 해 Kahn 등 세 사람도 다른 부류의 점에서 MLC를 증명했다고 발표했다. 이 논문은 사전 공개본이라 검증 중이다. | [Dudko & Lyubich, Publ. Math. IHÉS 2026](https://doi.org/10.5802/pmihes.2) · [Kahn et al., arXiv:2606.27272](https://arxiv.org/abs/2606.27272) | 초록 확인 |

## 2026년 12월 현재

만델브로트 집합이 연결되어 있다는 것은 원서가 나올 때 이미 증명되어 있었다(59쪽). 더 강한 성질인 MLC 추측은 아직 풀리지 않았다. Dudko가 2025년 12월에 쓴 [정리 글](https://arxiv.org/abs/2512.24171)은 남은 일로 두 가지를 꼽는다. 위성 복사본 가운데 아직 풀지 못한 경우를 마무리하는 일과, 성질이 다른 경우마다 따로 쓰던 기법을 잇는 일이다. 2026년 12월에는 독립 연구자 Manvir Jaswal이 AI의 도움을 받아 MLC와 경계 넓이 0을 증명했다는 원고를 냈고, 이를 AI로 점검한 [비공식 감사 저장소](https://github.com/elliotglazer/mlc-audit)도 12월 22일 공개되었다. 다만 저장소 스스로 밝혔듯 독립된 인간 수학자의 확인이나 형식 증명은 없어 공식적으로는 여전히 미해결이다. MLC가 참이면 쌍곡성 추측도 참이 되고, Hertling의 결과에 따라 거리도 계산할 수 있게 된다. 집합의 정확한 넓이도 모르며, 경계의 넓이가 0인지도 확인되지 않았다.

그림을 그리는 일은 훨씬 쉬워졌다. 원서(61–62쪽)는 150×150 화소 그림 하나에도 오래 걸린다고 했다. 지금은 섭동 기법도 있고 [이변수 선형 근사(BLA)](https://mrob.com/pub/muency/bivariatelinearapproximati.html)처럼 반복을 건너뛰는 기법도 있다. [GPU로 그리는 프로그램](https://github.com/KiranWells/corgi)은 $10^{250}$배가 넘는 확대 그림도 만든다.
