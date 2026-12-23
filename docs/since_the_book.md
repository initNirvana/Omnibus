# 원서가 나온 뒤에 밝혀진 것

원서(1993년)가 "아직 모른다"거나 "지금까지 최고"라고 한 곳을 그 뒤의 결과와 비교했다. 2026년 12월에 확인했고, 대부분 논문의 초록이나 소개 글을 본 것이다. 원서를 핵심어로 찾았으므로 빠진 것이 있을 수 있다.

## 답이 나온 것

| 장 | 쪽 | 원서 | 그 뒤 |
| --- | --- | --- | --- |
| 6 | 38 | 체커 프로그램이 주 챔피언을 한 번 이겼다 | 2007년에 체커가 풀렸다. 양쪽이 완벽하게 두면 [비긴다](https://spectrum.ieee.org/checkers-solved) |
| 25 | 170 | n비트 곱셈은 `n log n loglog n`까지 왔고, 목표인 `n`에는 아마 닿을 수 없다 | [`n log n`](https://annals.math.princeton.edu/2021/193-2/p04)까지 줄었다(2021년 발표) |
| 39 | 266 | 5상태 바쁜 비버는 1을 4098개 이상 남긴다 | 2024년에 4098이 최댓값으로 [증명되었다](https://arxiv.org/abs/2509.12337) |
| 39 | 268 | 페르마의 마지막 "정리"는 증명되지 않은 추측이다 | 와일스가 [증명했다](https://en.wikipedia.org/wiki/Wiles%27s_proof_of_Fermat%27s_Last_Theorem)(1995년 발표) |
| 46 | 312 | 폰 노이만의 자기 복제 기계는 일부만 시뮬레이션했다 | 1995년에 규칙을 조금 확장해 [전체를 구현했다](https://fab.cba.mit.edu/classes/865.18/replication/Pesavento.pdf) |
| 50 | 335 | 소수인지 다항 시간에 판별하는 알고리즘을 아무도 만들지 못했다 | 2002년에 [AKS 알고리즘](https://annals.math.princeton.edu/2004/160-2/p12)이 나왔다 |

## 검증 중인 것

**행렬 곱셈(25장, 172쪽).** 원서는 `n^2.61`이 최선인지 묻고, `n^2.55`도 가능하다는 소문을 전한다. OpenAI가 2026년 11월에 지수가 정확히 9/4라는 [증명을 공개했다](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026). 맞다면 더 줄일 수 없다는 뜻이다. 12월 1일의 [기사](https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/)까지는 수학자들의 검증이 끝나지 않았다.

## 전제가 달라진 것

**RSA(37장, 256쪽).** 원서는 소인수분해를 다항 시간에 할 수 없다면 RSA가 안전할 것이라고 한다. 1994년에 쇼어가 양자 컴퓨터로는 [다항 시간에 된다](https://arxiv.org/abs/quant-ph/9508027v1)는 것을 보였다. 실제로 쓰는 크기의 수를 풀 만한 양자 컴퓨터는 아직 없다. 일반 컴퓨터로는 829비트인 [RSA-250](https://www.schneier.com/blog/archives/2020/04/rsa-250_factore.html)이 2020년에 풀렸다.

## 아직 풀리지 않은 것

| 장 | 쪽 | 문제 |
| --- | --- | --- |
| 5, 39 | 35, 268 | [골드바흐 추측](https://en.wikipedia.org/wiki/Goldbach%27s_conjecture) |
| 7, 26 | 47, 178 | 결정적 선형 유계 오토마타와 비결정적인 것의 [능력이 같은가](https://en.wikipedia.org/wiki/Linear_bounded_automaton) |
| 39 | 268 | 6상태 바쁜 비버. 답을 구하려면 콜라츠 추측과 비슷한 [문제를 풀어야 한다](https://wiki.bbchallenge.org/wiki/BB%286%29)는 것이 2024년에 드러났다 |
| 41, 45 | | P와 NP가 같은가 |
