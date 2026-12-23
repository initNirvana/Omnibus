# 41장. NP-완전성 (NP-Completeness)

- 원서: 41장, 276–281쪽 (1993년판)
- 상태: 미해결
- 한 줄 요약: P와 NP가 같은지는 2026년 12월에도 미해결이다. 2000년에 100만 달러가 걸린 밀레니엄 문제로 뽑혔다.

## 원서의 말

원서는 NP에 속하는 모든 문제를 충족 가능성(SAT)으로 바꾸는 Stephen Cook의 일반 변환을 설명하고, 외판원 문제(TSP), 3-채색(G3C), 정점 덮개(VC), 분할(PRT) 등을 NP의 대표 문제로 소개한다(`276–279쪽`). 원서 `276쪽`은 Cook이 1970년 UC 버클리 박사 과정 중에 이를 발견했다고 적었지만 사실과 다르다. Cook은 1966년 하버드에서 박사 학위를 받고 1970년까지 버클리에서 가르쳤으며, NP-완전성은 1971년 논문을 발표하기 직전에 떠올렸다고 [회고했다](https://www.inf.unibz.it/~calvanese/teaching/11-12-tc/material/interview-stephen-cook-CACM-2012-01.pdf).

이어 유명한 질문 "P = NP?"를 제시하고, "항상 옳은 추측을 하는 기계의 엄청난 계산 능력에도 불구하고, 그것이 차이를 만든다는 것을 증명하지 못하는 듯하다(In spite of the outrageous computing power of a device that always makes the right guess, we seem unable to prove that it makes any difference!)"라고 적는다(`279–280쪽`). 외계인이 SAT의 다항시간 알고리즘을 유엔 본부에 가져온다는 상상도 들려준다. 그래도 위 질문의 답은 '아니다'일 것이라고 짐작한다(`280–281쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Razborov와 Rudich가 자연 증명 장벽(Natural Proofs barrier)을 발표했다(STOC 1994, 정식판 1997년). 회로가 커야 함을 보인 기존 증명은 대개 한 가지 틀을 따른다. 충분히 강한 의사난수 생성기가 있다면 그 틀로는 `P ≠ NP`를 증명할 수 없다. | [Razborov & Rudich, Natural Proofs](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/natural.pdf), [STOC 1994 서지](https://bibtex.github.io/STOC-1994-RazborovR.html) | 초록 확인 |
| 2000 | 클레이 수학연구소가 `P vs NP`를 100만 달러 상금이 걸린 밀레니엄 문제 일곱 개 중 하나로 선정했다. 공식 문제 설명은 Stephen Cook이 썼다. | [Clay Mathematics Institute, P vs NP](https://www.claymath.org/millennium/p-vs-np/) | 원문 확인 |
| 2008 | Aaronson과 Wigderson이 대수화 장벽(Algebrization barrier)을 발표했다(정식판 2009년). 상대화와 자연 증명이라는 두 장벽을 함께 넘은 기법에도 한계가 있어 `P ≠ NP`를 증명하려면 새로운 방법이 필요하다는 내용이다. | [Aaronson & Wigderson, ACM TOCT 2009](https://doi.org/10.1145/1490270.1490272) | 초록 확인 |
| 2011 | Williams가 `NEXP ⊈ ACC0`를 증명했다(정식판 2014년). 비결정적 지수 시간에 푸는 문제 가운데 특정한 종류의 작은 회로로는 계산할 수 없는 것이 있다는 뜻이다. 충족 가능성을 조금 빨리 푸는 알고리즘에서 회로의 한계를 끌어냈다. | [Williams, JACM 2014](https://doi.org/10.1145/2559903) | 초록 확인 |
| 2019 | Gasarch의 세 번째 설문에서 응답자 124명 중 88%가 `P ≠ NP`를 예상했다. 2002년에는 61%, 2012년에는 83%였다. 이 문제를 깊이 생각해 온 전문가만 보면 99%였다. | [Gasarch, SIGACT News 50:1](https://www.cs.umd.edu/users/gasarch/papers/poll3.pdf) | 원문 확인 |
| 2020 | Liu와 Pass가 두 물음이 같은 문제임을 증명했다(FOCS 2020). 하나는 암호학의 일방향 함수가 존재하느냐는 것이고, 다른 하나는 시간을 제한한 콜모고로프 복잡도를 구하는 일이 평균적으로 어려우냐는 것이다. 일방향 함수가 있다면 `P ≠ NP`다. | [Liu & Pass, IACR ePrint 2020/423](https://eprint.iacr.org/2020/423) | 초록 확인 |
| 2025 | Williams가 시간 $t$의 계산을 $O(\sqrt{t \log t})$ 공간으로 흉내 낼 수 있음을 증명했다(STOC 2025, 2026년 JACM 게재). `P vs NP`와 나란한 문제인 `P vs PSPACE` 쪽에서 50년 만에 나온 개선이다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779), [JACM 2026](https://doi.org/10.1145/3798104) | 초록 확인 |
| 2026 | 11월 23일 Anthropic이, 몇 시간 뒤 OpenAI가 `VP ≠ VNP`를 증명했다고 발표했다. 덧셈과 곱셈으로 식을 계산하는 회로에서 `P vs NP`에 해당하는 문제로, Valiant가 1979년에 내놓은 추측이다. 두 증명 모두 Lean으로 확인했으나 검증 중이다. `P vs NP`의 답은 아니다. | [Anthropic, VP vs VNP](https://github.com/anthropics/formal-math/tree/main/vp-vnp), [OpenAI, VP and VNP are different](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026) | 초록 확인 |

## 2026년 12월 현재

`P =? NP`는 풀리지 않았고 클레이 수학연구소도 미해결로 표시한다. 2010년 Vinay Deolalikar의 시도를 비롯해 풀었다는 주장이 여러 번 나왔지만 인정받은 것은 없다. 증명이 왜 어려운지를 설명하는 장벽은 원서 이후 두 가지가 더 밝혀졌다.

`VP ≠ VNP` 주장은 다음 범위까지 확인되었다.

- **기계 확인**: 두 회사의 Lean 증명에는 VP와 VNP가 다르다는 명제가 들어 있다. OpenAI는 다음 날 [더 강한 결과를 담은 논문](https://github.com/openai/math/tree/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026)을 냈다. VP보다 작은 두 부류까지 모두 서로 다르다는 내용이며 이것도 Lean 증명이 있다. OpenAI 논문의 더 자세한 하한 일부는 [Lean 증명에서 빠져 있다](https://github.com/openai/math/blob/main/lean/docs/379.md).
- **사람의 확인**: Anthropic은 공개할 때 증명을 확인한 수학자가 없다고 밝혔고, [저장소의 이 문구](https://github.com/anthropics/formal-math/tree/main/vp-vnp)는 12월 24일에도 그대로다. 12월 18일 [기사](https://phys.org/news/2026-12-ai-proof-valiant-year-conjecture.html)도 아직 검증 중이라고 전한다. 복잡도 이론가 Fortnow는 이를 [올해의 결과](https://blog.computationalcomplexity.org/2026/12/2026-complexity-year-in-review.html)로 꼽으면서도 `P vs NP`를 푸는 데는 도움이 되지 않는다고 적었다.
