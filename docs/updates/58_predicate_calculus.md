# 58장. 술어 논리 (Predicate Calculus)

- 원서: 58장, 382–390쪽 (1993년판)
- 상태: `진전`
- 한 줄 요약: 1차 술어 논리의 결정 불가능성은 불변이지만, 복잡한 문제에 무력하다던 자동 정리 증명은 중첩 계산법·SMT 솔버·대화형 증명 보조기(Lean 등)·AI 결합을 통해 미해결 수학 추측과 IMO 금메달급 형식 증명까지 도달했다.

## 원서의 말

원서는 1차 술어 논리의 문법·해석·충족 가능성과 타당성을 정의하고, 임의의 술어 논리식의 충족 가능성 및 타당성 판별이 결정 불가능(unsolvable)하다고 명시한다(386쪽). 러셀과 화이트헤드의 *Principia Mathematica*처럼 수학 거의 전체를 술어 논리로 형식화하려는 시도를 언급한다(385쪽).

자동 정리 증명의 핵심 기법으로는 Robinson(1965)의 도출법(resolution)과 단일화(unification), 스콜렘화를 소개하며, 개발 중인 "제5세대 컴퓨터"가 사실상 모든 시간을 데이터베이스 추론 형태의 정리 증명에 쓸 수도 있다고 전한다(383–384, 386–387쪽). 그러나 실제 도출법 증명기는 맹목적으로 절을 생성해 단위 선호·지지 집합 전략을 쓰더라도 **"강 건너기 문제보다 훨씬 복잡한 문제에서는 계산적으로 매우 다루기 어려워진다(Resolution becomes rather unwieldy, from a computational point of view, for problems much more complicated than the ferrying problem)"**고 평가한다(389–390쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Leo Bachmair와 Harald Ganzinger가 순서 제약과 단순화를 결합한 **중첩(Superposition) 계산법**을 정립했다. 순수 도출법의 등호 처리 비효율을 크게 개선해 이후 모든 주류 1차 논리 증명기(Vampire, E 등)의 이론적 기반이 되었다. | [Bachmair & Ganzinger, *J. Logic Comput.* 4(3), 217–247 (1994)](https://doi.org/10.1093/logcom/4.3.217) | 초록 확인 |
| 1996–1997 | 1996년 10월 William McCune의 자동 정리 증명기 EQP(등호 포함 도출·파라모듈레이션 기반)가 60년 넘게 미해결이던 **로빈스 추측(Robbins conjecture)**("모든 로빈스 대수는 불 대수다")을 완전히 자동으로 증명했다. 원서 390쪽의 비관적 평가를 불과 3년 만에 뒤집은 사건이었다. 같은 해 1차 논리 증명기 연례 경진대회 **CASC**가 시작되었다. | [McCune, Robbins Algebras Are Boolean (UNM 페이지)](https://www.cs.unm.edu/~mccune/papers/robbins/), [McCune, *J. Autom. Reason.* 19(3), 263–276 (1997)](https://doi.org/10.1023/A:1005843212881) | 원문 확인 |
| 2008 | Leonardo de Moura와 Nikolaj Bjørner가 Microsoft Research의 **Z3**를 발표했다. 1차 논리에 산술·배열·비트벡터 등 배경 이론을 결합한 SMT(Satisfiability Modulo Theories) 솔버가 소프트웨어·하드웨어 정형 검증의 산업 표준으로 자리 잡았다. 같은 해 Georges Gonthier는 Coq 증명 보조기에서 **4색 정리**의 완전한 기계 검증 증명을 발표했다. | [de Moura & Bjørner, TACAS 2008 (Springer)](https://link.springer.com/chapter/10.1007/978-3-540-78800-3_24), [Wikipedia, Four color theorem](https://en.wikipedia.org/wiki/Four_color_theorem) | 초록 확인 |
| 2013 | Laura Kovács와 Andrei Voronkov가 현대 포화(saturation) 기반 1차 논리 증명기 **Vampire**의 아키텍처를 정리 발표했다. Vampire와 E는 CASC에서 수십 년간 최상위권을 다투며 수만 개 공리가 포함된 대규모 1차 논리 문제를 자동 증명한다. | [Kovács & Voronkov, CAV 2013 (Springer)](https://link.springer.com/chapter/10.1007/978-3-642-39799-8_1) | 초록 확인 |
| 2015–2017 | Thomas Hales의 **Flyspeck** 프로젝트가 HOL Light와 Isabelle을 이용해 400년 난제였던 **케플러 추측**의 완전한 형식 증명을 완료·출간했다. 수학 전체를 기계 검증 가능한 형식으로 옮기는 *Principia Mathematica*(385쪽)의 현대적 계승이 본격화되었다. | [Hales et al., arXiv:1501.02155](https://arxiv.org/abs/1501.02155), [Hales et al., *Forum of Mathematics, Pi* 5, e2 (2017)](https://doi.org/10.1017/fmp.2017.1) | 초록 확인 |
| 2021–2022 | **Lean 4**(2021, de Moura & Ullrich)가 발표되어 현대 수학 형식화(Mathlib)의 중심 생태계가 되었고, 차세대 산업용 SMT 솔버 **cvc5**(2022, Barbosa 등)가 증명 생성 기능을 강화해 발표되었다. | [de Moura & Ullrich, CADE-28 (2021, Springer)](https://link.springer.com/chapter/10.1007/978-3-030-79876-5_37), [Barbosa et al., TACAS 2022 (Springer)](https://link.springer.com/chapter/10.1007/978-3-030-99524-9_24) | 초록 확인 |
| 2024–2026 | AI와 형식 정리 증명기의 결합이 돌파구를 열었다. Google DeepMind의 **AlphaProof**(강화학습 + Lean)는 AlphaGeometry 2와 결합해 2024년 국제수학올림피아드(IMO)에서 은메달급 성적을 달성했고(2025년 말 온라인 공개, 2026년 3월 *Nature* 수록), 2025년 10월 Harmonic 팀의 **Aristotle**은 Lean 4로 2025년 IMO 6문항 중 5문항의 기계 검증 형식 증명을 생성해 금메달급 성적을 기록했다. | [Hubert et al., *Nature* (2025/2026)](https://www.nature.com/articles/s41586-025-09833-y), [Achim et al., arXiv:2510.01346](https://arxiv.org/abs/2510.01346), [Harmonic IMO2025 Lean 4 저장소](https://github.com/harmonic-ai/IMO2025) | 원문 확인 |

## 2026년 12월 현재

1차 술어 논리의 충족 가능성·타당성 판별이 결정 불가능하다는 이론적 한계(386쪽)는 수학적 정리이므로 변하지 않았고, 도출법 기반의 "제5세대 전용 컴퓨터"(383쪽)도 실현되지 않았다.

그러나 도출법이 강 건너기 문제보다 조금만 복잡해도 실용성이 떨어진다던 원서의 평가(390쪽)는 완전히 넘어섰다. 순수 1차 논리에서는 중첩 계산법 기반의 Vampire·E가, 배경 이론이 결합된 영역에서는 Z3·cvc5 같은 SMT 솔버가 산업계 프로그램·회로 검증을 일상적으로 수행한다. 또한 *Principia Mathematica*(385쪽)로 상징되던 수학의 형식화는 Coq·Isabelle·Lean 4를 통해 현대 연구 수학까지 확장되었으며, 2024–2025년 AlphaProof와 Aristotle이 보였듯 대규모 언어모델·강화학습이 Lean 커널의 엄격한 논리 검증과 결합해 고난도 형식 증명을 자동 탐색하는 단계로 진입했다.
