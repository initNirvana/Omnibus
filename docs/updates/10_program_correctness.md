# 10장. 프로그램 정당성 (Program Correctness)

- 원서: 10장, 63–68쪽 (1993년판)
- 상태: 진전
- 한 줄 요약: 원서가 짧은 프로그램 하나로 보여 준 정당성 증명을 이제 C 컴파일러와 운영체제 커널에도 쓴다.

## 원서의 말

원서는 컴퓨터에 점점 더 의존하는 세상에서 어떤 프로그램은 올바르게 실행된다고 "확신"하는 것만으로는 부족하고 반드시 "알아야" 한다고 말한다(63쪽). C. A. R. Hoare의 연구에서 발전한 증명 방법을 소개한다. 프로그램의 각 지점에 단언(assertion, 그 지점에서 참이어야 하는 조건)을 붙이고 귀납으로 증명하는 방법이다. 증명된 프로그램은 믿어도 되지만, 적어도 "증명이 올바르다면(at least if one's proof is correct)" 그렇다고 단서를 단다. 증명이 실패하면 프로그램의 버그를 찾는 데 도움이 될 수 있다고도 한다(63쪽).

이어 유클리드 호제법(`EUCLID`)의 순서도에 단언을 붙여 결과가 맞음을 손으로 증명하고, 프로그램이 끝난다는 것을 증명하는 방법도 짧게 설명한다. 중첩된 반복문이 있는 프로그램에는 더 넓은 전략이 필요하고, 닫힌 반복마다 단언이 적어도 하나 있어야 한다고 적는다(64–68쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2002 | John C. Reynolds가 분리 논리(Separation Logic)를 정리한 논문을 냈다. Hoare의 논리를 넓혀, 여러 곳에서 함께 가리키고 고치는 자료 구조도 다루게 했다. | [Reynolds, LICS 2002](https://doi.org/10.1109/LICS.2002.1029817) · [논문 전문](https://users.dimi.uniud.it/~marina.lenisa/lics02.pdf) | 초록 확인 |
| 2003 | 원서가 이름을 든 Hoare가 "검증 컴파일러(Verifying Compiler)"를 컴퓨터 과학의 큰 도전 과제로 제안했다. 프로그램을 실행하기 전에 그 프로그램이 올바르다고 보장하는 컴파일러다. | [Hoare, J. ACM 2003](https://doi.org/10.1145/602382.602403) | 초록 확인 |
| 2006 | Joshua Bloch가 이진 탐색의 버그를 알렸다. Jon Bentley가 책에서 올바르다고 증명한 프로그램에도 있었고, Java 라이브러리에는 9년쯤 숨어 있었다. 두 수의 합이 정수 범위를 넘을 때 문제가 생겼다. | [Google Research](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) | 원문 확인 |
| 2008 | Leonardo de Moura와 Nikolaj Bjørner가 SMT 솔버(논리식을 만족하는 값이 있는지 자동으로 따지는 프로그램) Z3를 발표했다. 프로그램 검증 도구가 단언을 자동으로 확인할 때 쓴다. | [de Moura & Bjørner, TACAS 2008](https://link.springer.com/chapter/10.1007/978-3-540-78800-3_24) | 초록 확인 |
| 2009 | Xavier Leroy가 증명 보조기(증명을 기계로 검사하는 프로그램) Coq로 검증한 C 컴파일러 CompCert를 *CACM*에 발표했다. 같은 해 Gerwin Klein 등이 운영체제 커널 seL4의 C 코드가 명세대로 움직인다는 증명을 Isabelle/HOL로 마쳤다. | [CompCert 논문](https://xavierleroy.org/publi/compcert-CACM.pdf) · [seL4의 역사](https://sel4.systems/About/history.html) | 원문 확인 |
| 2011 | Xuejun Yang 등이 무작위로 만든 프로그램으로 C 컴파일러를 시험해 버그 325개를 알렸다. CompCert에서 틀린 결과를 내는 버그는 증명하지 않은 앞부분에 있었다. 명세가 조건 하나를 빠뜨린 문제도 나왔다. | [Csmith 논문, PLDI 2011](https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf) | 원문 확인 |
| 2015 | Stijn de Gouw 등이 Java의 정렬 함수 TimSort가 올바름을 증명하려다 프로그램이 죽는 버그를 찾았다. 반복하는 동안 지켜져야 할 조건이 깨질 수 있었다. | [CWI](https://www.cwi.nl/en/news/java-bug-fixed-formal-methods-cwi/) · [설명 글](https://ir.cwi.nl/pub/23712/23712A.pdf) | 원문 확인 |
| 2017 | Jean-Karim Zinzindohoué 등이 암호 라이브러리 HACL\*를 발표했다. 메모리 안전성과 결과의 올바름을 증명했고, 실행 시간으로 비밀이 새는 것을 막는 대책도 검증했다. Firefox와 Linux 커널에도 들어갔다. | [Zinzindohoué et al., IACR ePrint 2017/536](https://eprint.iacr.org/2017/536) · [HACL\* 공식 페이지](https://hacl-star.github.io/) | 초록 확인 |
| 2024 | Andrea Lattuada 등이 Rust 프로그램을 검증하는 도구 Verus를 SOSP 2024에 발표했다. SMT 솔버를 쓴다. 첫 논문은 2023년에 공개했다. | [Lattuada et al., arXiv:2303.05491](https://arxiv.org/abs/2303.05491) · [SOSP 2024](https://doi.org/10.1145/3694715.3695952) | 초록 확인 |
| 2024 | 아마존 웹 서비스(AWS)가 접근 권한을 정하는 언어 Cedar의 모형을 Lean으로 만들고, 구성 요소들이 안전성과 보안 성질을 지킨다는 것을 증명했다고 알렸다. | [AWS](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/) | 원문 확인 |
| 2025 | CompCert를 검증한 Coq가 The Rocq Prover로 이름을 바꾸고 첫 판인 9.0을 냈다. | [Rocq 변경 기록](https://rocq-prover.org/changelog) · [이름을 바꾼 이유](https://rocq-prover.org/about) | 원문 확인 |
| 2026 | Anthropic은 AI가 공개 라이브러리 123개의 시험용 진입점 239개를 대상으로, 정해진 조건에서 프로그램이 죽지 않는다는 증명을 썼다고 발표했다. 아마존도 양자내성암호 라이브러리 두 개를 빌드한 바이너리(기계어 파일) 11개가 명세대로 계산한다는 것을 AI로 증명했다고 했다. 증명 검사는 기계가 했다. 둘 다 회사의 자체 발표다. 12월에는 Google DeepMind 등이 메신저 Signal의 암호 라이브러리를 컴파일한 기계어에서 주요 보안 성질을 AI로 증명했다는 논문을 공개했다. 심사 전이고, 단체 대화와 실행 시간으로 비밀이 새는 문제는 다루지 않았다. | [Anthropic](https://www.anthropic.com/research/formal-verification) · [Amazon Science](https://www.amazon.science/blog/trusting-the-bytes-automated-formal-verification-at-the-machine-code-level) · [Chaudhuri et al., arXiv:2612.26424](https://arxiv.org/abs/2612.26424) | 원문 확인 |
| 2026 | 증명을 검사하는 프로그램에서도 버그가 잇달아 나왔다. 7월에는 콜라츠 추측이 틀렸다는 가짜 증명이 Lean의 검사를 통과했다. OpenAI의 AI 등이 찾은 다른 버그까지 8월에 고쳤다. Rocq에서도 비슷한 버그를 여럿 찾아 고쳤다. 뒤이어 Lean은 10월에 `v4.35.0`부터 `lake check` 명령으로 외부 검증 커널 4종(형식 증명된 커널 `con-leche`와 Rust로 옮긴 `con-ron` 포함)을 함께 배포한다고 발표했다. | [Lean 사후 분석, 8월 1일](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/) · [8월 24일](https://leodemoura.github.io/blog/2026-8-24-postmortem-for-the-kernel-soundness-bug-hunt/) · [외부 커널 도입, 10월 15일](https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels/) · [Rocq 버그 목록](https://github.com/rocq-prover/rocq/blob/master/dev/doc/critical-bugs.md) | 원문 확인 |

## 2026년 12월 현재

원서(63–68쪽)의 `EUCLID` 증명은 몇 줄짜리 프로그램을 손으로 다뤘다. 지금은 Rocq(2025년에 Coq에서 바꾼 이름)와 Isabelle/HOL 같은 증명 보조기로 컴파일러와 운영체제 커널, 암호 라이브러리를 검증한다.

원서의 "증명이 올바르다면"이라는 단서는 지금도 모양을 바꿔 남아 있다. 증명 과정의 실수는 대부분 기계가 잡아 준다. 다만 2026년에는 그 기계에도 버그가 있어 틀린 증명을 통과시킨 일이 드러났다. Lean이 외부 검증 커널 여러 개를 기본 탑재하기로 한 것처럼, 따로 만든 검사 프로그램으로 한 번 더 확인하는 흐름이 자리 잡고 있다. 또 명세가 원하는 뜻을 다 담았는지, 증명하지 않은 부분에 버그가 없는지는 여전히 따로 확인해야 한다. 2006년과 2011년에 나온 버그가 그런 예다. 2026년의 AI 증명도 대부분 "죽지 않는다"는 증명이거나 특정 라이브러리만 다룬 것이다.
