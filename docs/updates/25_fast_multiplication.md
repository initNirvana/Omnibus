# 25장. 빠른 곱셈 (Fast Multiplication)

- 원서: 25장, 167–173쪽 (1993년판)
- 상태: `기록 경신, 검증 중`
- 한 줄 요약: 정수 곱셈은 2021년 $O(n \log n)$에 도달했고 행렬 곱셈 지수는 2026년 8월 $\omega < 2.371177$까지 줄었으며, 2026년 11월에는 정수 곱셈 $n(\log n)^{1/2+o(1)}$과 행렬 곱셈 $\omega = 9/4$를 주장하는 OpenAI 프리프린트가 공개되어 검증 중이다.

## 원서의 말

원서는 두 가지 곱셈 문제의 점근 복잡도를 다룬다. 첫째, 두 $n$비트 정수의 비트 연산 곱셈에 대해 초등학교 방식 $O(n^2)$에서 Karatsuba–Ofman(1962)의 $O(n^{1.59})$을 거쳐 Schönhage–Strassen(1971)의 $O(n \log n \log\log n)$까지 내려왔음을 설명하며, "아마 달성 불가능할지도 모르는 목표인 $O(n)$에 매우 가까워졌다"고 적는다(168–170쪽).

둘째, 두 $n \times n$ 행렬의 곱셈에 대해 자명한 $O(n^3)$과 하한 $\Omega(n^2)$("적어도 $O(n^2)$단계 필요")을 제시한 뒤 Strassen(1969)의 $O(n^{2.81})$, 1979년 Schönhage의 $O(n^{2.75})$와 Pan의 $O(n^{2.61})$을 소개한다(171–172쪽). 이어 "이 $O(n^{2.61})$이 최선인가? $O(n^{2.55})$ 알고리즘이 가능하다는 소문이 들린다"고 쓰고, "행렬 곱셈 복잡도의 진짜 하한은 $n^2$보다 얼마나 높은가?"를 핵심 미해결 질문으로 남긴다(172쪽). 참고로 1993년판 출간 시점에는 이미 Coppersmith와 Winograd(1990)가 $\omega < 2.375477$을 달성했으나, 원서에는 1989년 초판의 1979년 기록이 그대로 남아 있다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2009 | Martin Fürer가 정수 곱셈 복잡도를 $O(n \log n \cdot 2^{O(\log^* n)})$으로 줄여 36년 만에 Schönhage–Strassen 기록을 경신했다(학회 초판은 2007년 STOC). | [Fürer, *SIAM J. Comput.* (2009)](https://doi.org/10.1137/070711761) | 2차 출처 |
| 2012 | Virginia Vassilevska Williams가 Coppersmith–Winograd 텐서의 고차 거듭제곱을 분석해 행렬 곱셈 지수 상한을 $\omega < 2.37287396$으로 낮췄다(2010년 Stothers 학위논문의 $2.3737$에 이은 개선). | [Vassilevska Williams, *STOC* (2012)](https://doi.org/10.1145/2213977.2214056) | 2차 출처 |
| 2014 | François Le Gall이 볼록 최적화를 적용해 $\omega < 2.3728639$를 얻었다. | [Le Gall, arXiv:1401.7714 (2014)](https://arxiv.org/abs/1401.7714) | 초록 확인 |
| 2019 | Afshani, Freksen, Kamma, Larsen이 네트워크 코딩 추측이 참이라면 상수 차수 불 회로에서 $n$비트 정수 곱셈에 $\Omega(n \log n)$ 크기가 필요함을 증명했다. | [Afshani et al., arXiv:1902.10935 (2019)](https://arxiv.org/abs/1902.10935) | 초록 확인 |
| 2020 | Alman과 Vassilevska Williams가 레이저 기법(laser method)을 정교화해 $\omega < 2.37286$을 달성했다. | [Alman & Vassilevska Williams, arXiv:2010.05846 (2020)](https://arxiv.org/abs/2010.05846) | 초록 확인 |
| 2021 | Harvey와 van der Hoeven이 다중 테이프 튜링 기계에서 두 $n$비트 정수를 $O(n \log n)$ 비트 연산에 곱하는 알고리즘을 *Annals of Mathematics*에 발표해 1971년 Schönhage–Strassen 추측 상한에 도달했다(프리프린트 2019년). | [Harvey & van der Hoeven, *Ann. Math.* (2021)](https://annals.math.princeton.edu/2021/193-2/p04) | 초록 확인 |
| 2022 | Duan, Wu, Zhou가 비대칭 해싱을 도입해 $\omega < 2.371866$으로 낮췄고, 같은 해 Google DeepMind의 AlphaTensor는 강화학습으로 소규모 행렬 곱셈 알고리즘을 개선했다. | [Duan, Wu & Zhou, arXiv:2210.10173 (2022)](https://arxiv.org/abs/2210.10173) / [Fawzi et al., *Nature* (2022)](https://doi.org/10.1038/s41586-022-05172-4) | 초록 확인 / 2차 출처 |
| 2023–2024 | Williams, Xu, Xu, Zhou가 $\omega \le 2.371552$(2023/SODA 2024)를, Alman, Duan, Williams, Xu, Xu, Zhou가 비대칭성을 확장해 $\omega < 2.371339$(2024/SODA 2025)를 달성했다. | [Williams et al., arXiv:2307.07970](https://arxiv.org/abs/2307.07970) / [Alman et al., arXiv:2404.16349](https://arxiv.org/abs/2404.16349) | 초록 확인 |
| 2025 | Google DeepMind의 AlphaEvolve가 $4 \times 4$ 복소 행렬 곱셈을 스칼라 곱셈 48회로 수행하는 알고리즘을 발견해 1969년 Strassen의 49회 기록을 56년 만에 경신했다. | [Novikov et al., arXiv:2506.13131 (2025)](https://arxiv.org/abs/2506.13131) | 초록 확인 |
| 2026 | 8월 Dupont, Alman, Vassilevska Williams 등 공동 연구팀이 현대 최적화와 AlphaEvolve를 결합해 레이저 기법 기반 행렬 곱셈 지수 상한을 $\omega < 2.371177$로 낮췄다. | [Dupont et al., arXiv:2608.16884 (2026)](https://arxiv.org/abs/2608.16884) | 초록 확인 |
| 2026 | 9–11월 OpenAI가 `openai/math` 저장소에 다중 테이프 튜링 기계의 정수 곱셈을 $n(1+\log n)^{1/2+o(1)}$ 시간에 수행하고 Weak ETH 하에 $\Omega(n\sqrt{\log n})$ 하한을 증명한다는 프리프린트와 Lean 형식화를 공개했다(11월 24일판). | [OpenAI, *The logarithmic exponent of integer multiplication on tapes* (2026)](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026) | 초록 확인 |
| 2026 | 10–11월 OpenAI가 모든 체 위 형식 산술 회로에서 정사각 행렬 곱셈 지수가 정확히 $\omega = 9/4 = 2.25$이며 $n \ge 2$에 대해 최소 $\lceil n^{9/4}/2\rceil$개의 비스칼라 곱셈·나눗셈 게이트가 필요하다는 프리프린트와 Lean 형식화를 공개했다(11월 24일판). | [OpenAI, *The matrix multiplication exponent is nine fourths* (2026)](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) | 초록 확인 |

## 2026년 12월 현재

동료 심사를 통과한 기존 학계 결과만 기준으로 보면, 정수 곱셈은 2021년 Harvey–van der Hoeven의 $O(n \log n)$으로 원서의 $O(n \log n \log\log n)$을 넘어섰고, 행렬 곱셈 지수는 레이저 기법과 최적화 결합을 통해 $\omega < 2.371177$까지 내려왔다. 소규모 행렬에서도 2025년 AlphaEvolve가 $4 \times 4$ 복소 행렬에서 Strassen의 49회 곱셈을 48회로 줄였다.

여기에 2026년 11월 24일 OpenAI가 공개한 두 프리프린트는 원서가 제기한 두 문제의 한계를 모두 새로 주장한다. 하나는 다중 테이프 튜링 기계의 정수 곱셈이 $n(\log n)^{1/2+o(1)}$까지 내려가며(Weak ETH 하에 로그 지수 하한도 $1/2$), 다른 하나는 모든 체 위 형식 산술 회로에서 행렬 곱셈 지수가 정확히 $\omega = 9/4$로 고정되어 $n^2$에 도달할 수 없다는 주장이다. 두 저장소에는 나눗셈 없는 회로 등을 다루는 Lean 형식화가 함께 실려 있으나, OpenAI 스스로 이 문서를 동료 심사 전 원시 연구 자료(raw research data)로 규정하고 있으며 2026년 12월 현재 수학계의 독립적 전면 검증이 진행 중이다.
