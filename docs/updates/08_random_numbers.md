# 8장. 난수 (Random Numbers)

- 원서: 8장, 49–55쪽 (1993년판)
- 상태: 전제 바뀜, 진전
- 한 줄 요약: 원서는 진짜 난수를 제너 다이오드에 맡겼다. 이제는 벨 부등식 실험으로 장치를 믿지 않고도 난수를 보증할 수 있다.

## 원서의 말

원서는 현대 컴퓨터 언어의 난수 생성기 중 상당수가 선형 합동법(LCG, $x_{n+1} = (k \cdot x_n + c) \bmod m$)을 쓴다고 설명한다. 매개변수에 따라 주기가 크게 달라지는 예도 보여 준다(49–51쪽). 로지스틱 사상 같은 혼돈 수식도 소개하지만, 프로그램으로 만든 수열은 언제나 의사난수(pseudorandom)일 뿐이라고 적는다(51쪽).

이어 채이틴-콜모고로프(Chaitin-Kolmogorov) 이론으로 유한 수열의 무작위성을 가장 짧은 프로그램의 길이로 정의한다. 대부분의 수열이 무작위인데도 특정한 긴 수열이 무작위임을 증명하는 일반 절차는 없다고 설명한다(51–53쪽). 마지막으로 진짜 난수를 만드는 장치로 역전압을 건 제너 다이오드의 잡음 회로를 든다. 이 회로가 만드는 수열이 무작위가 아니라면 현대 양자역학이 곤란해진다고 적는다(53–54쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | Makoto Matsumoto와 Takuji Nishimura가 주기 $2^{19937}-1$의 Mersenne Twister(MT19937)를 논문으로 발표했다. Python은 2.3판(2003)부터 이를 기본 생성기로 쓴다. | [공식 논문 목록](https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ARTICLES/earticles.html) · [Python 2.3](https://docs.python.org/3/whatsnew/2.3.html) | 원문 확인 |
| 2002 | Cristian S. Calude 등 세 사람이 채이틴 상수 $\Omega$ 하나의 첫 64비트를 정확히 구했다. $\Omega$는 무작위로 고른 프로그램이 멈출 확률이고, 전체 값은 계산할 수 없다. | [Calude et al., arXiv:nlin/0112022](https://arxiv.org/abs/nlin/0112022) | 원문 확인 |
| 2007 | Pierre L'Ecuyer와 Richard Simard가 난수 생성기의 통계 검사 모음 TestU01을 발표했다. 널리 쓰이는 생성기들을 검사한 결과도 실었다. | [L'Ecuyer & Simard, TestU01 공식 페이지](https://simul.iro.umontreal.ca/testu01/tu01.html) | 원문 확인 |
| 2010 | Stefano Pironio 등이 벨 부등식(양자 상관이 아니면 넘을 수 없는 한계)이 깨지는 현상을 이용해 난수의 무작위성을 보증하는 실험을 했다. 장치 내부를 믿지 않아도 된다. 난수 42개를 99% 신뢰도로 얻었다. | [Pironio et al., Nature 2010](https://www.nature.com/articles/nature09008) · [arXiv:0911.3427](https://arxiv.org/abs/0911.3427) | 초록 확인 |
| 2014 | Melissa O'Neill이 상태가 작고 통계 품질이 좋은 PCG 계열을 제안했다. 그중 PCG64가 뒤에 NumPy의 기본 생성기가 되었다. | [O'Neill, PCG 공식 페이지](https://www.pcg-random.org/paper.html) · [NumPy 문서](https://numpy.org/doc/stable/reference/random/index.html) | 원문 확인 |
| 2015 | NIST가 암호용 난수 표준 SP 800-90A를 고치면서 Dual_EC_DRBG를 뺐다. 공격자가 출력을 예측할 수 있는 약점이 있다는 우려가 컸다. | [NIST 발표](https://www.nist.gov/news-events/news/2015/06/nist-revises-key-computer-security-publication-random-number-generation) · [NIST SP 800-90A Rev. 1](https://csrc.nist.gov/pubs/sp/800/90/a/r1/final) | 원문 확인 |
| 2018 | David Blackman과 Sebastiano Vigna가 몇백 비트의 메모리만 쓰는 빠른 생성기 `xoshiro`/`xoroshiro` 계열을 제안했다. | [Blackman & Vigna, arXiv:1805.01407](https://arxiv.org/abs/1805.01407) | 초록 확인 |
| 2018 | Peter Bierhorst 등이 허점 없는(loophole-free) 벨 실험으로 난수를 만들었다. 신호가 빛보다 빨리 갈 수 없다는 전제로 난수를 예측할 수 없음을 보증한다. | [Bierhorst et al., Nature 2018](https://www.nature.com/articles/s41586-018-0019-0) · [arXiv:1803.06219](https://arxiv.org/abs/1803.06219) | 초록 확인 |
| 2020 | Yanyi Liu와 Rafael Pass가 두 조건이 같음을 증명했다. 하나는 암호의 바탕인 일방향 함수(계산은 쉽고 거꾸로 풀기는 어려운 함수)가 있다는 것이다. 다른 하나는 시간을 제한한 콜모고로프 복잡도 $K^t$를 계산하기가 평균적으로도 어렵다는 것이다. | [Liu & Pass, arXiv:2009.11514](https://arxiv.org/abs/2009.11514) | 초록 확인 |
| 2025 | Gautam A. Kavuri 등 NIST와 콜로라도대 연구진이 공개 양자 난수 서비스 CURBy를 *Nature*에 발표했다. 벨 실험으로 만든 난수의 추출 과정을 누구나 추적하고 확인할 수 있다. | [Kavuri et al., Nature 2025](https://www.nature.com/articles/s41586-025-09054-3) · [arXiv:2411.05247](https://arxiv.org/abs/2411.05247) | 원문 확인 |
| 2026 | Anatoly Kulikov 등이 질이 낮은 난수를 거의 완벽한 난수로 바꾸는 난수 증폭을 실험으로 해냈다. 초전도 회로로 허점 없는 벨 실험을 해, 약 54억 비트에서 약 4,500만 비트를 얻었다. 원래 난수의 치우침이 0.75%보다 작다는 조건이 붙는다. 양자 장치 없이는 할 수 없음이 증명된 일이다. | [Kulikov et al., Nature 2026](https://www.nature.com/articles/s41586-026-10521-8) · [arXiv:2412.17931](https://arxiv.org/abs/2412.17931) | 원문 확인 |

## 2026년 12월 현재

Python과 NumPy의 기본 생성기는 원서(49쪽)가 대표로 든 LCG가 아니라 Mersenne Twister와 PCG64다. 그래도 LCG가 사라진 것은 아니다. Java의 `Random` 클래스는 [지금도 LCG를 쓰고](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Random.html) 주기는 $2^{48}$이다. Python 문서는 Mersenne Twister를 [보안용으로 쓰지 말라고](https://docs.python.org/3/library/random.html) 하며 암호에는 운영체제가 주는 난수를 쓰도록 안내한다.

특정한 긴 수열이 무작위임을 증명하는 일반 절차가 없다는 한계(53쪽)는 그대로다. 수학 정리이므로 앞으로도 바뀌지 않는다. 원서가 따로 설명한 의사난수와 "가장 짧은 프로그램" 이론은 2020년의 결과로 서로 이어졌다.

원서(54쪽)의 제너 다이오드 난수를 쓰려면 장치가 설명대로 움직인다고 믿어야 한다. 벨 실험에서는 믿어야 할 것이 줄었다. 그래도 측정 방법을 고를 때 쓸 난수는 필요했는데, 2026년의 실험은 이 난수가 완벽하지 않아도 된다는 것을 보였다. 이 실험이 보증하는 것은 수열 자체가 아니라 수열을 만든 과정이다.
