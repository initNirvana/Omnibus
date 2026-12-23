# 43장. 해싱 저장 (Storage by Hashing)

- 원서: 43장, 288–294쪽 (1993년판)
- 상태: `기록 경신, 전제 바뀜`
- 한 줄 요약: 뻐꾸기 해싱(2001/2004)과 SipHash(2012)·Iceberg 해싱(2021–2023)이 최악 성능·보안·동적 크기 조절을 해결했고, 2025년에는 재배치 없는 오픈 어드레싱에서 분할상환 $O(1)$ 탐색을 달성해 40년 된 Yao 추측을 반증했다.

## 원서의 말

원서는 키에서 직접 메모리 주소를 계산해 평균 $O(1)$ 시간에 레코드를 찾는 해싱을 소개하며(288쪽), 소수 $M$을 쓰는 나눗셈 해싱($k \bmod M$)과 황금비 곱셈 해싱을 제시한다(290–291쪽). 충돌 해결 방식으로 체이닝과 오픈 어드레싱(선형 탐사, 상수 보폭, 그리고 삽입 시 더 작은 키를 밀어내는 Knuth–Amble의 정렬 해시 테이블)을 비교한다(292–293쪽).

원서는 적재율 $m/M$에서 선형 탐사의 성공 탐색이 $O\left(\frac{M}{M-m}\right)$ 단계라는 점은 이론적으로 유도되지만, 정렬 해시 테이블의 성공 탐색에 $O\left(\frac{M}{m}\log\frac{M}{M-m}\right)$ 단계가 든다는 것은 "지금까지는 경험적 증거만 있을 뿐 여전히 추측으로 남아 있다"고 적는다(293–294쪽). 또한 이진 트리와 비교하며 "해싱은 일반적으로 테이블 크기 $M$이 고정되어 있어 성장 한계가 없는 파일에는 단점이 될 수 있다"고 지적한다(294쪽). 참고로 정렬 해시 테이블의 로그형 평균 탐색 복잡도는 사실 균일 해싱 가정하에 Amble–Knuth(1974)와 Gonnet–Munro(1979)에서 이미 이론 분석이 이루어졌다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2001–2004 | Pagh와 Rodler가 뻐꾸기 해싱(Cuckoo Hashing)을 발표해, 두 후보 위치 사이에서 기존 키를 밀어내는 재배치 방식으로 평균이 아닌 **최악의 경우에도 $O(1)$**(최대 2회 조회) 탐색을 달성했다(초판 2001년 ESA). | [Pagh & Rodler, *J. Algorithms* (2004)](https://rasmuspagh.net/papers/cuckoo-jour.pdf) | 2차 출처 |
| 2003 | Crosby와 Wallach가 나눗셈·곱셈 같은 결정적 해시 함수를 겨냥해 의도적으로 충돌을 몰아넣어 해시 테이블을 $O(n)$으로 저하시키는 해시 플러딩(hash-flooding) DoS 공격을 실증했다. | [Crosby & Wallach, *USENIX Security* (2003)](https://www.usenix.org/conference/12th-usenix-security-symposium/denial-service-algorithmic-complexity-attacks) | 초록 확인 |
| 2011–2012 | Pătrașcu와 Thorup이 단순 테이블 해싱(Simple Tabulation Hashing)이 4-독립성조차 없음에도 선형 탐사·뻐꾸기 해싱 등에서 강력한 이론 보장을 제공함을 증명했다(STOC 2011 / JACM 2012). | [Pătrașcu & Thorup, arXiv:1011.5200 (2011)](https://arxiv.org/abs/1011.5200) | 초록 확인 |
| 2012 | Aumasson과 Bernstein이 해시 플러딩 방어용 고속 키 기반 해시 함수 SipHash를 발표했다. 이후 Python, Rust, Ruby, Linux 커널 등 주요 시스템의 기본 해시 테이블이 고정 결정적 해시에서 비밀 키 기반 무작위 해시로 전환되었다. | [Aumasson & Bernstein, IACR ePrint 2012/351 (2012)](https://eprint.iacr.org/2012/351) | 초록 확인 |
| 2021–2023 | Bender, Conway, Farach-Colton, Kuszmaul, Tagliavini가 Iceberg 해싱을 발표해, 원서가 한계로 지적한 동적 크기 조절(294쪽)과 안정성, $1-o(1)$의 높은 적재율, $O(1)$ 연산, 캐시 효율을 동시에 달성했다(JACM 2023). | [Bender et al., arXiv:2109.04548 (2021/2023)](https://arxiv.org/abs/2109.04548) | 초록 확인 |
| 2025 | Farach-Colton, Krapivin, Kuszmaul이 재배치(reordering) 없는 오픈 어드레싱에서 Andrew Yao의 1985년 핵심 추측("균일 해싱이 최적")을 반증했다. 빈 슬롯 비율 $\delta = (M-m)/M$에 대해 비탐욕적 **Elastic Hashing**은 분할상환 기댓값 $O(1)$·최악 기댓값 $O(\log \delta^{-1})$ 탐사를, 탐욕적 **Funnel Hashing**은 최악 기댓값 $O(\log^2 \delta^{-1})$ 탐사를 달성하며 일치하는 하한까지 증명했다. | [Farach-Colton, Krapivin & Kuszmaul, arXiv:2501.02305 (2025)](https://arxiv.org/abs/2501.02305) | 원문 확인 |

## 2026년 12월 현재

원서가 해싱의 전제로 삼은 세 가지 축—평균 $O(1)$ 탐색, 결정적 산술 해시 함수, 고정 크기 $M$—은 모두 크게 바뀌었다. 뻐꾸기 해싱은 키 재배치로 최악 $O(1)$ 탐색을 실현했고, 해시 플러딩 공격 이후 실무 해시 테이블은 소수 나눗셈 같은 고정 함수 대신 실행 시마다 비밀 키를 섞는 SipHash 등의 계열을 표준으로 채택했다. 동적 재해싱과 Iceberg 해싱 같은 현대 구조는 원서 294쪽의 고정 크기 $M$ 제약도 사실상 해소했다.

오픈 어드레싱 이론에서는 2025년 Farach-Colton·Krapivin·Kuszmaul의 결과가 가장 큰 전환점이다. 키를 한 번 넣으면 옮기지 않는 조건에서도 균일 해싱의 $\Omega(\log \delta^{-1})$ 분할상환 장벽을 깨고 분할상환 $O(1)$ 탐색(Elastic Hashing)과 탐욕적 최악 $O(\log^2 \delta^{-1})$ 탐색(Funnel Hashing)이 가능하며 이것이 이론적 최적임이 증명되었다.
