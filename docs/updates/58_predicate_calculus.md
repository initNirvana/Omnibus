# 58장. 술어 논리 (Predicate Calculus)

- 원서: 58장, 382–390쪽 (1993년판)
- 상태: 진전, 검증 중
- 한 줄 요약: 1996년 자동 증명기가 로빈스 문제를 풀었고, 2026년에는 AI의 도움으로 쓴 리만 가설 증명이 기계 검사를 통과했다. 사람의 심사는 남아 있다.

## 원서의 말

원서는 1차 술어 논리의 문법과 해석을 정의하고, 임의의 논리식이 충족 가능한지(참이 되는 해석이 있는지) 가리는 절차는 없다고 말한다(386쪽). 러셀과 화이트헤드의 *Principia Mathematica*를 들며 사실상 수학 전체를 술어 논리로 쓸 수 있다고도 한다(385쪽).

프로그램이 정리를 스스로 증명할 수 있느냐는 물음에는 Robinson이 1965년에 찾은 도출법(resolution, 두 절에서 서로 반대되는 부분을 지워 새 절을 얻는 규칙)을 답으로 소개한다. 개발 중인 "제5세대 컴퓨터"는 사실상 모든 시간을 정리 증명에 쓸지도 모른다고 전한다(383–384쪽). 실제 증명기는 꽤 맹목적으로 절을 쌓아 가며(389쪽), 강 건너기보다 훨씬 복잡한 문제에서는 도출법으로 계산하기가 버거워진다고 평가한다(390쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Bachmair와 Ganzinger가 등호가 있는 논리식을 다루는 중첩(superposition) 계산법을 정리했다. 도출법에 순서 제약과 단순화를 더해 쓸모없는 절을 줄인다. 이후 Vampire와 E 같은 주요 증명기의 바탕이 되었다. | [Bachmair & Ganzinger, *J. Logic Comput.* 4(3), 217–247 (1994)](https://doi.org/10.1093/logcom/4.3.217) | 초록 확인 |
| 1996 | William McCune의 자동 증명기 EQP가 모든 로빈스 대수는 불 대수임을 증명했다(논문은 1997년). 1930년대부터 풀리지 않던 문제다. 성공한 탐색에는 약 8일이 걸렸다. 훨씬 복잡한 문제는 버겁다던 390쪽의 한계를 넘어선 사례다. 같은 해 자동 증명기 대회 CASC도 시작되었다. | [McCune, Robbins Algebras Are Boolean](https://www.cs.unm.edu/~mccune/papers/robbins/), [CASC-13 (1996)](https://tptp.org/CASC/13/) | 원문 확인 |
| 2005 | Georges Gonthier가 4색 정리의 증명 전체를 Coq로 검사했다(해설은 2008년 출간). Coq는 사람이 쓴 증명을 기계가 한 단계씩 확인하는 증명 보조기다. | [Gonthier, A computer-checked proof of the Four Colour Theorem](https://www.cl.cam.ac.uk/~lp15/Pages/4colproof.pdf) | 원문 확인 |
| 2008 | de Moura와 Bjørner가 Z3를 발표했다. 논리식에 산술과 배열 같은 이론을 더해 푸는 SMT 솔버로, 소프트웨어 검증에 널리 쓰인다. | [de Moura & Bjørner, TACAS 2008 (Springer)](https://link.springer.com/chapter/10.1007/978-3-540-78800-3_24) | 초록 확인 |
| 2013 | Kovács와 Voronkov가 1차 논리 증명기 Vampire의 구조와 쓰는 법을 정리했다. 새 절을 계속 끌어내며 모순을 찾는 방식은 원서의 도출법(389쪽)과 같고, 필요 없는 절을 버리는 기술이 다르다. | [Kovács & Voronkov, CAV 2013 (Springer)](https://link.springer.com/chapter/10.1007/978-3-642-39799-8_1) | 초록 확인 |
| 2015–2017 | Hales 등이 공을 가장 빽빽하게 쌓는 방법에 관한 케플러 추측의 형식 증명을 공개했다(2017년 출간). HOL Light와 Isabelle로 검사했다. 수학 전체를 논리로 쓴다는 생각(385쪽)을 큰 정리에서 실제로 해 보인 예다. | [Hales et al., arXiv:1501.02155](https://arxiv.org/abs/1501.02155), [*Forum of Mathematics, Pi* 5, e2 (2017)](https://doi.org/10.1017/fmp.2017.1) | 초록 확인 |
| 2021–2022 | 증명 보조기 Lean 4(2021)와 SMT 솔버 cvc5(2022)가 발표되었다. Lean 4는 수학 라이브러리 Mathlib의 바탕이 되었고, 아래의 AI 증명도 Lean으로 쓴다. | [de Moura & Ullrich, CADE-28 (2021, Springer)](https://link.springer.com/chapter/10.1007/978-3-030-79876-5_37), [Barbosa et al., TACAS 2022 (Springer)](https://link.springer.com/chapter/10.1007/978-3-030-99524-9_24) | 초록 확인 |
| 2024 | Google DeepMind의 AlphaProof가 국제수학올림피아드(IMO)에서 기하가 아닌 다섯 문제 중 셋을 Lean의 언어로 풀었다. 기하 문제를 푼 AlphaGeometry 2와 합쳐 은메달 수준의 점수였다. 논문은 2025년에 나왔다. | [Hubert et al., *Nature* (2025), 논문 소개](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/), [DeepMind 발표 (2024-07)](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) | 초록 확인 |
| 2024–2025 | Terence Tao를 비롯한 34명이 연산 하나로 쓴 간단한 등식 법칙 4,694개를 놓고, 한 법칙에서 다른 법칙이 따라 나오는지를 22,028,942가지 짝 모두에 대해 가려냈다. 사람이 쓴 증명과 Vampire 같은 자동 증명기의 결과를 모아 Lean으로 검사했다. 2024년 9월에 시작했고 논문은 2025년 12월에 공개했다. | [Bolan et al., arXiv:2512.07087](https://arxiv.org/abs/2512.07087) | 원문 확인 |
| 2025 | Harmonic의 Aristotle이 2025년 IMO 여섯 문제 중 다섯을 풀고 Lean 증명을 공개했다. 개발진은 금메달에 해당하는 성적이라고 밝혔다. | [Achim et al., arXiv:2510.01346](https://arxiv.org/abs/2510.01346), [Harmonic IMO2025 저장소](https://github.com/harmonic-ai/IMO2025) | 초록 확인 |
| 2026 | 7월에 Lean의 핵심 검사 프로그램에서 거짓 명제를 통과시키는 버그가 드러났다. 콜라츠 추측을 반증했다는 코드가 이 버그를 이용해 검사를 통과했다. AI의 도움으로 만든 코드였다. 따로 만든 검사기 nanoda의 옛 버전도 다른 버그 때문에 걸러 내지 못했다. 개발진은 신고를 받고 한 시간 만에 수정안을 올렸다. Lean의 이론이 아니라 구현에 생긴 결함이라고 설명했다. | [de Moura의 사후 보고 (2026-08-01)](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/) | 원문 확인 |
| 2026 | `검증 중` 11월 20일 Levent Alpöge가 Anthropic의 AI 모델 Claude의 도움으로 쓴 리만 가설의 Lean 증명을 공개했다. 분량은 약 1,700만 줄이다. 다음 날 Lean FRO와 Mathlib Initiative가 명제가 바르게 적혔고 증명이 여러 검사기를 통과했다고 확인했다. 11월 25일에는 Anthropic의 Luke Sernau 등이 같은 정리의 짧은 증명을 공개했다. 빈 줄과 주석을 빼면 약 7만 6,000줄이다. 학술지의 동료 심사를 마쳤다는 기록은 찾지 못했다. | [Lean FRO와 Mathlib Initiative의 성명 (2026-11-21)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [Sutherland의 짧은 증명 검사](https://math.mit.edu/~drew/shortgrh/), [Banks의 해설, arXiv:2612.09198](https://arxiv.org/abs/2612.09198), [Schiller의 독립 검사, arXiv:2611.37492](https://arxiv.org/abs/2611.37492) | 원문 확인 (성명과 검사 기록), 초록 확인 (논문) |

## 2026년 12월 현재

임의의 논리식이 충족 가능한지 가리는 절차는 여전히 없다(386쪽). 증명된 정리라서 바뀌지 않는다. 도출법에 바탕을 둔 제5세대 컴퓨터(383쪽)는 널리 쓰이는 제품이 되지 못했다.

훨씬 복잡한 문제는 버겁다던 평가(390쪽)는 이제 많이 달라졌다. 자동 증명기는 미해결 문제를 풀었고 SMT 솔버는 프로그램 검증에 쓰인다. 수학을 논리로 쓰는 일(385쪽)도 증명 보조기 덕분에 현실이 되었다. 그래도 증명을 스스로 찾는 일과 사람이나 AI가 쓴 증명을 검사하는 일은 다르다. 리만 가설에서 기계가 확인한 것은 증명이 옳다는 사실이다. 그 내용을 사람이 이해하고 심사하는 일은 이제 시작되었다.

12월 19일에는 OpenAI의 AI가 버치-스위너턴다이어 추측의 약한 형태를 증명했다는 문서와 Lean 코드가 공개되었다. 타원곡선이라는 방정식의 유리수 해에 관한 추측이고, 리만 가설처럼 상금이 걸린 밀레니엄 문제다. MIT의 Andrew Sutherland가 [여러 검사기로 확인했지만](https://math.mit.edu/~drew/openai-bsd/) 사람의 심사는 남아 있어 검증 중이다. 상금을 건 클레이 수학연구소는 [12월 23일 성명](https://www.claymath.org/news/millennium-prize-problems-update-2/)에서 두 발표 모두 사람이 엄밀하게 이해하기까지는 험난할 것이라고 적었다.
