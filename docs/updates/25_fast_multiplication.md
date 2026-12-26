# 25장. 빠른 곱셈 (Fast Multiplication)

- 원서: 25장, 167–173쪽 (1993년판)
- 상태: 기록 경신, 검증 중
- 한 줄 요약: 정수 곱셈은 $O(n \log n)$에 도달했다. 행렬 곱셈 지수는 상한 2.25에 이어 하한도 2.25라는 주장이 나와 검증 중이다.

## 원서의 말

원서는 두 가지 곱셈이 얼마나 빨라질 수 있는지 다룬다. 첫째는 $n$비트 정수 두 개의 곱셈이다. 초등학교 방식의 $O(n^2)$에서 Karatsuba와 Ofman(1962)의 $O(n^{1.59})$을 거쳐 Schönhage와 Strassen(1971)의 $O(n \log n \log\log n)$까지 내려왔다고 설명한다. 이 속도가 "아마 이룰 수 없을" 목표인 $O(n)$에 아주 가깝다고 적는다(168–170쪽).

둘째는 $n \times n$ 행렬 두 개의 곱셈이다. Strassen(1969)의 $O(n^{2.81})$에 이어 1979년에 나온 Schönhage의 $O(n^{2.73})$과 Pan의 $O(n^{2.61})$을 소개한다(171–172쪽). 이 기록이 최선인지 묻고 $O(n^{2.55})$이 가능할지도 모른다는 소문을 전한다. 적어도 $n^2$번은 필요하다고 하면서, 진짜 하한이 $n^2$보다 얼마나 높은지는 질문으로 남긴다(172쪽). 정수나 행렬을 둘이 아니라 셋으로 나누면 더 나은지도 연습 문제로 묻는다(173쪽 문제 3).

행렬 곱셈의 이 숫자들은 1993년에도 옛 기록이었다. [Pan이 정리한 연표](https://arxiv.org/abs/1804.04102)에는 1979년의 기록이 Schönhage 2.548, Pan 2.522로 나와 원서의 2.73, 2.61과도 다르다. 소문이라던 2.55는 이미 나온 결과였다. 1990년에는 Coppersmith와 Winograd가 2.376까지 낮췄다.

## 연도별 변화 (1993–2026)

### 정수 곱셈

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2007 | Fürer가 $O(n \log n \cdot 2^{O(\log^* n)})$ 시간의 알고리즘을 발표해 36년 만에 기록을 깼다(학술지판은 2009년). $\log^* n$은 로그를 몇 번 거듭해야 1 이하가 되는지 센 값으로, 거의 커지지 않는다. | [Fürer, *SIAM J. Comput.* (2009)](https://doi.org/10.1137/070711761) | 초록 확인 |
| 2019 | Afshani 등이 조건이 붙은 하한을 증명했다. 네트워크 코딩 추측이 참이면 상수 차수 불 회로로 $n$비트 정수를 곱하는 데 $\Omega(n \log n)$ 크기가 필요하다. 그런데 2026년 10월 두 연구팀이 이 추측의 반례를 찾았다고 발표했다. 맞다면 이 하한은 전제를 잃는다. | [Afshani 등, arXiv:1902.10935 (2019)](https://arxiv.org/abs/1902.10935) / 반례: [Braverman & He, arXiv:2610.10108](https://arxiv.org/abs/2610.10108), [Zhang 등, arXiv:2610.09367](https://arxiv.org/abs/2610.09367) | 초록 확인 |
| 2019 | Harvey와 van der Hoeven이 정수 곱셈의 $O(n \log n)$ 알고리즘을 공개했다(2021년 학술지 게재). 1971년에 Schönhage와 Strassen이 추측한 속도다. 원서 170쪽의 $\log\log n$이 사라졌다. | [Harvey & van der Hoeven, *Ann. Math.* (2021)](https://annals.math.princeton.edu/2021/193-2/p04) | 초록 확인 |
| 2026 | 10월 6일 OpenAI가 $O(n(\log n)^{1-\kappa})$ 알고리즘을 공개했다(문서 날짜 9월 23일). $\kappa = 2^{-182}$로 아주 작지만, $n \log n$이 최선이라는 1971년 추측과 어긋난다. 같은 달 Cui, Liu, Woodruff가 더 단순한 방법으로 $\kappa = 2^{-46}$을 얻고 Lean 증명을 붙였다. 검증 중이다. Lean은 증명을 기계로 검사하는 프로그램이다. | [OpenAI (2026)](https://github.com/openai/math/tree/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026) / [Cui, Liu & Woodruff (2026)](https://github.com/lockqueue/intmul) | 초록 확인 |
| 2026 | 11월 24일 OpenAI가 $n(1+\log n)^{1/2+o(1)}$ 시간의 알고리즘을 공개했다. 3-SAT이 충분히 어렵다는 가정(Weak ETH) 아래에서는 $\Omega(n\sqrt{\log n})$ 시간이 필요하다고도 주장했다. 검증 중이다. | [OpenAI (2026)](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026) | 초록 확인 |

### 행렬 곱셈

행렬 곱셈 지수 $\omega$는 $n \times n$ 행렬을 곱하는 데 연산이 대략 $n^\omega$번 든다는 뜻이다. 작을수록 빠르다.

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2010–2012 | Stothers가 학위논문에서 $\omega < 2.3737$을, Vassilevska Williams가 $\omega < 2.372873$을 얻었다. 1990년 기록을 20년 만에 넘었다. | [Vassilevska Williams, *STOC* (2012) 확장판](https://people.csail.mit.edu/virgi/matrixmult-f.pdf) | 원문 확인 |
| 2014 | Le Gall이 볼록 최적화를 써서 $\omega < 2.3728639$를 얻었다. | [Le Gall, arXiv:1401.7714 (2014)](https://arxiv.org/abs/1401.7714) | 초록 확인 |
| 2020 | Alman과 Vassilevska Williams가 기존 분석법인 레이저 기법(laser method)을 다듬어 $\omega < 2.37286$을 얻었다. | [Alman & Vassilevska Williams, arXiv:2010.05846 (2020)](https://arxiv.org/abs/2010.05846) | 초록 확인 |
| 2022 | Duan, Wu, Zhou가 비대칭 해싱으로 $\omega < 2.371866$을 얻었다. | [Duan, Wu & Zhou, arXiv:2210.10173 (2022)](https://arxiv.org/abs/2210.10173) | 초록 확인 |
| 2022 | Google DeepMind의 AlphaTensor가 강화학습으로 작은 행렬의 곱셈법을 찾았다. 유한체의 $4 \times 4$ 행렬에서는 Strassen의 방법을 두 번 쓰는 것보다 곱셈이 적다. | [Fawzi 등, *Nature* (2022)](https://doi.org/10.1038/s41586-022-05172-4) | 초록 확인 |
| 2023–2024 | Vassilevska Williams 등이 $\omega \le 2.371552$(2023)를, Alman 등이 $\omega < 2.371339$(2024)를 얻었다. | [Vassilevska Williams 등, arXiv:2307.07970](https://arxiv.org/abs/2307.07970) / [Alman 등, arXiv:2404.16349v2](https://arxiv.org/abs/2404.16349v2) | 초록 확인 |
| 2025 | Google DeepMind의 AlphaEvolve가 $4 \times 4$ 복소 행렬을 스칼라 곱셈 48번으로 곱하는 방법을 찾았다. Strassen의 방법을 두 번 쓰면 49번이다. | [Novikov 등, arXiv:2506.13131 (2025)](https://arxiv.org/abs/2506.13131) | 초록 확인 |
| 2026 | 8월 17일 Dupont 등이 AlphaEvolve로 최적화 계산을 개선해 $\omega < 2.371177$을 얻었다. 10월 6일에는 Zadeh가 $\omega < 2.37115924$까지 낮췄다. Zadeh는 결과를 검사하는 프로그램도 공개했다. 둘 다 기존 방법을 다듬은 기록이다. | [Dupont 등, arXiv:2608.16884](https://arxiv.org/abs/2608.16884) / [Zadeh, arXiv:2610.10593](https://arxiv.org/abs/2610.10593) | 초록 확인 |
| 2026 | 10월 1일 Rudich와 Rousseau가 정수 계수로 $3 \times 3$씩 나누는 재귀 방법은 Strassen의 $2 \times 2$ 방법을 이길 수 없다는 증명을 Lean과 함께 공개했다. 12월 12일에는 Tomar가 합류한 후속 논문에서 $\mathbb{F}_2$와 정수 위 $3 \times 3$ 행렬 곱셈에 필요한 곱셈 횟수가 정확히 23번(1976년 Laderman 알고리즘이 최적)임을 Lean 4 형식화와 함께 발표했다(검증 중). 173쪽 문제 3에서 행렬을 물은 부분의 답이다. | [Rudich & Rousseau, arXiv:2610.01639](https://arxiv.org/abs/2610.01639) / [Tomar, Rousseau & Rudich, arXiv:2612.19539](https://arxiv.org/abs/2612.19539) | 초록 확인 |
| 2026 | **상한.** 10월 6일 OpenAI가 복소수 행렬에서 $\omega \le 9/4 = 2.25$라는 증명을 공개했다(문서 날짜 10월 2일). | [OpenAI (2026)](https://github.com/openai/math/tree/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026) | 원문 확인 |
| 2026 | 10–11월 다른 연구자들이 상한 9/4를 다시 증명했다. Pass는 알고리즘을 직접 만드는 증명을 썼다. Amanov 등과 Doğan 등은 복소수뿐 아니라 모든 체(사칙연산이 되는 수 체계)에서 성립함을 보였다. | [Pass, arXiv:2610.28627](https://arxiv.org/abs/2610.28627) / [Amanov 등, arXiv:2610.30054](https://arxiv.org/abs/2610.30054) / [Doğan 등, arXiv:2611.09716](https://arxiv.org/abs/2611.09716) | 초록 확인 |
| 2026 | **하한.** 11월 24일 OpenAI가 모든 체에서 $\omega \ge 9/4$도 성립한다고 주장했다. 상한과 합치면 $\omega$는 정확히 9/4다. 172쪽의 마지막 질문에 답하는 결과이며 검증 중이다. | [OpenAI (2026)](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) | 초록 확인 |

## 2026년 12월 현재

동료 심사를 거친 정수 곱셈의 최고 기록은 2021년의 $O(n \log n)$이다. 행렬 곱셈 지수는 2026년에 상한이 2.25로 내려왔고, 2.25가 최솟값이라는 증명도 공개되었다. 2026년의 결과는 모두 프리프린트이며, OpenAI도 자기 문서를 두고 다듬은 논문이 아니라 가공하지 않은 연구 자료로 보아 달라고 적었다. 지금까지 확인된 범위는 다음과 같다.

- **상한 $\omega \le 9/4$**: OpenAI의 Lean 증명이 있고, 다른 연구자들이 쓴 증명도 여럿 나왔다.
- **하한 $\omega \ge 9/4$**: OpenAI의 [Lean 증명](https://github.com/openai/math/blob/main/lean/docs/379.md)이 있다. 나눗셈을 허용해도 지수는 같다는 것까지 증명했다. 한 개인이 이 Lean 파일을 [직접 빌드해](https://lilting.ch/en/articles/matrix-multiplication-exponent-nine-fourths-openai) 통과하는 것을 확인했다. 12월 16일에는 공개 Lean 라이브러리 cslib-frontier도 OpenAI의 증명 파일 일부를 가져와 [같은 결론을 확인했다](https://github.com/cslib-community/cslib-frontier/pull/17737). OpenAI의 파일에 기대지 않고 다른 연구자가 따로 쓴 증명은 찾지 못했다. 12월 1일 [Scientific American](https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/)은 수학자들이 아직 증명을 다 이해하고 검증하지 못했다고 전했다.
- **모든 $n \ge 2$에서 곱셈과 나눗셈이 $\lceil n^{9/4}/2\rceil$번 이상 필요하다는 주장**: 논문에만 있고 Lean으로 확인되지 않았다.
- **$n \log n$보다 빠른 정수 곱셈**: OpenAI의 [Lean 증명](https://github.com/openai/math/blob/main/lean/docs/109.md)과 Cui 등의 별도 Lean 증명이 있다. $O(n \log n)$ 알고리즘을 만든 Harvey는 10월 20일에 9월판 문서를 두고, 세부는 대부분 확인하지 않았지만 [그럴듯하다고 썼다](https://web.maths.unsw.edu.au/~davidharvey/research/subnlogn.pdf).

이 기록들은 $n$이 아주 클 때의 이론이다. 실제 곱셈 프로그램이 그만큼 빨라진다는 말은 아니다.
