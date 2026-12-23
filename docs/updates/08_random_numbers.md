# 8장. 난수 (Random Numbers)

- 원서: 8장, 49–55쪽 (1993년판)
- 상태: `전제 바뀜, 진전`
- 한 줄 요약: 선형 합동법은 Mersenne Twister·PCG·xoshiro와 암호학적 CSPRNG으로 대체되었고, 제너 다이오드 잡음에 의존하던 물리 난수는 벨 부등식으로 인증되는 공개 양자 난수 비콘(2025)으로 발전했다.

## 원서의 말

원서는 현대 컴퓨터 언어의 난수 생성기 중 상당수가 선형 합동법(LCG, $x_{n+1} = (k \cdot x_n + c) \bmod m$)을 사용한다고 설명하며 매개변수 선택에 민감한 주기 한계를 보인다(49–51쪽). 로지스틱 사상 같은 혼돈 수식도 소개하지만, 프로그램으로 만든 수열은 언제나 의사난수(pseudorandom)일 뿐이라고 적는다(51쪽).

이어 채이틴-콜모고로프(Chaitin-Kolmogorov) 이론을 도입해 유한 수열의 무작위성을 최단 프로그램 길이로 정의하고, 대부분의 수열이 무작위임에도 특정 긴 수열이 무작위임을 증명하는 일반 절차는 존재할 수 없다는 채이틴 불완전성 정리를 설명한다(51–53쪽). 마지막으로 진난수 생성 장치로 역전압 제너 다이오드의 전자 열잡음 회로를 제시하며, "이 수열이 무작위가 아니라면 현대 양자역학이 곤란해진다"고 적는다(53–54쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | Makoto Matsumoto와 Takuji Nishimura가 주기 $2^{19937}-1$의 Mersenne Twister(MT19937)를 발표해, 단순 LCG를 대체하며 Python·C++·MATLAB 등 주요 언어와 수치 환경의 사실상 표준 PRNG가 되었다. | [Matsumoto & Nishimura, ACM TOMACS 1998 / 공식 논문 목록](https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ARTICLES/earticles.html) | 원문 확인 |
| 2002 | Cristian S. Calude, Michael J. Dinneen, Chi-Kou Shu가 특정 보편 자기구분(self-delimiting) 기계에 대해 채이틴 상수 $\Omega$의 첫 64비트를 계산·증명했다. | [Calude et al., arXiv:nlin/0112022](https://arxiv.org/abs/nlin/0112022) | 초록 확인 |
| 2007 | Pierre L'Ecuyer와 Richard Simard가 통계 검증 스위트 TestU01을 발표해, 기존 LCG와 초기 PRNG들의 구조적 결함을 체계적으로 판별하는 표준 검증 기준을 세웠다. | [L'Ecuyer & Simard, TestU01 공식 페이지](https://simul.iro.umontreal.ca/testu01/tu01.html) | 원문 확인 |
| 2010 | Stefano Pironio 등 연구팀이 벨 부등식 위반을 이용해 장치 내부를 신뢰하지 않고도 출력의 무작위성을 수학적으로 인증하는 장치 독립적 양자 난수 생성(DIQRNG)을 실험적으로 시연했다. | [Pironio et al., Nature 2010](https://www.nature.com/articles/nature09008) · [arXiv:0911.3427](https://arxiv.org/abs/0911.3427) | 초록 확인 |
| 2014–2015 | Melissa O'Neill이 작은 상태와 높은 통계 품질을 갖춘 PCG 계열을 제안했고(2014, 이후 NumPy 기본 생성기 PCG64로 채택), NIST는 암호학적 난수 표준 SP 800-90A Rev. 1(2015)에서 백도어 의혹이 제기된 Dual_EC_DRBG를 삭제했다. | [O'Neill, PCG 공식 페이지](https://www.pcg-random.org/paper.html) · [NIST SP 800-90A Rev. 1](https://csrc.nist.gov/pubs/sp/800/90/a/r1/final) | 원문 확인 |
| 2018 | David Blackman과 Sebastiano Vigna가 초고속 비암호화 PRNG인 `xoshiro`/`xoroshiro` 계열을 제안했고, Peter Bierhorst·NIST 연구팀은 초광속 신호 불가능성에 기반한 허점 없는(loophole-free) 벨 테스트로 인증 양자 난수 생성을 구현했다. | [Blackman & Vigna, arXiv:1805.01407](https://arxiv.org/abs/1805.01407) · [Bierhorst et al., Nature 2018](https://www.nature.com/articles/s41586-018-0019-0) | 초록 확인 |
| 2020 | Yanyi Liu와 Rafael Pass가 다항 시간 제한 콜모고로프 복잡도($K^t$)의 평균 사례 난이도가 현대 대칭키 암호의 토대인 일방향 함수(OWF) 존재성과 동치임을 증명했다. | [Liu & Pass, arXiv:2009.11514](https://arxiv.org/abs/2009.11514) | 초록 확인 |
| 2025 | Gautam A. Kavuri와 NIST·콜로라도대(CU Boulder) 연구팀이 허점 없는 벨 테스트와 분산 해시 체인(Twine)을 결합해 누구나 감사·검증할 수 있는 공개 양자 난수 비콘 CURBy를 *Nature*에 발표하고 가동했다. | [Kavuri et al., Nature 2025](https://www.nature.com/articles/s41586-025-09054-3) · [arXiv:2411.05247](https://arxiv.org/abs/2411.05247) | 초록 확인 |

## 2026년 12월 현재

원서(49쪽)가 대표 예시로 든 LCG는 통계적 결함과 상태 예측 가능성 때문에 현대 프로그래밍 언어와 과학 계산의 기본 생성기 자리에서 물러났다. 일반 시뮬레이션에서는 PCG·xoshiro·Mersenne Twister 계열이, 보안·암호 영역에서는 NIST SP 800-90A 기반 CSPRNG과 OS 엔트로피 풀·CPU 하드웨어 명령어가 용도를 엄격히 나누어 사용된다.

채이틴-콜모고로프 무작위성의 증명 불가능성(53쪽)은 불변의 수학적 한계로 남아 있다. 다만 시간 제한 콜모고로프 복잡도($K^t$)가 일방향 함수 존재성과 동치임이 밝혀지며(2020), 알고리즘적 무작위성은 이론 암호학의 핵심 토대와 직접 연결되었다.

원서(54쪽)가 "양자역학이 틀리지 않는 한 무작위"라고 표현한 물리 난수는 제너 다이오드 잡음처럼 장치의 물리 모델을 신뢰해야 하는 단계를 넘어섰다. 2010년 이후 벨 부등식 위반으로 장치 내부를 믿지 않고도 무작위성을 인증하고(2018년 허점 제거), 2025년에는 그 출력을 누구나 추적·감사할 수 있는 공개 양자 난수 비콘 서비스로 실현되었다.
