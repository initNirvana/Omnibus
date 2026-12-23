# 39장. 계산 불가능한 함수 (Noncomputable Functions)

- 원서: 39장, 265–268쪽 (1993년판)
- 상태: `풀림, 미해결`
- 한 줄 요약: 5상태 바쁜 비버($\Sigma(5)=4,098$, $S(5)=47,176,870$)와 페르마의 마지막 정리는 증명되었으나, 6상태 바쁜 비버와 골드바흐 추측은 미해결로 남아 있다.

## 원서의 말

원서는 티보르 라도(Tibor Radó, 1962)가 제안한 바쁜 비버(busy beaver) 문제를 소개한다(265–266쪽). 빈 테이프에서 시작해 정지하는 $n$상태 2기호 튜링 기계가 남길 수 있는 `1`의 최댓값을 $\Sigma(n)$이라 할 때, 당시 알려진 값으로 $\Sigma(1)=1$, $\Sigma(2)=4$, $\Sigma(3)=6$, $\Sigma(4)=13$, $\Sigma(5) \ge 4098$을 표로 제시한다(266쪽).

원서는 1989년 위르겐 분트로크(Jürgen Buntrock)와 하이너 마르크센(Heiner Marxen)이 찾은 5상태 기계의 전이표를 싣고, $n=5$에서조차 하한을 높이는 일이 쉽지 않다고 적는다(267–268쪽). 이어 작은 튜링 기계가 "페르마의 마지막 '정리'"(Fermat's last "theorem")나 "골드바흐 추측"(모든 짝수는 두 소수의 합) 같은 미증명 수학 추측을 부호화할 수 있기 때문에 바쁜 비버 문제가 극도로 어렵다고 설명하며, "일부 이론가들은 $\Sigma(6)$조차 영영 계산하지 못할 것이라 의심한다"("Some theorists doubt that we shall ever compute even $\Sigma(6)$")고 덧붙인다(268쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1995 | 앤드루 와일스(Andrew Wiles)가 페르마의 마지막 정리를 증명한 논문을 발표하여, 268쪽의 미증명 추측 예시 중 하나가 해결되었다. | [Andrew Wiles, *Annals of Mathematics* 141(3)](https://annals.math.princeton.edu/1995/141-3/p01) | 초록 확인 |
| 2000–2001 | 마르크센과 분트로크가 6상태 기계 하한을 1990년의 $\Sigma(6) \ge 9.55 \times 10^7$에서 $\Sigma(6) > 1.29 \times 10^{865}$, $S(6) > 3.00 \times 10^{1730}$까지 끌어올렸다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB(6)) | 원문 확인 |
| 2007–2010 | 테리·숀 리고키(2007)가 $\Sigma(6) > 4.64 \times 10^{1439}$를, 파벨 크로피츠(Pavel Kropitz, 2010)가 $\Sigma(6) > 3.51 \times 10^{18267}$($S(6) > 7.41 \times 10^{36534}$)를 달성했다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB(6)) | 원문 확인 |
| 2013 | 하랄드 헬프고트(Harald Helfgott)가 약한 골드바흐 추측(7 이상의 홀수는 세 소수의 합)을 증명했다. 다만 268쪽이 언급한 짝수에 대한 강한 골드바흐 추측은 여전히 미해결이다. | [H. A. Helfgott, arXiv:1305.2897](https://arxiv.org/abs/1305.2897) | 초록 확인 |
| 2016 | 애덤 예디디아(Adam Yedidia)와 스콧 아론슨(Scott Aaronson)이 ZFC 집합론과 독립인 7,910상태 튜링 기계와 골드바흐·리만 가설 검증 기계를 구성했고, 같은 해 스테판 오리어(Stefan O'Rear)가 ZF 독립 상한을 748상태로 줄였다. | [Yedidia & Aaronson, arXiv:1605.04343](https://arxiv.org/abs/1605.04343) / [BusyBeaverWiki, Logical independence](https://wiki.bbchallenge.org/wiki/Logical_independence) | 초록 확인 |
| 2022 | 파벨 크로피츠가 6상태 하한을 $S(6) > 10\uparrow\uparrow 15.60$으로 경신했다. 같은 해 `bbchallenge.org`가 공개되어 5상태 바쁜 비버 증명을 위한 온라인 협업이 시작되었다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB(6)) / [BB(5)](https://wiki.bbchallenge.org/wiki/BB(5)) | 원문 확인 |
| 2024 | 6월 `mxdys`와 `Racheline`이 콜라츠 추측과 유사한 미해결 문제와 동치인 6상태 기계 **안티히드라(Antihydra)**를 발견해 $BB(6)$ 결정의 본질적 난이도를 드러냈다. | [BusyBeaverWiki, Antihydra](https://wiki.bbchallenge.org/wiki/Antihydra) | 원문 확인 |
| 2024 | 7월 `bbchallenge` 협업(`mxdys` 등)이 Coq(현 Rocq) 증명 보조기로 $S(5) = 47,176,870$과 $\Sigma(5) = 4,098$을 정형 증명했다(2025년 9월 논문 공개, 2026년 3월 개정). 267쪽에 실린 마르크센-분트로크 기계는 $\Sigma(5)=4,098$을 달성하는 두 최종 우승 기계 중 하나로 확정되었다. | [The bbchallenge Collaboration, arXiv:2509.12337](https://arxiv.org/abs/2509.12337) / [Coq-BB5](https://github.com/ccz181078/Coq-BB5) | 원문 확인 |
| 2024 | 10월 골드바흐 추측의 반례가 있을 때만 정지하는 **25상태** 2기호 튜링 기계가 Lean 4로 정형 검증되어, 268쪽의 서술이 구체적 상태 수로 확인되었다. | [lengyijun/goldbach_tm (GitHub)](https://github.com/lengyijun/goldbach_tm) | 원문 확인 |
| 2025 | 6월 `mxdys`가 새 6상태 정지 기계를 찾아 하한을 $S(6) > \Sigma(6) > 10\uparrow\uparrow 10\uparrow\uparrow 10\uparrow\uparrow 8.10$까지 끌어올렸다. | [BusyBeaverWiki, BB(6)](https://wiki.bbchallenge.org/wiki/BB(6)) | 원문 확인 |
| 2026 | 10–12월 AI 지원 구성과 Lean/Rocq 정형화가 결합되며 ZF 집합론으로 결정 불가능한 튜링 기계의 상태 수 상한이 155상태(12월 12일, Lean 검증)를 거쳐 145상태(12월 21일, 논문 증명)까지 낮아졌다($6 \le N_{\text{ZF}} \le 145$). | [BusyBeaverWiki, Logical independence](https://wiki.bbchallenge.org/wiki/Logical_independence) | 원문 확인 |

## 2026년 12월 현재

원서 266–267쪽이 미확정 하한($\Sigma(5) \ge 4098$)으로 남겼던 5상태 바쁜 비버 문제는 2024년 `bbchallenge` 협업의 Coq 정형 증명으로 완전히 풀렸다. 1억 8,138만여 개의 5상태 기계를 전수 분류한 결과 $\Sigma(5)=4,098$과 최대 스텝 수 $S(5)=47,176,870$이 확정되었으며, 원서 267쪽의 1989년 마르크센-분트로크 기계도 실제로 $\Sigma(5)$의 최댓값을 달성하는 우승 기계 중 하나임이 밝혀졌다. 268쪽이 미증명 추측으로 꼽은 페르마의 마지막 정리 역시 1995년 와일스의 증명으로 해결되었다.

반면 원서 268쪽의 나머지 전망은 여전히 유효하거나 오히려 더 날카로워졌다. 짝수에 대한 골드바흐 추측은 아직 풀리지 않았으며, 이를 부호화하는 25상태 튜링 기계가 Lean 4로 검증되었다. $\Sigma(6)$ 역시 하한만 $10\uparrow\uparrow 10\uparrow\uparrow 10\uparrow\uparrow 8.10$ 이상으로 치솟았을 뿐, 2024년 발견된 안티히드라 등 콜라츠형 미결정 기계들 때문에 정확한 값을 구하는 일은 요원하다. 나아가 2026년 말 기준 ZF 공리계와 독립인 튜링 기계가 145상태까지 작아지면서, 작은 상태 수에서 이미 표준 수학의 증명 한계에 부딪힌다는 사실이 구체적으로 확인되고 있다.
