# 64장. 논리 프로그래밍 (Logic Programming)

- 원서: 64장, 420–426쪽 (1993년판)
- 상태: 전제 바뀜
- 한 줄 요약: Prolog를 기본 언어로 삼으려던 제5세대 컴퓨터는 상품이 되지 못했다. 논리 프로그래밍은 특정 분야의 도구로 남았다.

## 원서의 말

원서는 논리 프로그래밍을 새 세대의 언어로 소개한다. 푸는 순서가 아니라 답이 갖춰야 할 성질을 적는 언어다. 가장 잘 알려진 언어 **Prolog**는 1976년 프랑스 마르세유에서 만들어졌고, 제5세대라 불리는 새로운 병렬 컴퓨터의 기본 언어로 제안되었다고 쓴다(420쪽).

이어 가계도로 단일화와 되짚기(backtracking)를 설명하고(421–424쪽), **전문가 시스템**에서 Prolog가 맡는 일을 보여 준다. 감염 진단, 광물 탐사, 기계 수리, 법률 판단에 이미 그런 시스템이 있다고 한다(424쪽). 체스 프로그램에 논리 프로그래밍을 잘 쓰지 않는 까닭은 아직 다수인 순차 컴퓨터에서 꽤 느리기 때문이라고 본다. 논리 프로그램에는 많은 가지를 한꺼번에 시험할 수 있는 병렬 컴퓨터가 맞는다고 말한다(425쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | Prolog를 만든 Colmerauer와 Roussel이 언어의 역사를 정리했다. 1971년 말에 첫 판이 나왔고, 이름은 1972년에 지었다. 1972년 말에는 더 완성된 판이 나왔다. 원서의 1976년(420쪽)과 다르다. | [Colmerauer & Roussel, The birth of Prolog](http://alain.colmerauer.free.fr/alcol/ArchivesPublications/PrologHistory/19november92.pdf) | 원문 확인 |
| 1993–1995 | 일본의 제5세대 컴퓨터 사업(420쪽)이 본 사업 11년과 후속 사업 2년을 끝으로 마무리되었다. 평가 위원회는 학문적으로 높이 평가하면서도 시장의 요구와는 거리가 너무 멀어 몇 년 안에 상품이 되기는 어렵다고 보았다. 후속 사업은 전용 기계 대신 유닉스 컴퓨터에서 도는 언어 환경 KLIC을 만들었다. | [Uchida, FGCS'94 보고 (ICOT)](https://www.airc.aist.go.jp/aitec-icot/ICOT/Museum/FGCS94/uchida-proc.html) | 원문 확인 |
| 1995 | Prolog의 문법과 뜻을 정한 국제 표준 ISO/IEC 13211-1이 나왔다. | [IEC, ISO/IEC 13211-1:1995](https://webstore.iec.ch/publication/9731) | 원문 확인 (발행) |
| 1998–1999 | Marek과 Truszczyński가 규칙을 조건으로 읽고 답을 "안정 모델"로 구하는 방식을 제안했다(1999년 출간). 이 방식은 뒤에 응답 집합 프로그래밍(ASP)이라 불리게 되었다. 절의 순서가 계산 속도를 바꾸는 Prolog(424쪽)와 달리 답의 조건만 적는다. | [Marek & Truszczyński, arXiv:cs/9809032](https://arxiv.org/abs/cs/9809032) | 초록 확인 |
| 2000년대–2026 | 포츠담 대학교의 ASP 시스템 clingo가 충족 가능성(SAT) 솔버의 기술을 받아들였고, 조합 문제를 푸는 데 널리 쓰인다. 슈퍼컴퓨터용 패키지 관리자 Spack은 프로그램 사이의 의존 관계를 clingo로 푼다. | [Potassco](https://potassco.org/), [Gamblin et al., arXiv:2210.08404](https://arxiv.org/abs/2210.08404) | 원문 확인 |
| 2011 | 퀴즈 쇼에서 우승한 IBM의 왓슨은 질문을 분석하는 규칙을 Prolog로 썼다. 전문가 시스템(424쪽)의 본체가 아니라 큰 시스템의 부품으로 쓰인 예다. | [Lally & Fodor (2011)](https://logicprogramming.org/2011/03/natural-language-processing-with-prolog-in-the-ibm-watson-system) | 원문 확인 |
| 2016–2026 | Jordan 등이 Soufflé를 발표했다(2016). Prolog의 간단한 친척인 Datalog로 규칙을 쓰면 프로그램 분석기를 병렬 C++ 코드로 만들어 준다. 보안 취약점을 찾는 GitHub의 CodeQL도 자기 언어의 뜻을 Datalog를 바탕으로 정한다. | [Jordan, Scholz & Subotić, CAV 2016 (Springer)](https://link.springer.com/chapter/10.1007/978-3-319-41540-6_23), [Soufflé](https://souffle-lang.github.io/), [CodeQL 문서](https://codeql.github.com/docs/ql-language-reference/about-the-ql-language/) | 초록 확인 (Soufflé), 원문 확인 (CodeQL) |
| 2023–2025 | Sun 등이 Datalog를 GPU에서 돌리는 GPUlog를 발표했다(2023년 공개, ASPLOS 2025 게재). 한 프로그램 분석 문제에서는 CPU를 쓰는 Soufflé보다 최대 45배 빨랐다. 논리 프로그램에는 많은 가지를 한꺼번에 시험하는 병렬 컴퓨터가 맞는다는 425쪽의 말과 이어지는 결과다. | [Sun et al., ASPLOS 2025 (DOI)](https://doi.org/10.1145/3669940.3707274), [arXiv:2311.02206](https://arxiv.org/abs/2311.02206) | 초록 확인 |

## 2026년 12월 현재

Prolog를 기본 언어로 하는 병렬 컴퓨터(420, 425쪽)는 자리 잡지 못했다. 병렬 컴퓨터는 흔해졌지만 논리 프로그래밍이 아니라 그래픽과 신경망 계산에 주로 쓰인다. 체스 프로그램도 논리 프로그래밍 없이 사람을 넘어섰다.

그래도 푸는 순서 대신 답의 조건을 적는다는 생각(420쪽)은 남았다. ASP는 조건이 얽힌 조합 문제를 풀고, Datalog는 프로그램 분석에 쓰인다. Prolog도 국제 표준을 갖추었고 [여러 구현이 계속 개발되고 있다](https://arxiv.org/abs/2201.10816).
