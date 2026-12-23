# 43장. 해싱 저장 (Storage by Hashing)

- 원서: 43장, 288–294쪽 (1993년판)
- 상태: `기록 경신, 전제 바뀜`
- 한 줄 요약: 넣은 키를 옮기지 않는 해시 테이블의 탐색 한계를 두고 1985년 Yao가 세운 추측이 2025년에 반증되었다.

## 원서의 말

원서는 키에서 직접 메모리 주소를 계산해 평균 $O(1)$ 시간에 레코드를 찾는 해싱을 소개한다(288쪽). 해시 함수로는 소수 $M$으로 나눈 나머지($k \bmod M$)와 황금비를 곱하는 방법을 든다(290–291쪽). 충돌을 처리하는 방법으로는 체이닝과 오픈 어드레싱(빈칸을 찾아 옮겨 가는 방식)을 비교하고, 삽입할 때 더 작은 키를 밀어내는 Knuth와 Amble의 정렬 해시 테이블을 설명한다(292–293쪽).

크기 $M$인 테이블에 키 $m$개가 있을 때 선형 탐사로 키를 찾는 데는 $O\left(\frac{M}{M-m}\right)$ 단계가 든다. 원서는 이 식을 이론으로 유도할 수 있지만 정렬 해시 테이블의 $O\left(\frac{M}{m}\log\frac{M}{M-m}\right)$은 실험 증거만 있는 추측이라고 적는다(293–294쪽). 테이블 크기 $M$이 대개 고정되어 있다는 점은 단점으로 꼽는다(294쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | Lueker와 Molodowitch가 이중 해싱(키마다 보폭이 다른 탐사)이 이상적인 균등 해싱과 점근적으로 같음을 증명했다. 적재율이 1에 가까울 때까지 성립한다(학회 초판은 1988년). 정렬 해시 테이블에서 들어 있는 키를 찾는 데 드는 탐사 횟수는 이중 해싱과 같으므로 293쪽의 추측은 이중 해싱을 쓸 때 이미 증명된 셈이다. | [Lueker & Molodowitch, *Combinatorica* (1993)](https://doi.org/10.1007/BF01202791) / [UCSD 강의 자료](https://cseweb.ucsd.edu//~kube/cls/100/Lectures/lec17.brentsordered/lec17.pdf) | 초록 확인 / 원문 확인 |
| 2001 | Pagh와 Rodler가 뻐꾸기 해싱(cuckoo hashing)을 발표했다(학술지판은 2004년). 키마다 갈 수 있는 자리를 둘만 두고, 차 있으면 먼저 있던 키를 밀어낸다. 평균뿐 아니라 최악의 경우에도 $O(1)$에 찾는다. | [Pagh & Rodler, *J. Algorithms* (2004)](https://rasmuspagh.net/papers/cuckoo-jour.pdf) | 원문 확인 |
| 2003 | Crosby와 Wallach가 충돌하는 키만 골라 보내 서버를 느리게 만드는 공격을 실제로 보였다. 288쪽의 평균 $O(1)$은 키가 고르게 퍼진다고 가정할 때의 이야기다. | [Crosby & Wallach, *USENIX Security* (2003)](https://www.usenix.org/conference/12th-usenix-security-symposium/denial-service-algorithmic-complexity-attacks) | 초록 확인 |
| 2010–2012 | Pătrașcu와 Thorup이 표에서 찾은 값을 XOR하는 단순 테이블 해싱이 뻐꾸기 해싱 등에 충분히 좋은 해시 함수임을 증명했다. 290쪽에서는 좋은 해시 함수를 경험으로 골랐다. | [Pătrașcu & Thorup, arXiv:1011.5200 (2010)](https://arxiv.org/abs/1011.5200) | 초록 확인 |
| 2012 | Aumasson과 Bernstein이 비밀 키를 섞는 빠른 해시 함수 SipHash를 발표했다. 충돌 공격을 막으려고 만든 것으로 Python(3.4부터)과 Rust의 기본 해시 함수가 되었다. | [Aumasson & Bernstein, IACR ePrint 2012/351](https://eprint.iacr.org/2012/351) / [Python PEP 456](https://peps.python.org/pep-0456/) | 초록 확인 / 원문 확인 |
| 2021–2023 | Bender 등이 Iceberg 해싱을 발표했다. 크기를 바꿀 때 말고는 키를 옮기지 않으면서, 거의 가득 찬 테이블에서도 연산이 상수 시간에 끝난다. 294쪽이 단점으로 든 고정 크기 문제도 다룬다. | [Bender 등, arXiv:2109.04548 (2021)](https://arxiv.org/abs/2109.04548) | 초록 확인 |
| 2025 | Farach-Colton, Krapivin, Kuszmaul이 넣은 키를 옮기지 않는 오픈 어드레싱에서 1985년 Yao의 추측을 반증했다. 빈칸 비율이 $\delta = (M-m)/M$일 때, 새 방법(elastic hashing)으로 키 하나를 찾는 탐사 횟수는 전체 평균이 $O(1)$이고, 가장 불리한 키도 기댓값이 $O(\log \delta^{-1})$이다. Yao의 추측은 빈칸이 보이면 바로 넣는 방법에 관한 것인데, 그런 방법(funnel hashing)으로도 추측보다 훨씬 적은 $O(\log^2 \delta^{-1})$을 얻었다. | [Farach-Colton, Krapivin & Kuszmaul, arXiv:2501.02305 (2025)](https://arxiv.org/abs/2501.02305) | 원문 확인 |
| 2026 | 11월에 같은 세 사람이 새 방법을 발표했다. 키를 옮겨도 된다면 가득 찬 테이블에서도 삽입과 탐색의 기댓값이 $O(1)$이다. 삭제 없이 넣기만 하는 경우이며, 동료 심사 전이다. | [Farach-Colton, Krapivin & Kuszmaul, arXiv:2611.04186 (2026)](https://arxiv.org/abs/2611.04186) | 초록 확인 |

## 2026년 12월 현재

원서의 전제 세 가지가 달라졌다. 평균 $O(1)$이던 탐색은 뻐꾸기 해싱을 쓰면 최악의 경우에도 $O(1)$이다. 외부에서 받은 키를 다룰 때는 소수로 나눈 나머지처럼 누구나 계산할 수 있는 해시 함수 대신 비밀 키를 섞는 함수를 쓴다. 테이블 크기도 필요할 때 바꿀 수 있다.

오픈 어드레싱의 이론에서는 2025년의 결과가 크다. 균등 해싱은 탐사 횟수가 평균 $\log \delta^{-1}$에 비례하는데, 키를 옮기지 않고도 이보다 훨씬 적게 탐사할 수 있음이 밝혀졌다. 293쪽의 두 식처럼 테이블이 찰수록 느려지는 것이 피할 수 없는 일은 아니었다.
