# 37장. 공개키 암호 (Public Key Cryptography)

- 원서: 37장, 250–257쪽 (1993년판)
- 상태: `전제 바뀜, 기록 경신`
- 한 줄 요약: 1994년 쇼어 알고리즘으로 양자 컴퓨터에서의 다항 시간 소인수분해가 증명되며 원서의 안전성 전제가 바뀌었고, 고전 소인수분해 기록은 2026년 9월 RSA-896까지 도달했으며 NIST는 2024–2026년 양자내성암호 표준과 전환 일정을 확정했다.

## 원서의 말

원서는 부분집합 합(배낭) 문제에 기반한 헬만-머클-디피 공개키 암호가 아디 샤미르(Adi Shamir)의 다항 시간 공격으로 깨졌다고 설명한다(252–255쪽). 1980년대에 이를 대체한 RSA 암호($c = m^e \bmod n$, $n = pq$)는 소인수분해가 다항 시간에 풀리지 않을 것이라는 가정에 의존하며, 임의의 소수 $p, q$를 고를 수 있어 배낭 암호 같은 특수 공격에 열려 있지 않다고 적는다(255–256쪽).

당시 가장 빠른 소인수분해 알고리즘의 복잡도는 $O(e^{(\log n \log \log n)^{1/2}})$ 단계로 제시한다(256쪽). 또한 이론적 연구가 공개키 암호에 미칠 영향 때문에 관련 기관들이 우려했고, 1981년 미국 국가안보국(NSA)이 이 문제에 대한 연구를 요청했다고 전한다(256쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 일반 수체 체(GNFS)가 정립되면서 고전적 소인수분해의 점근 복잡도가 원서가 인용한 $O(e^{(\log n \log \log n)^{1/2}})$($L_n[1/2]$)에서 휴리스틱 $\exp(((64/9)^{1/3}+o(1))(\ln n)^{1/3}(\ln \ln n)^{2/3})$($L_n[1/3]$)로 낮아졌다. | [Boudot et al., *Comparing the difficulty of factorization and discrete logarithm* (IACR ePrint 2020/697)](https://eprint.iacr.org/2020/697) | 2차 출처 |
| 1994 | 피터 쇼어(Peter Shor)가 양자 컴퓨터에서는 정수 소인수분해와 이산 로그 문제를 다항 시간에 풀 수 있음을 증명했다(FOCS 1994; 1997년 *SIAM J. Comput.* 게재). 소인수분해가 다항 시간에 불가능하다는 원서(256쪽)의 전제가 양자 계산 모델에서는 무너졌다. | [Shor, *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer* (arXiv:quant-ph/9508027)](https://arxiv.org/abs/quant-ph/9508027) | 초록 확인 |
| 2020 | 부도(Boudot)·고드리·기예빅·헤닝거·토메·지머만이 일반 수체 체(CADO-NFS)로 250자리(829비트) 정수인 **RSA-250**을 소인수분해해 당시 공개 최고 기록을 세웠다(CRYPTO 2020 보고). | [Boudot et al., *Comparing the difficulty of factorization and discrete logarithm: a 240-digit experiment* (IACR ePrint 2020/697)](https://eprint.iacr.org/2020/697) | 초록 확인 |
| 2023 | 오데드 레게브(Oded Regev)가 다차원 격자 기반 양자 소인수분해 알고리즘을 제안해, 쇼어 알고리즘보다 적은 $\tilde{O}(n^{3/2})$ 양자 게이트 회로($\sqrt{n}+4$회 독립 실행 + 다항 시간 고전 후처리)로 $n$비트 정수를 분해하는 방법을 제시했다(수론적 휴리스틱 가정 하). | [Regev, *An Efficient Quantum Factoring Algorithm* (arXiv:2308.06572)](https://arxiv.org/abs/2308.06572) | 초록 확인 |
| 2024 | 미국 국립표준기술연구소(NIST)가 2024년 8월 13일 양자내성암호(PQC) 최초의 연방 표준 3종—격자 기반 키 캡슐화 **FIPS 203 (ML-KEM)**, 격자 기반 전자서명 **FIPS 204 (ML-DSA)**, 해시 기반 전자서명 **FIPS 205 (SLH-DSA)**—을 최종 공표했다. | [NIST CSRC, *FIPS 203*](https://csrc.nist.gov/pubs/fips/203/final), [*FIPS 204*](https://csrc.nist.gov/pubs/fips/204/final), [*FIPS 205*](https://csrc.nist.gov/pubs/fips/205/final) | 원문 확인 |
| 2025 | NIST가 2025년 3월 11일 격자 외 수학적 다양성을 확보하기 위해 오류 정정 부호 기반의 **HQC**를 ML-KEM의 백업 표준 알고리즘으로 추가 선정했다. | [NIST, *NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption* (2025-03-11)](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) | 원문 확인 |
| 2025 | 크레이그 기드니(Craig Gidney)가 근사 잉여 산술과 마법 상태 배양 등을 결합해, 잡음이 있는 물리 큐비트 **100만 개 미만**의 양자 컴퓨터로 1주일 이내에 RSA-2048을 소인수분해할 수 있다는 자원 추정치를 발표했다(2019년 추정치 2,000만 큐비트에서 대폭 축소). | [Gidney, *How to factor 2048 bit RSA integers with less than a million noisy qubits* (arXiv:2505.15917)](https://arxiv.org/abs/2505.15917) | 초록 확인 |
| 2026 | 2026년 9월 고전 소인수분해 공개 기록이 열흘 만에 두 차례 경신되었다. 9월 9일 에릭 루(Eric Lu, Cognition)가 AI 코딩 에이전트(Devin)로 구축한 GPU 격자 체로 260자리(862비트) **RSA-260**을 분해했고, 9월 19일 스티븐 와이스(Stephen A. Weis, Anthropic)가 Claude로 GPU 이식한 CADO-NFS를 최대 2,048개 GPU에서 10일간(약 30 GPU-년) 실행해 270자리(896비트) **RSA-896**을 분해했다. GNFS 알고리즘 자체의 돌파는 아니나, 데이터센터급 GPU 환경에서 RSA-1024의 취약성이 가시화되었다. | [Eric Lu, *Factoring RSA-260* (2026-09-09)](https://cognition.com/blog/factoring-rsa-260), [Stephen A. Weis, *RSA-896* (2026-09-19)](https://saweis.net/posts/rsa-896.html) | 원문 확인 |
| 2026 | 2026년 10월 밴 커크(Van Kirk)와 기드니(Gidney)가 레게브 양자 소인수분해 알고리즘의 큐비트 스트리밍 문제를 해결해 공간 사용량을 $4n + O(\sqrt{n})$ 큐비트로 줄였다. | [Van Kirk & Gidney, *Streaming Regev's Quantum Factoring Algorithm* (arXiv:2610.06733)](https://arxiv.org/abs/2610.06733) | 초록 확인 |
| 2026 | 2026년 10월 NIST가 양자 취약 공개키 암호(RSA·ECC 등)에서 양자내성암호 표준으로 전환하기 위한 최종 보고서 **NIST IR 8547**을 발간해 연방 시스템의 단계적 퇴출 일정을 확정했다. | [NIST CSRC, *NIST IR 8547: Transition to Post-Quantum Cryptography Standards* (2026-10)](https://csrc.nist.gov/pubs/ir/8547/final) | 원문 확인 |

## 2026년 12월 현재

고전 컴퓨터에서 소인수분해가 다항 시간에 풀리는지는 여전히 미해결이며, 현행 표준인 RSA-2048은 고전 알고리즘(GNFS)으로는 안전하다. 다만 2026년 9월 GPU 가속 GNFS로 RSA-260과 RSA-896이 잇따라 분해되면서 1024비트 이하의 구형 RSA 키는 더 이상 안전하지 않음이 확인되었다.

더 근본적인 변화는 계산 모델의 전환이다. 1994년 쇼어 알고리즘에 이어 2023–2026년 레게브·기드니 등의 자원 절감 연구로 양자 컴퓨터가 RSA를 깰 때 필요한 이론적 문턱이 계속 낮아졌다. 암호학적으로 유의미한 크기의 수를 분해할 결함 허용 양자 컴퓨터는 아직 없지만, 원서(256쪽)가 언급한 정부·표준 기관의 우려는 실제 체계 전환으로 이어져 FIPS 203·204·205 표준과 NIST IR 8547에 따른 탈(脫)RSA 이행이 본격화되었다.
