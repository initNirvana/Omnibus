# 5장. 괴델의 정리 (Gödel's Theorem)

- 원서: 5장, 29–35쪽 (1993년판)
- 상태: `미해결, 진전`
- 한 줄 요약: 원서가 불완전성의 유력 후보로 든 강한 골드바흐 추측은 2026년 12월에도 미해결이지만 약한 추측은 풀렸고, 괴델 정리의 기계 검증과 ZFC 독립 튜링 기계의 최소 상태 수는 145~155상태까지 줄었다.

## 원서의 말

원서는 쿠르트 괴델의 제1 불완전성 정리를 설명하며, 산술을 포함하는 건전하고 일관된 형식 체계에는 참이지만 형식적·단계적 결정 절차로 증명할 수 없는 명제가 존재한다고 정리한다(29쪽). 술어 논리 공리와 페아노 산술 공리, 괴델 수 매기기, `Proof(x, y, z)` 술어와 대각선 논법(`¬∃x Proof(x, g, g)`)을 통해 정리의 증명을 전개한다(30–35쪽).

이어 원서는 "수학자들이 바로 지금도 증명하려 하지만 영원히 증명하지 못할 참인 명제가 있는가?"라고 물으며, **골드바흐 추측**(모든 짝수는 두 소수의 합)을 아직 아무도 증명하지 못했지만 대부분 참이라고 믿는 대표 사례로 든다(35쪽). 또한 수학을 기계적으로 형식화하려다 드러난 이 한계가 몇 년 뒤 컴퓨터의 계산 불가능성(59장) 발견과 나란히 이어졌다고 적는다(35쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1995 | Olivier Ramaré가 4 이상의 모든 짝수는 최대 6개 소수의 합으로 표현됨을 증명했다. | [Ramaré, Ann. Sc. Norm. Super. Pisa 1995](https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0/) | 초록 확인 |
| 2005 | Russell O'Connor가 Coq 증명 보조기에서 페아노 산술의 괴델-로서 제1 불완전성 정리를 기계 검증했다. | [O'Connor, arXiv:cs/0505034](https://arxiv.org/abs/cs/0505034) | 초록 확인 |
| 2012 | Terence Tao가 1보다 큰 모든 홀수는 최대 5개 소수의 합임을 증명했다. | [Tao, arXiv:1201.6656](https://arxiv.org/abs/1201.6656) | 초록 확인 |
| 2013 | Harald Helfgott이 5보다 큰 모든 홀수는 세 소수의 합이라는 약한(삼진) 골드바흐 추측의 증명을 공개했다(2015년 단행본 프리프린트로 정리). | [Helfgott, arXiv:1312.7748](https://arxiv.org/abs/1312.7748) · [arXiv:1501.05438](https://arxiv.org/abs/1501.05438) | 초록 확인 |
| 2014 | Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi가 강한(이진) 골드바흐 추측을 $4 \times 10^{18}$까지 수치 검증한 결과를 발표했다(계산 완료 2012년). | [Oliveira e Silva, Goldbach verification](https://sweet.ua.pt/tos/goldbach.html) | 원문 확인 |
| 2015 | Lawrence C. Paulson이 Isabelle/HOL과 유전적 유한 집합론을 이용해 괴델의 제1·제2 불완전성 정리를 모두 기계 검증했다. | [Paulson, JAR 2015 / arXiv:2104.13792](https://arxiv.org/abs/2104.13792) | 초록 확인 |
| 2016 | Adam Yedidia와 Scott Aaronson이 ZFC 일관성과 동치인 정지 문제를 구현한 7,910상태 튜링 기계를 구성해 `BB(7910)`의 ZFC 독립성을 보였고, 같은 해 Stefan O'Rear가 이를 748상태로 줄였다. | [Yedidia & Aaronson, arXiv:1605.04343](https://arxiv.org/abs/1605.04343) | 초록 확인 |
| 2023 | Johannes Riebel이 학사 논문에서 748상태 구성을 정리하고 ZFC 독립 튜링 기계를 745상태로 줄였다. | [bbchallenge Wiki, Independence from ZFC](https://wiki.bbchallenge.org/wiki/Independence_from_ZFC) | 원문 확인 |
| 2024–2026 | bbchallenge 커뮤니티와 AI 보조 증명 탐색을 통해 ZF/ZFC 독립 튜링 기계의 상태 수 상한이 2024년 636상태, 2025년 432상태를 거쳐 2026년 12월에는 Lean 형식 검증 기준 155상태(12월 12일, James Chang), 지면 증명 기준 145상태(12월 21일, R. Gutin)까지 줄어들었다. | [bbchallenge Wiki, Independence from ZFC](https://wiki.bbchallenge.org/wiki/Independence_from_ZFC) | 원문 확인 |

## 2026년 12월 현재

괴델의 불완전성 정리 자체는 불변의 수학 정리이며, 이제는 Coq(현 Rocq)과 Isabelle/HOL 같은 증명 보조기 안에서 정리 자체가 기계적으로 검증되어 있다.

원서(35쪽)가 구체적 사례로 든 강한(이진) 골드바흐 추측은 2026년 12월 현재 여전히 미해결이다. 다만 5보다 큰 모든 홀수에 대한 약한 골드바흐 추측은 Helfgott(2013)이 증명했고, 강한 추측도 $4 \times 10^{18}$까지 반례가 없음이 교차 검증되었다.

한편 원서가 언급한 형식 논리의 한계와 계산 불가능성의 연결(35쪽)은 구체적인 크기 경계로 좁혀졌다. ZFC 공리계에서 정지 여부가 독립인 튜링 기계의 상태 수 상한이 2016년 7,910상태에서 2026년 12월 145상태(Lean 형식 검증 155상태)까지 축소되어, 괴델 불완전성이 매우 작은 계산 장치에서도 드러남이 확인되고 있다.
