# 50장. 소수 판별 (Detecting Primes)

- 원서: 50장, 335–338쪽 (1993년판)
- 상태: `풀림, 기록 경신`
- 한 줄 요약: 원서가 미해결이라 한 다항 시간 결정적 소수 판별 문제는 2002년 AKS 알고리즘으로 완전히 풀렸고, 일반 수 소수 증명(ECPP 109,297자리)과 메르센 소수 기록(4,102만여 자리)도 크게 경신되었다.

## 원서의 말

원서는 "아무도 어떤 수가 소수인지 다항 시간 안에 판별하는 알고리즘을 고안하지 못했다(No one has yet devised an algorithm for deciding in polynomial time whether a number is prime)"고 선언하며, 입력 비트 길이 $\lceil \log n \rceil$의 다항식 단계 만에 소수 여부를 결정하는 알고리즘의 존재를 묻는다(335쪽). 당시 알려진 확정적 알고리즘은 $2^{400}$ 부근의 수조차 기다릴 수 없을 만큼 느리다고 적는다(335쪽).

대안으로 마이클 라빈(Michael O. Rabin)의 확률적 소수 판별법을 소개하며, $2^{400}-593$을 증인 400개로 시험해 $1-(1/2)^{400}$ 확률로 소수임을 몇 분 만에 판별한 사례와 $2^p-1$($p=1, \dots, 500$)에 대한 메르센 소수 실험을 제시한다(335–337쪽). 다만 확률적 판별 뒤에는 "정말로 소수인가?(is it really?)"라는 약간의 불안이 남는다고 덧붙인다(337쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2002–2004 | 아그라왈(Agrawal)·카얄(Kayal)·삭세나(Saxena)가 **AKS 소수 판별 알고리즘**("PRIMES is in P")을 발표해, 미증명 가설 없이 다항 시간 안에 소수 여부를 확정 판별하는 알고리즘의 존재를 증명했다(2002년 발표, 2004년 *Annals of Mathematics* 게재, 최종 $\tilde{O}((\log n)^{21/2})$). 원서 335쪽의 핵심 미해결 문제가 완전히 풀렸다. | [Agrawal, Kayal & Saxena, *PRIMES is in P* (Annals of Mathematics, 2004)](https://annals.math.princeton.edu/2004/160-2/p12) | 초록 확인 |
| 2015–2017 | 소렌슨(Sorenson)과 웹스터(Webster)가 처음 12개·13개 소수 밑에 대한 최소 강한 유사소수($\psi_{12}, \psi_{13}$)를 계산해(2015년 arXiv; 2017년 *Math. Comp.*), 실무에서 쓰이는 밀러-라빈 판별법이 64비트 정수 전체($< 2^{64}$)에 대해 고정된 소수 밑 12개만으로 완전히 결정적임을 확립했다. | [Sorenson & Webster, *Strong Pseudoprimes to Twelve Prime Bases* (arXiv:1509.00864)](https://arxiv.org/abs/1509.00864) | 초록 확인 |
| 2019 | 렌스트라(Lenstra)와 포머랜스(Pomerance)가 AKS 틀에서 원분 다항식 대신 가우스 주기(Gaussian periods)를 사용해 무조건적 결정적 소수 판별의 시간 복잡도를 $(\log n)^6 (2 + \log \log n)^c$로 개선했다(*J. Eur. Math. Soc.*, 2019). | [Lenstra & Pomerance, *Primality testing with Gaussian periods* (DOI:10.4171/JEMS/861)](https://doi.org/10.4171/JEMS/861) | 초록 확인 |
| 2024 | 분산 컴퓨팅 프로젝트 GIMPS에서 루크 듀랜트(Luke Durant)가 2024년 10월 12일 클라우드 GPU 군집을 활용해 52번째 알려진 메르센 소수 **$2^{136,279,841}-1$**(41,024,320자리)을 발견했다. 원서(337쪽)의 $p \le 500$ 실험을 아득히 넘어선 역대 최대 소수이며, 2026년 12월 현재도 최고 기록이다. | [GIMPS, *52nd Known Mersenne Prime Discovered*](https://www.mersenne.org/primes/press/M136279841.html), [GIMPS Known Mersenne Primes](https://www.mersenne.org/primes/) | 원문 확인 |
| 2025 | 앙게(Andreas Enge)와 언더우드(Paul Underwood)가 고속 타원곡선 소수 증명(`fastECPP` / `CM`)으로 특수 형태가 아닌 일반 109,297자리 수 $R(109297) = (10^{109297}-1)/9$의 엄밀한 소수 증명서를 완성했다(2025년 5월). 원서(335쪽)가 확정 판별을 기다릴 수 없다던 $2^{400}$(약 121자리)보다 900배 이상 긴 일반 수에 대해서도 오늘날 완전한 수학적 증명이 가능하다. | [PrimePages, *Elliptic Curve Primality Proof Top 20*](https://t5k.org/top20/page.php?id=27) | 원문 확인 |

## 2026년 12월 현재

원서 335쪽의 핵심 미해결 문제였던 "소수 판별이 다항 시간(P)에 속하는가"는 2002년 AKS 알고리즘으로 긍정 해결되었고, 2019년 렌스트라-포머랜스가 결정적 복잡도를 $\tilde{O}((\log n)^6)$까지 낮췄다. 원서가 확정 판별은 비현실적이라던 $2^{400}$ 수준의 수도 오늘날 ECPP로 순식간에 검증 가능한 소수 증명서를 만들 수 있으며, 일반 수 ECPP 기록은 10만 자리를 넘어섰다.

다만 실무 소프트웨어에서는 여전히 원서가 소개한 라빈(밀러-라빈) 확률적 판별법과 Baillie-PSW 판별법이 AKS보다 훨씬 빨라 표준으로 쓰인다. 64비트 범위에서는 소수 밑 12개로 오류 확률이 0인 결정적 판별이 가능하며, 암호용 대형 소수 생성에서도 라빈 계열 테스트를 거친 뒤 필요할 때만 ECPP 증명서를 붙이는 역할 분담이 자리잡았다.
