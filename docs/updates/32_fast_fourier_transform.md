# 32장. 고속 푸리에 변환 (The Fast Fourier Transform)

- 원서: 32장, 216–222쪽 (1993년판)
- 상태: 기록 경신, 검증 중
- 한 줄 요약: FFT의 $n \log n$ 앞에 붙는 상수가 줄었다. 2026년에는 $n \log n$보다 적은 연산으로 계산할 수 있다는 주장이 나와 검증 중이다.

## 원서의 말

원서는 길이 $n$인 벡터의 이산 푸리에 변환(DFT)을 곧이곧대로 계산하면 $n^2$번 정도의 연산이 든다고 설명한다. 1965년 Cooley와 Tukey의 고속 푸리에 변환(FFT)은 분할 정복으로 이를 $n \log n$번 정도로 줄였다(218–219쪽). $n$이 2의 거듭제곱이 아니면 0 같은 값을 채워 길이를 맞춘다고 적는다(220쪽). 응용으로는 이미지 처리, 두 다항식의 곱셈 $a(x)\cdot b(x) = F^{-1}(F(a)\cdot F(b))$, 공학, 의학, 지질학 자료 처리를 든다(221쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Coppersmith가 길이 $N = 2^L$인 양자 푸리에 변환을 양자 연산 $L^2$번 정도로 하는 방법을 내놓았다. 오차를 조금 허용하면 연산이 더 적게 든다. Shor의 소인수분해 알고리즘에 쓰려고 만들었다. 결과가 양자 상태로 남으므로 FFT처럼 값 $N$개를 모두 읽어 낼 수는 없다. | [Coppersmith, arXiv:quant-ph/0201067 (1994년 보고서, 2002년 공개)](https://arxiv.org/abs/quant-ph/0201067) | 원문 확인 |
| 1997–2005 | Frigo와 Johnson이 FFTW 라이브러리를 만들었다. 실행하는 컴퓨터에 맞춰 계산 순서를 고르고, 소수를 포함한 모든 길이 $n$을 $O(n \log n)$에 처리한다. 220쪽처럼 길이를 2의 거듭제곱으로 맞출 필요가 없다. | [Frigo & Johnson, *Proc. IEEE* (2005)](https://www.fftw.org/fftw-paper-ieee.pdf) | 원문 확인 |
| 2004 | van der Hoeven이 절단 푸리에 변환을 발표했다. 다항식 곱셈(221쪽)에서 길이가 2의 거듭제곱을 막 넘을 때 0을 채우느라(220쪽) 연산이 두 배로 뛰는 문제를 없앤다. | [van der Hoeven, *ISSAC* (2004)](https://doi.org/10.1145/1005285.1005327) | 2차 출처 |
| 2007 | Johnson과 Frigo가 길이 $N=2^m$인 DFT의 실수 연산 수를 약 $\frac{34}{9} N \log_2 N$으로 줄이는 간단한 방법을 발표했다. 1968년 Yavne의 $4 N \log_2 N$보다 약 6% 적고, 2004년 Van Buskirk가 먼저 세운 기록과 같다. | [Johnson & Frigo, *IEEE Trans. Signal Process.* (2007)](https://www.fftw.org/newsplit.pdf) | 원문 확인 |
| 2012 | Hassanieh 등이 희소 FFT를 발표했다. 0이 아닌 주파수 성분이 $k$개뿐이면 $O(k \log n)$에 계산하고, 일반 신호는 $O(k \log n \log(n/k))$에 근삿값을 구한다. | [Hassanieh 등, arXiv:1201.2501 (2012)](https://arxiv.org/abs/1201.2501) | 초록 확인 |
| 2022 | Alman과 Rao가 연산 수의 상수를 $\frac{15}{4} = 3.75$로 낮췄다. 218쪽의 Cooley와 Tukey 방법은 이 상수가 5다. | [Alman & Rao, arXiv:2211.06459 (2022)](https://arxiv.org/abs/2211.06459) | 초록 확인 |
| 2026 | 10월 6일 OpenAI가 DFT를 $O(n(\log n)^{1-\delta})$번의 연산으로 계산한다는 프리프린트를 공개했다(문서 날짜 9월 25일). $\delta = 10^{-13}$이다. 이어 다른 연구자들이 $\delta$를 0.003쯤으로 키우고 Lean 증명을 붙였다. 검증 중이다. | [OpenAI의 결과와 Lean 범위 (2026)](https://github.com/openai/math/blob/main/lean/docs/130.md) / [Yao & Liu, arXiv:2611.01257 (2026)](https://arxiv.org/abs/2611.01257) | 초록 확인 |
| 2026 | 11월 24일 OpenAI가 DFT에 필요한 최소 연산이 $N(\log N)^{1/2+o(1)}$번이라는 프리프린트를 공개했다. 더 빠른 방법이 있다는 상한과 $\Omega(N\sqrt{\log N})$번은 필요하다는 하한을 함께 주장한다. 다항식 곱셈의 로그 지수도 같다고 한다. 검증 중이다. | [OpenAI, *The logarithmic exponent of finite Fourier transforms* (2026)](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026) | 초록 확인 |
| 2026 | 12월에는 양자 푸리에 변환(1994년 Coppersmith 항목)의 게이트 수 한계를 둘러싼 논문 두 편이 나왔다. Dong과 Fan(12월 13일)은 Weak #ETH 가정 아래 정확한 $n$-큐비트 QFT에 $\Omega(n\sqrt{\log n})$개의 2-큐비트 게이트가 필요하다고 주장했다. 반대로 Mele, Eisert, Bittel(12월 21일)은 오차를 허용하는 근사 QFT를 적응형 회로로 점근적 최적인 $\Theta(n)$개 연산에 구현하는 방법을 발표했다. 둘 다 동료 심사 전이다(검증 중). | [Dong & Fan, arXiv:2612.20597](https://arxiv.org/abs/2612.20597) / [Mele, Eisert & Bittel, arXiv:2612.35432](https://arxiv.org/abs/2612.35432) | 초록 확인 |

## 2026년 12월 현재

실제로 쓰는 FFT는 여전히 $n \log n$ 방법이다. 길이를 2의 거듭제곱으로 맞춰야 한다는 제약은 FFTW 같은 라이브러리에서 사라졌고, 주파수 성분이 몇 개뿐인 신호는 희소 FFT로 더 빨리 계산한다.

$n \log n$보다 적은 연산으로 계산한다는 2026년의 결과는 곱하는 계수의 크기에 제한이 없는 정확한 계산을 가정한다. 계수의 크기를 1 이하로 묶으면 $\frac{1}{2} N \log_2 N$번의 덧셈이 필요하다는 1973년 Morgenstern의 하한이 있지만 두 결과는 모순되지 않는다. OpenAI는 DFT의 상한과 하한에 [Lean 증명](https://github.com/openai/math/blob/main/lean/docs/379.md)을 붙였지만 다항식 곱셈은 상한만 Lean으로 확인했다. 한 개인이 DFT의 Lean 파일을 [직접 빌드해](https://lilting.ch/en/articles/finite-fourier-transform-logarithmic-exponent-openai) 통과를 확인했다. 동료 심사는 아직 거치지 않았다.
