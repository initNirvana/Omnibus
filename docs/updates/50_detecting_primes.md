# 50장. 소수 판별 (Detecting Primes)

- 원서: 50장, 335–338쪽 (1993년판)
- 상태: 풀림, 기록 경신
- 한 줄 요약: 소수를 다항 시간에 확실히 판별하는 방법을 아직 아무도 찾지 못했다던 원서의 첫 문장은 2002년 AKS 알고리즘이 나오면서 옛말이 되었다.

## 원서의 말

원서는 "어떤 수가 소수인지 다항 시간 안에 정하는 알고리즘을 아직 아무도 만들지 못했다(No one has yet devised an algorithm for deciding in polynomial time whether a number is prime)"는 문장으로 시작한다. 이어 입력 길이 $\lceil \log n \rceil$의 다항식만큼의 단계 안에 답하는 알고리즘이 있는지 묻는다. 당시의 확실한 방법으로는 $2^{400}$ 근처의 수만 되어도 기다릴 수 없을 만큼 오래 걸린다고 적는다(335쪽).

대신 마이클 라빈(Michael O. Rabin)의 확률적 판별법을 소개한다. $2^{400}-593$을 증인 400개로 시험하면 몇 분 만에 소수라는 답이 나오고, 그 답이 맞을 확률은 $1-(1/2)^{400}$ 이상이다. $2^p-1$($p=1, \dots, 500$)을 시험한 결과는 메르센 소수(그 꼴의 소수) 표와 꼭 맞았다(335–337쪽). 그래도 "정말로 소수인가?(is it really?)" 하는 찜찜함은 남는다고 덧붙인다(337쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2002–2004 | 아그라왈(Agrawal), 카얄(Kayal), 삭세나(Saxena)가 AKS 소수 판별 알고리즘을 냈다. 확률에도, 증명되지 않은 가설에도 기대지 않고 다항 시간에 답한다. 원서 335쪽의 질문에 "있다"고 답한 것이다(2002년 발표, 2004년 학술지 게재, 실행 시간 $\tilde{O}((\log n)^{21/2})$). | [Agrawal, Kayal & Saxena, *PRIMES is in P* (Annals of Mathematics, 2004)](https://annals.math.princeton.edu/2004/160-2/p12) | 원문 확인 |
| 2015–2017 | 소렌슨(Sorenson)과 웹스터(Webster)가 소수를 작은 것부터 12개나 13개 골라 증인으로 썼을 때, 그 검사를 모두 속이는 가장 작은 합성수를 각각 구했다. 12개로는 약 $3.2 \times 10^{23}$, 13개로는 약 $3.3 \times 10^{24}$다. 그래서 64비트 정수라면 작은 것부터 소수 12개만 증인으로 써도 판별이 틀리지 않는다. | [Sorenson & Webster, *Strong Pseudoprimes to Twelve Prime Bases* (arXiv:1509.00864)](https://arxiv.org/abs/1509.00864) | 원문 확인 |
| 2018 | 알브레히트(Albrecht) 등이 암호 라이브러리의 소수 판별을 속이는 합성수를 만들었다. 기본 설정의 OpenSSL은 어떤 2048비트 합성수를 $1/16$ 확률로 소수라고 답했다. OpenSSL이 내세운 오류 확률은 $2^{-80}$이었다. 원서 337쪽의 확률은 증인을 충분히 많이, 무작위로 뽑아야 성립한다. | [Albrecht et al., *Prime and Prejudice* (ePrint 2018/749)](https://eprint.iacr.org/2018/749) | 초록 확인 |
| 2019 | 렌스트라(Lenstra)와 포머랜스(Pomerance)가 AKS와 같은 틀에서 계산을 줄였다. 가설에 기대지 않고 확실히 판별하는 데 걸리는 시간이 $(\log n)^6 (2 + \log \log n)^c$로 내려갔다($c$는 상수). | [Lenstra & Pomerance, *Primality testing with Gaussian periods* (DOI:10.4171/JEMS/861)](https://doi.org/10.4171/JEMS/861) | 초록 확인 |
| 2024 | 루크 듀랜트(Luke Durant)가 분산 컴퓨팅 프로젝트 GIMPS에서 52번째 메르센 소수 $2^{136,279,841}-1$(41,024,320자리)을 찾았다. 10월 12일에 소수임을 확인하고 21일에 발표했다. 원서 337쪽의 실험은 $p$가 500까지였다. 2026년 12월에도 알려진 소수 가운데 가장 크다. | [GIMPS, *52nd Known Mersenne Prime Discovered*](https://www.mersenne.org/primes/press/M136279841.html), [GIMPS Known Mersenne Primes](https://www.mersenne.org/primes/) | 원문 확인 |
| 2025 | 5월에 숫자 1을 109,297개 이어 쓴 수 $R(109297) = (10^{109297}-1)/9$이 소수임이 증명되었다. 언더우드(Paul Underwood)가 앙게(Andreas Enge)의 프로그램으로 계산했다. 특별한 꼴이 아닌 수에도 쓰는 타원곡선 소수 증명(ECPP)의 최고 기록이다. 원서가 기다릴 수 없다던 $2^{400}$(121자리)보다 자릿수가 900배 많다. | [PrimePages, *Elliptic Curve Primality Proof Top 20*](https://t5k.org/top20/page.php?id=27), [Wikipedia, *Elliptic curve primality*](https://en.wikipedia.org/wiki/Elliptic_curve_primality) | 원문 확인 |
| 2026 | 12월에 친(Qin)과 쑨(Sun)이 $L$비트 수를 $\tilde{O}(L^3)$에 가까운 시간에 확실히 판별하는 방법을 발표했다. 일반화 리만 가설이 참이라고 가정한 결과이고 아직 동료 심사를 거치지 않았다(검증 중). | [Qin & Sun, *Deterministic Primality Testing in Nearly Cubic Time under GRH* (arXiv:2612.17054)](https://arxiv.org/abs/2612.17054) | 초록 확인 |

## 2026년 12월 현재

소수를 다항 시간에 판별할 수 있느냐는 물음은 2002년에 풀렸다. 가설 없이 보장되는 시간은 2019년에 $(\log n)^6$ 근처까지 내려왔고, 특별한 꼴이 아닌 수의 소수 증명도 10만 자리를 넘었다.

그래도 실제 프로그램은 여전히 라빈 계열의 확률적 판별법을 많이 쓴다. AKS보다 훨씬 빠르기 때문이다. 두 가지 검사를 합친 Baillie-PSW 판별법도 널리 쓰이는데, 이를 속인 구체적인 합성수는 [아직 보고된 적이 없다](https://arxiv.org/abs/2006.14425). 다만 2026년 12월에는 Baillie-PSW의 6가지 변형을 동시에 통과하는 합성수가 무한히 많다는 비구성적 존재 증명을 AI로 만들고 Lean 4로 형식화했다는 [프리프린트](https://hexagonmath.org/abs/2612.04939)가 공개되었다(구체적인 반례 수는 제시하지 않았고, 사람이 내용을 검토하지 않은 심사 전 결과다).

2026년 11월에는 일반화 리만 가설을 증명했다는 발표가 있었다. Lean 코드는 [여러 사람의 기계 검사를 통과했고](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) 사람이 내용을 읽고 검토하는 일은 진행 중이다(검증 중). 증명이 맞다면 이 가설을 가정한 판별법도 가정 없이 쓸 수 있다.
