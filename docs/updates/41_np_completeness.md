# 41장. NP-완전성 (NP-Completeness)

- 원서: 41장, 276–281쪽 (1993년판)
- 상태: `미해결`
- 한 줄 요약: `P =? NP`는 2000년 밀레니엄 난제로 선정된 뒤 2026년 12월 현재도 미해결이며, 자연 증명·대수화 장벽이 규명되었고 대수적 대응 문제인 `VP ≠ VNP` 프리프린트가 검증 중이다.

## 원서의 말

원서는 Stephen Cook의 일반 변환으로 NP에 속하는 모든 문제가 충족 가능성(SAT)으로 다항시간 환원됨을 설명하고, TSP, 3-채색(G3C), 정점 덮개(VC), 분할(PRT) 등을 NP 내 대표 문제로 소개한다(`276–279쪽`). (원서 `276쪽`은 Cook이 1970년 UC 버클리 박사 과정 중 이를 발견했다고 적고 있으나, 실제로는 박사 학위 취득 뒤 조교수 시절의 연구이며 논문은 1971년 STOC에 발표되었다.)

핵심 미해결 문제로 **"P = NP?"**를 제시하며, **"항상 옳은 추측을 하는 기계의 엄청난 계산 능력에도 불구하고, 그것이 차이를 만든다는 것을 증명하지 못하고 있다(In spite of the outrageous computing power of a device that always makes the right guess, we seem unable to prove that it makes any difference!)"**고 적는다(`279–280쪽`). 원서는 외계인이 SAT의 다항시간 알고리즘을 UN 본부에 가져올 가능성은 낮으며 `P ≠ NP`일 것으로 전망한다(`280–281쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Alexander Razborov와 Steven Rudich가 **자연 증명 장벽(Natural Proofs barrier)**을 증명했다(FOCS 1994 / JCSS 1997). 암호학적 일방향 함수(의사난수 생성기)가 존재한다면 기존의 조합적 회로 하한 기법 대부분으로는 `P ≠ NP`를 증명할 수 없음을 보였다. | [Razborov & Rudich, JCSS 1997](https://doi.org/10.1006/jcss.1997.1494) | 2차 출처 |
| 2000 | 클레이 수학연구소(CMI)가 `P vs NP`를 100만 달러 상금이 걸린 **밀레니엄 7대 난제** 중 하나로 선정했고, Stephen Cook이 공식 문제 기술서를 작성했다. | [Clay Mathematics Institute, P vs NP](https://www.claymath.org/millennium/p-vs-np/) | 원문 확인 |
| 2008 | Scott Aaronson과 Avi Wigderson이 **대수화 장벽(Algebrization barrier)**을 증명했다(STOC 2008 / ACM TOCT 2009). 1975년 상대화 장벽을 돌파했던 산술화 기법(예: `IP = PSPACE`)으로도 `P vs NP`를 해결할 수 없음을 보여, 상대화·자연 증명·대수화의 3대 장벽 체계가 확립되었다. | [Aaronson & Wigderson, ACM TOCT 2009](https://doi.org/10.1145/1490270.1490272) | 2차 출처 |
| 2011 | R. Ryan Williams가 **`NEXP ⊈ ACC0`**를 증명했다(CCC 2011 / JACM 2014). 특정 회로 클래스의 비자명한 충족 가능성 알고리즘에서 비균일 회로 하한을 도출하는 '알고리즘→하한' 패러다임으로 기존 장벽을 우회하는 경로를 열었다. | [Williams, JACM 2014](https://doi.org/10.1145/2559903) | 2차 출처 |
| 2019 | William Gasarch의 제3차 `P =? NP` 설문조사(ACM SIGACT News)에서 응답자의 88%(이론 전문가층에서는 약 99%)가 `P ≠ NP`를 예상했다. 2002년(61%)과 2012년(83%)에 비해 `P ≠ NP` 합의가 한층 강해졌다. | [Gasarch, ACM SIGACT News 2019 (50:1)](https://dl.acm.org/doi/10.1145/3319627.3319636) | 2차 출처 |
| 2020 | Yanyi Liu와 Rafael Pass가 시간 유계 콜모고로프 복잡도의 평균-경우 난이도와 일방향 함수 존재성이 동치임을 증명해(FOCS 2020), 메타-복잡도(meta-complexity)를 통한 `P vs NP`·암호학 연계 연구가 본격화되었다. | [Liu & Pass, IACR ePrint 2020/423](https://eprint.iacr.org/2020/423) | 초록 확인 |
| 2025 | R. Ryan Williams가 `TIME[t] ⊆ SPACE[O(sqrt(t log t))]`를 증명해(STOC 2025), `P vs PSPACE` 방향에서 50년 만의 도약을 이루었다. | [Williams, arXiv:2502.17779](https://arxiv.org/abs/2502.17779) | 초록 확인 |
| 2026 | OpenAI가 부울 복잡도 `P vs NP`의 대수적(산술 회로) 대응 문제인 발리언트 추측 **`VP ≠ VNP`**를 증명했다는 프리프린트(및 Lean 형식화)를 공개했다(11월 23–24일). 학계 검증이 진행 중이며, 부울 본 문제인 `P vs NP` 자체를 해결하지는 않는다. | [OpenAI, VP and VNP are different (2026)](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026) | 초록 확인 |

## 2026년 12월 현재

원서 279–280쪽의 핵심 미해결 질문 `P =? NP`는 2026년 12월 현재도 풀리지 않았으며, 클레이 수학연구소의 100만 달러 상금 역시 그대로 남아 있다. 2010년 Vinay Deolalikar의 증명 시도 등 여러 해법 주장이 제기되었으나 모두 검증 과정에서 결함이 확인되었다.

지난 30여 년의 가장 큰 진전은 `P ≠ NP` 증명이 왜 어려운지를 설명하는 장벽 이론(자연 증명·대수화)이 체계화되었고, 이를 우회하는 알고리즘→회로 하한 연결, 메타-복잡도, 시간-공간 시뮬레이션, 그리고 2026년 11월 검증 단계에 들어간 대수적 복잡도(`VP ≠ VNP`) 등 인접 전선이 크게 넓어졌다는 점이다.
