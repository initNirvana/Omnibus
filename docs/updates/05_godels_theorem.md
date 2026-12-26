# 5장. 괴델의 정리 (Gödel's Theorem)

- 원서: 5장, 29–35쪽 (1993년판)
- 상태: 미해결, 진전
- 한 줄 요약: 증명되지 않은 명제의 예로 원서가 든 골드바흐 추측은 아직 미해결이다. 홀수에 대한 약한 추측은 2013년에 증명되었다.

## 원서의 말

원서는 쿠르트 괴델의 제1 불완전성 정리를 설명한다. 산술을 포함하는 건전하고 일관된 형식 체계에는 참이지만 그 안에서 증명할 수 없는 명제가 있다는 정리다(29쪽). 술어 논리와 페아노 산술의 공리, 괴델 수 매기기, `Proof(x, y, z)` 술어와 대각선 논법(`¬∃x Proof(x, g, g)`)으로 증명을 전개한다(30–35쪽).

이어 원서는 지금 수학자들이 증명하려 애쓰는 명제 가운데 참인데도 끝내 증명하지 못할 것이 있을지 묻는다. 그 예로 골드바흐 추측(모든 짝수는 두 소수의 합)을 들며, 아직 아무도 증명하지 못했지만 대부분의 수학자가 참이라고 생각한다고 적는다(35쪽). 수학을 기계적으로 형식화하려다 드러난 이 한계가 몇 년 뒤 컴퓨터로 계산할 수 없는 문제(59장)의 발견으로 이어졌다고도 한다(35쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1995 | Olivier Ramaré가 모든 짝수는 많아야 6개 소수의 합임을 증명했다. | [Ramaré, Ann. Sc. Norm. Super. Pisa 1995](https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0/) · [Tao의 논문 초록에서 인용](https://arxiv.org/abs/1201.6656) | 2차 출처 |
| 2005 | Russell O'Connor가 증명 보조기(증명의 모든 단계를 검사하는 프로그램) Coq로 산술의 괴델-로서 불완전성 정리를 검증했다. | [O'Connor, arXiv:cs/0505034](https://arxiv.org/abs/cs/0505034) | 초록 확인 |
| 2012 | Terence Tao가 1보다 큰 모든 홀수는 많아야 5개 소수의 합임을 증명했다. | [Tao, arXiv:1201.6656](https://arxiv.org/abs/1201.6656) | 초록 확인 |
| 2013 | Harald Helfgott가 약한 골드바흐 추측의 증명을 공개했다. 5보다 큰 모든 홀수는 세 소수의 합이라는 명제다. 2015년에 책 원고로 정리했다. | [Helfgott, arXiv:1312.7748](https://arxiv.org/abs/1312.7748) · [arXiv:1501.05438](https://arxiv.org/abs/1501.05438) | 초록 확인 |
| 2013 | Tomás Oliveira e Silva 등이 골드바흐 추측을 $4 \times 10^{18}$까지 확인한 결과를 발표했다. 계산은 2012년에 끝났고, 두 번 계산해 맞춰 본 범위는 $4 \times 10^{17}$까지다. | [Oliveira e Silva, Goldbach verification](https://sweet.ua.pt/tos/goldbach.html) · [논문](https://doi.org/10.1090/S0025-5718-2013-02787-1) | 원문 확인 |
| 2015 | Lawrence C. Paulson이 Isabelle/HOL로 괴델의 두 불완전성 정리를 모두 검증한 논문을 냈다. 증명 코드는 2013년에 공개했다. 제2정리를 기계로 검증한 첫 사례다. | [Paulson, arXiv:2104.13792](https://arxiv.org/abs/2104.13792) · [증명 코드](https://www.isa-afp.org/entries/Incompleteness.html) | 초록 확인 |
| 2016 | Adam Yedidia와 Scott Aaronson이 7,910상태 튜링 기계를 만들었다. ZFC(현대 수학의 표준 공리계)에 모순이 없다면, 이 기계가 영원히 돈다는 사실을 ZFC로는 증명할 수 없다. 같은 해 Stefan O'Rear가 이런 기계를 748상태로 줄였다. | [Yedidia & Aaronson, arXiv:1605.04343](https://arxiv.org/abs/1605.04343) · [bbchallenge Wiki](https://wiki.bbchallenge.org/wiki/Logical_independence) | 초록 확인 |
| 2023 | Johannes Riebel이 학사 논문에서 748상태 구성을 정리하고, 같은 성질의 기계를 745상태로 줄였다. | [Riebel의 학사 논문](https://www.ingo-blechschmidt.eu/assets/bachelor-thesis-undecidability-bb748.pdf) · [bbchallenge Wiki](https://wiki.bbchallenge.org/wiki/Logical_independence) | 원문 확인 |
| 2024–2026 | 같은 성질의 기계가 2024년 636상태, 2025년 432상태로 줄었다. 2026년 12월에는 AI의 도움으로 더 줄었다. 위키에 Lean으로 검증했다고 표시된 기록은 155상태(12월 12일, James Chang)다. 글로 쓴 증명만 있는 145상태(12월 21일, R. Gutin)는 검증 중이다. | [bbchallenge Wiki, Logical independence](https://wiki.bbchallenge.org/wiki/Logical_independence) | 원문 확인 |
| 2026 | Helfgott의 약한 추측 증명이 11월에 증명 보조기 Lean으로 검사되었다. 공개된 코드는 이미 발표된 수치 계산 결과 두 가지를 가정으로 둔다. | [Quanta](https://www.quantamagazine.org/updates/transformation/ais-ability-to-autoformalize-proofs-is-changing-math/) · [증명 코드](https://github.com/calr3/ternary-goldbach) | 원문 확인 |
| 2026 | Nero Ziyu Li와 Zihao Shen이 4 이상의 모든 짝수는 소수 하나에 소인수가 많아야 두 개인 수를 더한 값이라고 발표했다. 천징룬의 1966년 정리는 충분히 큰 짝수만 다뤘다. 저자들은 Lean으로 형식화했다고 하지만 심사 전 논문이라 검증 중이다. | [Li & Shen, arXiv:2612.02559](https://arxiv.org/abs/2612.02559) | 원문 확인 |

## 2026년 12월 현재

원서(35쪽)가 예로 든 골드바흐 추측은 여전히 미해결이다. $4 \times 10^{18}$까지는 반례가 없고, 홀수에 대한 약한 추측은 증명되었다. 원래 추측이 어떤 공리계에서 증명할 수 없는 명제인지도 밝혀지지 않았다.

2026년 11월에는 AI로 찾은 [리만 가설의 Lean 증명](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)이 공개되었다. Lean 재단(Lean FRO)과 Mathlib Initiative는 명제와 증명이 옳다고 확인했고, 사람이 내용을 읽는 [검토](https://arxiv.org/abs/2612.08225)는 진행 중이다. 이 검토는 읽기 쉽게 다시 쓴 증명을 803개 단위로 나누고, 두 사람이 따로 승인해야 통과로 친다. 공개 검토 현황([Riemann Proof Atlas](https://ahmadhassant.github.io/riemann-proof-atlas/))에 따르면 12월 26일까지 통과한 단위는 4개다. 위에 적은 Li와 Shen의 논문도 이때 함께 공개된 일반화된 리만 가설의 증명을 이용한다. 리만 가설이 참이라고 해서 골드바흐 추측이 바로 따라 나오지는 않는다.

괴델의 정리 자체는 이제 Coq(현 Rocq), Isabelle/HOL, [Lean 4](https://arxiv.org/abs/2609.13780)로 검증되어 있다. 멈추는지를 ZFC로 결정할 수 없는 튜링 기계도 2016년 7,910상태에서 2026년 12월 155상태(글로 쓴 증명까지 치면 145상태)로 작아졌다.
