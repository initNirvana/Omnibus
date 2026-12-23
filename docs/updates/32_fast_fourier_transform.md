# 32장. 고속 푸리에 변환 (The Fast Fourier Transform)

- 원서: 32장, 216–222쪽 (1993년판)
- 상태: `기록 경신, 검증 중`
- 한 줄 요약: 실용·희소 영역에서 FFTW(1998–2005), 연산 상수 $34/9$ 기록(2007), 희소 FFT $O(k \log n)$(2012)이 나왔고, 2026년 11월에는 무제한 계수 선형 회로에서 DFT와 다항식 곱셈의 복잡도가 $N(\log N)^{1/2+o(1)}$이라는 OpenAI 프리프린트가 공개되어 검증 중이다.

## 원서의 말

원서는 길이 $n$ 벡터의 이산 푸리에 변환(DFT)을 직접 계산하면 $O(n^2)$ 연산이 들지만, 1965년 Cooley와 Tukey의 분할 정복 고속 푸리에 변환(FFT)은 $O(n \log n)$ 연산으로 이를 수행한다고 설명한다(217–219쪽). 입력 크기 $n$이 2의 거듭제곱이 아닐 때는 0을 채워(padding) 크기를 맞춘다고 적고(220쪽), 2차원 디지털 이미지 처리와 두 다항식의 곱셈 $a(x)\cdot b(x) = F^{-1}(F(a)\cdot F(b))$, 그리고 공학·의학·지질학 데이터 처리를 대표 응용으로 제시한다(221쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Don Coppersmith가 $N = 2^L$ 크기의 양자 푸리에 변환(QFT)을 $O((\log N)^2)$ 양자 게이트로 근사 구현하는 회로를 제안했고, 이는 Peter Shor의 양자 소인수분해 알고리즘의 핵심 부품이 되었다(2002년 arXiv 공개). | [Coppersmith, arXiv:quant-ph/0201067 (1994/2002)](https://arxiv.org/abs/quant-ph/0201067) | 초록 확인 |
| 1998–2005 | Frigo와 Johnson이 하드웨어 메모리 계층에 자동 적응하고 임의 크기 $n$(소수 길이 포함)에 대해 2의 거듭제곱 패딩 없이 $O(n \log n)$으로 동작하는 FFTW 라이브러리를 개발·체계화했다. | [Frigo & Johnson, *Proc. IEEE* (2005)](https://www.fftw.org/fftw-paper-ieee.pdf) | 2차 출처 |
| 2004 | Joris van der Hoeven이 절단 푸리에 변환(Truncated FFT)을 제안해, 다항식 곱셈(221쪽)에서 입력 크기가 2의 거듭제곱을 넘길 때 0 패딩(220쪽)으로 연산량이 두 배 뛰는 비효율을 없앴다. | [van der Hoeven, *ISSAC* (2004)](https://doi.org/10.1145/1005285.1005327) | 2차 출처 |
| 2007 | Johnson과 Frigo가 변형 분할 기수(modified split-radix) FFT로 길이 $N=2^m$ 복소 DFT의 실수 연산 수를 점근적으로 $\frac{34}{9} N \log_2 N$으로 낮춰 1968년 Yavne의 $4 N \log_2 N$ 기록을 39년 만에 경신했다. | [Johnson & Frigo, *IEEE Trans. Signal Process.* (2007)](https://www.fftw.org/newsplit.pdf) | 2차 출처 |
| 2012 | Hassanieh, Indyk, Katabi, Price가 주파수 성분이 $k$개로 희소한(sparse) 신호에 대해 표준 FFT의 $O(n \log n)$을 깨고 $O(k \log n)$(정확 $k$-희소) 및 $O(k \log n \log(n/k))$(일반 신호) 시간에 계산하는 희소 FFT(sFFT)를 발표했다. | [Hassanieh et al., arXiv:1201.2501 / *STOC* (2012)](https://arxiv.org/abs/1201.2501) | 초록 확인 |
| 2026 | 9월 25일 OpenAI가 무제한 계수를 허용하는 정확 복소 산술 모형에서 $O(n(\log n)^{1-\delta})$ DFT 프리프린트를 낸 데 이어, 11월 24일에는 유한 아벨 군(크기 $N$)의 푸리에 변환과 형식 다항식 곱셈의 이진 선형 게이트 최소 수가 모두 $N(\log N)^{1/2+o(1)}$(상한 $O_\varepsilon(N(\log N)^{1/2+\varepsilon})$, 하한 $\Omega(N\sqrt{\log N})$)이라는 프리프린트와 Lean 형식화를 공개했다. | [OpenAI, *The logarithmic exponent of finite Fourier transforms* (2026)](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026) | 초록 확인 |

## 2026년 12월 현재

실용 컴퓨팅과 수치 신호 처리에서 FFT는 원서의 2의 거듭제곱 패딩 가정(220쪽)을 넘어 FFTW·절단 FFT로 임의 크기에 대응하게 되었고, 주파수 영역이 희소한 대규모 신호에서는 희소 FFT가 $O(n \log n)$ 대신 $O(k \log n)$으로 동작한다. 부동소수점 수치 안정성이 요구되는 유계 계수 모형에서는 1973년 Morgenstern의 $\Omega(n \log n)$ 하한이 여전히 유효하며, 변형 분할 기수 FFT의 $\frac{34}{9}N\log_2 N$ 같은 상수 계수 최적화와 하드웨어 적응형 구현이 표준이다.

이론 계산복잡도 측면에서는 2026년 9–11월 OpenAI가 계수 크기 제한이 없는 정확 선형 회로에서 DFT와 다항식 곱셈의 로그 지수가 $1$이 아니라 $1/2$($N(\log N)^{1/2+o(1)}$)이라고 주장하는 프리프린트와 Lean 형식화를 공개했다. 다만 이 구성은 수치적으로 극도로 불안정해 실용 FFT를 대체하지 못하며, 이론 결과 자체도 2026년 12월 현재 학계의 독립적 동료 심사가 진행 중이다.
