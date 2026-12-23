# 37장. 공개키 암호 (Public Key Cryptography)

- 원서: 37장, 250–257쪽 (1993년판)
- 상태: 전제 바뀜, 기록 경신
- 한 줄 요약: 양자 컴퓨터라면 소인수분해를 다항 시간에 할 수 있다는 쇼어의 1994년 결과로, RSA가 기댄 전제가 바뀌었다.

## 원서의 말

원서는 부분집합 합(배낭) 문제에 기댄 헬먼, 머클, 디피의 공개키 암호를 아디 샤미르(Adi Shamir)가 다항 시간 알고리즘으로 깼다고 설명한다(252–255쪽). 1980년대에 그 자리를 이어받은 RSA($c = m^e \bmod n$, $n = pq$)는 소인수분해가 다항 시간에 풀리지 않는다는 믿음에 기댄다. $p$와 $q$를 마음대로 고를 수 있으니 배낭 암호처럼 특수한 공격에 당하지 않는다고 적는다(255–256쪽).

그때 가장 빠른 소인수분해 알고리즘은 $O(e^{(\log n \log \log n)^{1/2}})$ 단계가 걸린다고 했다(256쪽). 이론 연구가 암호에 미칠 영향을 걱정하는 기관이 있었고, 1981년에는 미국 국가안보국(NSA)이 이 문제의 연구를 요청했다고 전한다(256쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 수체 체(number field sieve)를 정리한 책이 나왔다. 이 방법의 일반형(GNFS)은 $\exp(((64/9)^{1/3}+o(1))(\ln n)^{1/3}(\ln \ln n)^{2/3})$ 단계로 추정된다. 지수에 든 $\ln n$의 거듭제곱이 $1/2$에서 $1/3$로 줄어 큰 수에서는 원서의 식보다 빠르다. | [Boudot et al. (arXiv:2006.06197)](https://arxiv.org/abs/2006.06197) | 2차 출처 |
| 1994 | 피터 쇼어(Peter Shor)가 양자 컴퓨터로 소인수분해와 이산 로그 문제를 다항 시간에 푸는 알고리즘을 냈다(FOCS 1994, 1997년 학술지 게재). 소인수분해가 다항 시간에 안 풀린다는 원서 256쪽의 믿음은 양자 컴퓨터에는 통하지 않는다. | [Shor, *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer* (arXiv:quant-ph/9508027)](https://arxiv.org/abs/quant-ph/9508027) | 초록 확인 |
| 1997 | 영국 정보기관 GCHQ가 엘리스(Ellis), 콕스(Cocks), 윌리엄슨(Williamson)이 1970년대에 공개키 암호를 먼저 만들었다고 공개했다. 콕스의 방식은 나중에 RSA로 알려진 것이다. 원서 252쪽과 256쪽의 발명 이야기보다 앞선 일이다. | [GCHQ, *James Ellis*](https://www.gchq.gov.uk/person/james-ellis) | 원문 확인 |
| 2020 | 부도(Boudot) 등이 GNFS 프로그램 CADO-NFS로 250자리(829비트) 수 RSA-250을 소인수분해해 그때의 공개 최고 기록을 세웠다. CPU 코어 하나로 약 2,700년 걸릴 계산이었다. | [Boudot et al., *Comparing the difficulty of factorization and discrete logarithm: a 240-digit experiment* (arXiv:2006.06197)](https://arxiv.org/abs/2006.06197) | 원문 확인 |
| 2023 | 오데드 레게브(Oded Regev)가 새 양자 소인수분해 알고리즘을 냈다. $n$비트 수를 분해할 때 $\tilde{O}(n^{3/2})$ 게이트짜리 회로를 $\sqrt{n}+4$번 돌리고 나머지는 보통 컴퓨터로 계산한다. 증명되지 않은 수론 가정이 필요하다. 실제 장치에서도 유리한지는 모른다고 저자가 밝혔다. | [Regev, *An Efficient Quantum Factoring Algorithm* (arXiv:2308.06572)](https://arxiv.org/abs/2308.06572) | 초록 확인 |
| 2024 | 미국 표준기관 NIST가 8월 13일 양자 컴퓨터에도 버티도록 만든 첫 암호 표준 세 가지를 확정했다. 키 교환용 FIPS 203(ML-KEM), 전자서명용 FIPS 204(ML-DSA)와 FIPS 205(SLH-DSA)다. 셋 다 소인수분해에 기대지 않는다. | [NIST CSRC, *FIPS 203*](https://csrc.nist.gov/pubs/fips/203/final), [*FIPS 204*](https://csrc.nist.gov/pubs/fips/204/final), [*FIPS 205*](https://csrc.nist.gov/pubs/fips/205/final) | 원문 확인 |
| 2025 | NIST가 3월 11일 ML-KEM에 문제가 생길 때를 대비한 예비로 HQC를 골랐다. ML-KEM과는 다른 수학, 곧 오류 정정 부호(12장)에 기댄다. | [NIST, *NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption* (2025-03-11)](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) | 원문 확인 |
| 2025 | 크레이그 기드니(Craig Gidney)가 RSA-2048을 깨는 데 잡음 있는 큐비트 100만 개 미만과 일주일 미만이면 된다고 추정했다. 2019년 추정은 2,000만 개와 8시간이었다. | [Gidney, *How to factor 2048 bit RSA integers with less than a million noisy qubits* (arXiv:2505.15917)](https://arxiv.org/abs/2505.15917) | 초록 확인 |
| 2026 | 큐비트 추정치가 더 내려갔다. 2월에 웹스터(Webster) 등은 다른 오류 정정 부호를 쓰면 10만 개 미만이라고 했다. 3월에 케인(Cain) 등은 원자를 큐비트로 쓰면 11,000~14,000개로도 된다고 했다. 다만 이때는 계산이 훨씬 오래 걸리고, 97일로 줄이려면 약 102,000개가 든다. 10월에 회사 Alice & Bob은 고양이 큐비트라는 특수한 큐비트 22,593개로 3.14일이면 된다고 했다. 하드웨어 가정이 서로 달라 바로 비교하기 어렵다. 세 논문 모두 학술지 심사를 마쳤는지는 확인하지 못했다(검증 중). | [Webster et al. (arXiv:2602.11457)](https://arxiv.org/abs/2602.11457), [Cain et al. (arXiv:2603.28627)](https://arxiv.org/abs/2603.28627), [Alice & Bob (ePrint 2026/2665)](https://eprint.iacr.org/2026/2665) | 초록 확인, 원문 확인 (Cain) |
| 2026 | 보통 컴퓨터의 기록도 9월에 두 번 바뀌었다. 에릭 루(Eric Lu, Cognition)가 9월 3일 260자리(862비트) RSA-260을 분해하고 9일에 자세한 글을 냈다. 스티븐 와이스(Stephen A. Weis)는 9월 19일 270자리(896비트) RSA-896을 분해했다. Claude를 써서 GPU에서 돌아가게 옮긴 CADO-NFS를 최대 2,048개의 GPU로 열흘 동안 돌렸다. 두 사람 모두 알고리즘 자체를 크게 개선한 것은 아니라고 밝혔다. | [Eric Lu, *Factoring RSA-260* (2026-09-09)](https://cognition.com/blog/factoring-rsa-260), [Stephen A. Weis, *RSA-896*](https://saweis.net/posts/rsa-896.html) | 원문 확인 |
| 2026 | 10월에 밴 커크(Van Kirk)와 기드니가 레게브 알고리즘에 필요한 큐비트를 $4n + O(\sqrt{n})$개로 줄였다. 그래도 쇼어 알고리즘의 가장 좋은 구현보다는 많이 쓴다. | [Van Kirk & Gidney, *Streaming Regev's Quantum Factoring Algorithm* (arXiv:2610.06733)](https://arxiv.org/abs/2610.06733) | 초록 확인 |
| 2026 | 10월에 NIST가 전환 계획(NIST IR 8547)을 확정했다. RSA와 타원곡선 암호는 2030년 뒤로 사용을 줄이도록 하고 2035년 뒤로 금지한다. 미국 연방의 중요 시스템은 일정이 더 빨라서 키 교환은 2030년 말, 전자서명은 2031년 말까지 바꿔야 한다. | [NIST CSRC, *NIST IR 8547* (2026-10)](https://csrc.nist.gov/pubs/ir/8547/final) | 원문 확인 |

## 2026년 12월 현재

보통 컴퓨터로 소인수분해를 다항 시간에 할 수 있는지는 여전히 모른다. 지금 널리 쓰는 RSA-2048은 풀린 적이 없다. 1024비트 RSA 수도 공개적으로 분해된 적은 없지만, 와이스는 데이터센터급 GPU를 가진 곳이라면 RSA-1024를 깰 수 있다고 본다.

RSA를 깰 만큼 큰 양자 컴퓨터는 아직 없다. 다만 필요한 큐비트 추정치가 계속 줄고 있고, 미국은 2035년까지 RSA를 그만 쓰기로 했다. RSA를 대신할 표준도 아직 다 나오지 않았다. 또 다른 전자서명 표준 FIPS 206(FN-DSA)은 [NIST 안내](https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization)에 아직 개발 중이라고 나온다. 2025년에 고른 HQC도 [표준으로 만드는 중](https://csrc.nist.gov/projects/post-quantum-cryptography)이다.
