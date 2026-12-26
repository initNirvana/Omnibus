# 39장. 계산 불가능한 함수 (Noncomputable Functions)

- 원서: 39장, 265–268쪽 (1993년판)
- 상태: 풀림, 미해결
- 한 줄 요약: 원서가 4098 이상이라고만 적은 5상태 바쁜 비버의 값은 2024년에 정확히 4,098로 증명되었다. 6상태는 아직 풀리지 않았다.

## 원서의 말

원서는 티보르 라도(Tibor Radó)가 1962년에 낸 바쁜 비버(busy beaver) 문제를 소개한다(265–266쪽). $n$상태 2기호 튜링 기계가 빈 테이프에서 시작해 멈출 때까지 남기는 `1`의 최댓값을 $\Sigma(n)$이라 한다. 266쪽의 표는 $\Sigma(1)=1$, $\Sigma(2)=4$, $\Sigma(3)=6$, $\Sigma(4)=13$, $\Sigma(5) \ge 4098$이다.

원서는 위르겐 분트로크(Jürgen Buntrock)와 하이너 마르크센(Heiner Marxen)이 1989년에 찾은 5상태 기계의 전이표를 싣고(267쪽), $n=5$에서도 하한을 높이기가 쉽지 않다고 적는다(268쪽). 작은 튜링 기계에도 페르마의 마지막 "정리"나 골드바흐 추측(모든 짝수는 두 소수의 합)처럼 아직 증명되지 않은 추측을 담을 수 있어서 이 문제가 몹시 어렵다고 설명한다. $\Sigma(6)$조차 영영 계산하지 못하리라고 보는 이론가도 있다고 덧붙인다(268쪽).

## 연도별 변화 (1993–2026)

$S(n)$은 $n$상태 기계가 빈 테이프에서 시작해 멈출 때까지 걷는 걸음 수의 최댓값이다. $10\uparrow\uparrow k$는 10을 $k$층으로 쌓은 거듭제곱이다.

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | 앤드루 와일스(Andrew Wiles)가 페르마의 마지막 정리 증명을 완성했다. 논문은 1995년에 나왔다. 268쪽이 예로 든 추측 하나가 풀렸다. | [Wiles, *Annals of Mathematics* 141(3)](https://annals.math.princeton.edu/1995/141-3/p01) / [BusyBeaverWiki, Cryptids](https://wiki.bbchallenge.org/wiki/Cryptids) | 2차 출처 |
| 2000–2001 | 6상태 하한이 1990년의 $\Sigma(6) \ge 95,524,079$에서 $\Sigma(6) > 1.29 \times 10^{865}$, $S(6) > 3.00 \times 10^{1730}$까지 올랐다. 266쪽 표에는 없는 $n=6$의 기록이다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB%286%29) | 원문 확인 |
| 2007–2010 | 2007년에 테리 리고키(Terry Ligocki)와 숀 리고키(Shawn Ligocki)가, 2010년에 파벨 크로피츠(Pavel Kropitz)가 기록을 이어받았다. 2010년 6월의 하한은 $\Sigma(6) > 3.51 \times 10^{18267}$, $S(6) > 7.41 \times 10^{36534}$다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB%286%29) | 원문 확인 |
| 2013 | 하랄드 헬프고트(Harald Helfgott)가 약한 골드바흐 추측(5보다 큰 홀수는 세 소수의 합)의 증명을 공개했다. 이 결과로 268쪽이 말한 짝수 쪽 추측까지 증명되지는 않는다. | [Helfgott, arXiv:1312.7748](https://arxiv.org/abs/1312.7748) | 초록 확인 |
| 2016 | 애덤 예디디아(Adam Yedidia)와 스콧 애런슨(Scott Aaronson)이 추측에 반례가 있을 때만 멈추는 기계를 실제로 만들었다. 골드바흐 추측은 4,888상태, 리만 가설은 5,372상태였다. 두 사람은 멈추는지를 ZFC 공리계로 증명할 수 없는 7,910상태 기계도 만들었고, 스테판 오리어(Stefan O'Rear)가 같은 해에 748상태로 줄였다. | [Yedidia & Aaronson, arXiv:1605.04343](https://arxiv.org/abs/1605.04343) / [BusyBeaverWiki, Logical independence](https://wiki.bbchallenge.org/wiki/Logical_independence) | 원문 확인 |
| 2022 | 5월에 숀 리고키와 크로피츠가 기록을 주고받으며 6상태 하한을 $10^{78913}$에서 $10\uparrow\uparrow 15$로 올렸다. 같은 해에 5상태 문제를 함께 증명하려는 온라인 협업 `bbchallenge`가 시작되었다. | [Ligocki의 기록표](https://www.sligocki.com/2022/06/21/bb-6-2-t15.html) / [bbchallenge 발표 글](https://discuss.bbchallenge.org/t/july-2nd-2024-we-have-proved-bb-5-47-176-870/237) | 원문 확인 |
| 2024 | 6월에 `mxdys`와 `Racheline`이 6상태 기계 안티히드라(Antihydra)의 움직임을 밝혔다. 이 기계가 멈추는지 알려면 콜라츠 추측과 비슷한 문제를 풀어야 한다. 멈추지 않을 것으로 보이지만 증명은 없다. | [BusyBeaverWiki, Antihydra](https://wiki.bbchallenge.org/wiki/Antihydra) | 원문 확인 |
| 2024 | 7월에 `bbchallenge`가 5상태 문제를 풀었다고 발표했다. $S(5) = 47,176,870$은 증명 보조기 Coq(지금의 Rocq)로 증명했다. $\Sigma(5) = 4,098$은 그 증명에서 뽑은 기계 목록으로 계산했고 세 번 따로 재현했다. 논문은 2025년 9월에 공개했다. | [The bbchallenge Collaboration, arXiv:2509.12337](https://arxiv.org/abs/2509.12337) / [Coq-BB5](https://github.com/ccz181078/Coq-BB5) | 원문 확인 |
| 2024 | 10월에 시작한 공개 저장소가 골드바흐 추측에 반례가 있을 때만 멈추는 25상태 기계를 Lean 4로 검증했다. 268쪽의 말이 구체적인 상태 수로 확인되었다. | [lengyijun/goldbach_tm](https://github.com/lengyijun/goldbach_tm) | 원문 확인 |
| 2025 | 6월에 `mxdys`가 $S(6)$과 $\Sigma(6)$의 하한을 $10\uparrow\uparrow 10\uparrow\uparrow 10\uparrow\uparrow 8$까지 올렸다. 2026년 12월에도 이 기록이 최고다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB%286%29) / [2025년 정리](https://wiki.bbchallenge.org/wiki/TYBR:_2025) | 원문 확인 |
| 2026 | 멈추는지 모르는 6상태 기계가 12월 25일 목록에서 465개로 줄었다. 2023년 5월에는 1,458,704개, 2026년 11월 29일에는 515개였다. 같은 동작을 하는 기계는 하나로 묶어 셌다. 위키에 누구나 올릴 수 있는 목록이라 독립된 검증을 거친 것은 아니다. | [BusyBeaverWiki, Holdouts lists](https://wiki.bbchallenge.org/wiki/Holdouts_lists) | 원문 확인 |
| 2026 | 12월 3일에 골드바흐 추측을 담은 기계가 19상태까지 작아졌다. AI의 도움을 받았고 Lean 증명이 붙어 있다. 기계를 줄인 것이지 추측을 푼 것은 아니다. | [google-deepmind/cryptids, 19상태 기계](https://github.com/google-deepmind/cryptids/pull/47) | 원문 확인 |
| 2026 | 멈추는지를 ZF 공리계로 증명할 수 없는 기계가 155상태(12월 12일, Lean 확인)를 거쳐 145상태(12월 21일)까지 작아졌다. 145상태 기계는 글로 쓴 증명만 있어 검증 중이다. 대부분 AI의 도움을 받은 결과다. | [BusyBeaverWiki, Logical independence](https://wiki.bbchallenge.org/wiki/Logical_independence) | 원문 확인 |

## 2026년 12월 현재

266쪽이 하한으로 남긴 $\Sigma(5)$는 4,098로 확정되었다. 5상태 기계 181,385,789개를 모두 판정한 결과다. 1을 4,098개 남기는 우승 기계는 둘이고, 267쪽에 실린 기계가 그중 하나다. 이 기계를 직접 돌려 보면 11,798,826걸음 만에 멈춘다. 47,176,870걸음을 걷는 $S(5)$의 우승 기계는 다른 쪽이다.

$\Sigma(6)$은 하한만 알려져 있다. 6상태에는 안티히드라처럼 콜라츠 추측을 닮은 기계가 있어 268쪽의 비관은 아직 깨지지 않았다. 골드바흐 추측도 미해결이다.

리만 가설은 사정이 달라졌다. 원서에는 나오지 않지만 268쪽과 같은 방식으로 기계에 담은 추측이다. 2026년 11월 20일에 레벤트 알푀게(Levent Alpöge)가 AI 모델 Claude와 함께 찾은 증명을 Lean 코드로 공개했다. 다음 날 Lean FRO와 Mathlib Initiative는 명제와 증명이 모두 맞다고 [확인했다](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). MIT의 앤드루 서덜랜드(Andrew Sutherland)도 [여러 검사기로 다시 확인했다](https://math.mit.edu/~drew/grh/). 여기까지가 기계로 검사한 범위다. 학술지 심사를 마쳤다는 자료는 찾지 못했으므로 이 문서에서는 `검증 중`으로 둔다. 증명이 맞다면 리만 가설의 반례를 찾는 기계는 영원히 멈추지 않는다. 이런 기계는 2026년 12월에 [80상태까지 줄었다](https://github.com/google-deepmind/cryptids).
