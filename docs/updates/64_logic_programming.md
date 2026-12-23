# 64장. 논리 프로그래밍 (Logic Programming)

- 원서: 64장, 420–426쪽 (1993년판)
- 상태: `전제 바뀜`
- 한 줄 요약: Prolog를 제5세대 병렬 컴퓨터의 기본 언어이자 전문가 시스템의 주력으로 보던 원서의 전망은 통계적·신경망 AI와 범용 컴퓨터에 의해 대체되었고, 논리 프로그래밍은 ISO Prolog와 ASP·Datalog 같은 특화 분야로 재편되었다.

## 원서의 말

원서는 계산 경로 대신 해가 만족해야 할 논리적 성질을 선언하는 새 세대 패러다임으로 논리 프로그래밍을 소개하며, 대표 언어인 **Prolog**가 **"제5세대(fifth generation)라 불리는 완전히 새로운 병렬 컴퓨터 세대의 기본 언어로 제안되었다"**고 서술한다(420쪽; 원서는 마르세유 개발 연도를 1976년으로 적었으나 실제 최초 구현은 1972년이다).

이어 가계도 추론을 통해 단일화와 백트래킹의 동작을 설명하고, 질병 진단·광물 탐사·기계 수리·법률 판단 등에 쓰이는 **전문가 시스템(expert systems)**을 논리 프로그래밍의 대표 응용으로 제시한다(421–425쪽). 체스 프로그램 등에 논리 프로그래밍이 잘 쓰이지 않는 주된 이유에 대해서는 **"아직 다수인 순차 컴퓨터에서는 논리 프로그램이 다소 느리게 실행되기 때문이며, 본래 무대는 수많은 탐색 가지를 동시에 시험할 수 있는 병렬 컴퓨터(Their natural milieu is the parallel computer)"**라고 전망한다(425쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1992–1995 | 원서 420쪽이 언급한 일본 ICOT의 **제5세대 컴퓨터 시스템(FGCS)** 프로젝트가 1992년 본 연구를 마치고(1993–1995년 보급·후속 기간) 종료되었다. 병렬 추론 머신(PIM)과 병렬 논리 언어 KL1을 개발했으나, 범용 워크스테이션·PC의 빠른 가격 대비 성능 향상으로 논리 프로그래밍 전용 병렬 컴퓨터라는 비전은 상용 주류가 되지 못했다. | [Wikipedia, Fifth Generation Computer Systems](https://en.wikipedia.org/wiki/Fifth_Generation_Computer_Systems) | 2차 출처 |
| 1995 | Prolog의 핵심 문법과 의미를 통일한 국제 표준 **ISO/IEC 13211-1**(Prolog Part 1: General Core)이 제정되었다. 이후 SWI-Prolog 등 구현체와 제약 논리 프로그래밍(CLP), 탭링(tabling) 확장으로 이어졌다. | [Wikipedia, Prolog](https://en.wikipedia.org/wiki/Prolog) | 2차 출처 |
| 1999 | Victor Marek과 Mirosław Truszczyński(1998년 프리프린트, 1999년 출간), Ilkka Niemelä 등이 안정 모델 의미론(stable model semantics)에 기반한 **응답 집합 프로그래밍(Answer Set Programming, ASP)** 패러다임을 정립했다. Prolog의 절차적 백트래킹·절 순서 의존성(424쪽)을 벗어나 순수 선언적으로 NP-난해 조합 탐색 문제를 기술할 수 있게 되었다. | [Marek & Truszczyński, arXiv:cs/9809032](https://arxiv.org/abs/cs/9809032), [Wikipedia, Answer set programming](https://en.wikipedia.org/wiki/Answer_set_programming) | 초록 확인 |
| 2000년대–2026 | 포츠담 대학교의 **Potassco / clingo**가 현대 SAT 솔버의 갈등 기반 절 학습(CDCL) 기법을 ASP에 결합해 조합 최적화·스케줄링·소프트웨어 패키지 의존성 해결(예: HPC 패키지 관리자 Spack) 등 실용 영역에서 널리 쓰이게 되었다. | [Potassco (Potsdam Answer Set Solving Collection)](https://potassco.org/) | 원문 확인 |
| 2016–2026 | Prolog에서 함수 기호를 제한해 종료와 다항 시간 평가를 보장하는 **Datalog**가 대규모 정적 프로그램 분석과 보안 영역에서 강력하게 부활했다. **Soufflé**(CAV 2016)는 Datalog 명세를 병렬 C++ 분석기로 합성했고, GitHub의 **CodeQL**은 Datalog 기반 선언적 질의로 대규모 코드베이스의 보안 취약점을 탐색하는 산업 표준 도구가 되었다. | [Jordan, Scholz & Subotić, CAV 2016 (Springer)](https://link.springer.com/chapter/10.1007/978-3-319-41540-6_23), [Soufflé 공식 사이트](https://souffle-lang.github.io/), [GitHub CodeQL](https://codeql.github.com/) | 원문 확인 |

## 2026년 12월 현재

원서가 전망한 두 기둥—① Prolog를 기본 언어로 삼는 제5세대 병렬 컴퓨터(420, 425쪽)와 ② 논리 규칙 기반 전문가 시스템이 의료·법률·게임 AI를 주도하는 미래(424–425쪽)—는 실현되지 않았다. 규칙 수작업 구축의 병목(지식 획득 병목)과 예외 상황에서의 취약성 때문에 주류 AI는 통계적 기계학습과 딥러닝·대규모 언어모델로 이동했고, 체스(1997 Deep Blue)와 바둑(2016 AlphaGo) 역시 병렬 Prolog가 아니라 탐색과 신경망이 정복했다.

그러나 "풀이 절차 대신 해의 조건을 논리 규칙으로 선언한다"는 논리 프로그래밍의 핵심 철학(420쪽)은 다른 형태로 살아남아 오히려 산업적 정밀도를 얻었다. 범용 AI 언어가 아니라, SAT/CDCL 솔버와 결합한 **ASP(clingo)**가 조합 제약 해결에, 고성능 병렬 컴파일 엔진과 결합한 **Datalog(Soufflé, CodeQL)**와 정책 엔진이 정적 분석·보안·접근 제어에 깊숙이 자리 잡았다. 또한 2020년대 들어 신경망과 기호 논리 추론을 결합하는 신경-기호(neuro-symbolic) AI 연구에서도 논리 프로그래밍 기법이 재조명되고 있다.
