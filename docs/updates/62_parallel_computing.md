# 62장. 병렬 컴퓨팅 (Parallel Computing)

- 원서: 62장, 408–414쪽 (1993년판)
- 상태: 기록 경신, 진전
- 한 줄 요약: 시스톨릭 어레이는 AI 칩의 계산 장치가 되었고, 2026년에는 이분 매칭이 NC에 든다는 증명이 공개되어 검증 중이다.

## 원서의 말

원서는 두 가지 병렬 컴퓨터를 소개한다. 하나는 이웃한 프로세서끼리만 데이터를 넘기는 **시스톨릭 어레이(systolic array)**다. 순차 컴퓨터로 $O(n^2)$ 단계가 걸리는 $n$-체 문제를 $O(n)$ 단계에 푼다(408–410쪽). 다른 하나는 프로세서를 $d$차원 정육면체의 꼭짓점처럼 이은 컴퓨터(cube-connected computer)다. 프로세서 $n^3$개로 $n \times n$ 행렬 곱셈을 $O(\log n)$ 단계에 끝낸다. 이때 통신에 드는 상수 $c$는 무시한다(410–413쪽).

이론에서는 **NC(Nick's Class)**를 정의한다. 다항 개수의 프로세서로 로그의 다항식 시간 안에 풀 수 있는 문제의 모임이고, 이름은 Nicholas Pippenger에게서 따왔다. 행렬 곱셈이 그 예다(412–413쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 6월에 첫 TOP500 슈퍼컴퓨터 순위가 나왔다. 1위는 프로세서 1,024개를 쓴 CM-5였고, 속도는 59.70 GFLOP/s(초당 약 597억 번의 실수 계산)였다. 원서가 나온 해의 기준점이다. | [TOP500, June 1993](https://www.top500.org/lists/top500/1993/06/) | 원문 확인 |
| 2005–2008 | Omer Reingold가 무방향 그래프에서 두 점이 이어졌는지 묻는 문제를 로그 크기의 메모리로 풀 수 있음을 증명했다($\text{SL} = \text{L}$, 2008년 정식 출간). 로그 크기의 메모리로 풀리는 문제는 모두 NC에 들어간다. | [Reingold, *J. ACM* 55(4) (2008)](https://doi.org/10.1145/1391289.1391291) | 초록 확인 |
| 2006–2008 | NVIDIA가 GPU를 일반 계산에 쓰는 프로그래밍 모델 CUDA를 공개했다. 2007년에는 모든 쌍의 힘을 계산하는 $n$-체 프로그램을 GPU에서 돌리는 방법도 나왔다. 408쪽의 예제와 같은 계산이다. | [Nickolls et al., *ACM Queue* 6(2), 40–53 (2008)](https://doi.org/10.1145/1365490.1365500), [Nyland, Harris & Prins, GPU Gems 3, 31장 (2007)](https://developer.nvidia.com/gpugems/gpugems3/part-v-physics-simulation/chapter-31-fast-n-body-simulation-cuda) | 초록 확인 (CUDA), 원문 확인 ($n$-체) |
| 2015–2017 | Google이 2015년부터 데이터센터에서 쓰던 AI 칩 TPU의 구조를 2017년에 공개했다. 곱셈과 덧셈을 하는 장치 65,536개를 격자로 놓고 데이터를 **시스톨릭** 방식으로 흘려 행렬을 곱한다. 408–410쪽의 구조가 대규모로 쓰인 예다. | [Jouppi et al., arXiv:1704.04760](https://arxiv.org/abs/1704.04760) | 원문 확인 |
| 2017 | Svensson과 Tarnawski가 일반 그래프의 완전 매칭(모든 점을 둘씩 짝짓기)이 준-NC(Quasi-NC)에 든다는 것을 증명했다. 프로세서 수가 $n^{O(\log^2 n)}$으로 다항식보다 조금 많다. 이분 그래프의 경우는 2016년에 Fenner, Gurjar, Thierauf가 먼저 증명했다. | [Svensson & Tarnawski, arXiv:1704.01929](https://arxiv.org/abs/1704.01929), [Fenner et al., arXiv:1601.06319](https://arxiv.org/abs/1601.06319) | 초록 확인 |
| 2022 | 미국의 Frontier가 1.102 EFLOP/s로 TOP500에서 처음 엑사스케일(초당 $10^{18}$번 계산)에 이르렀다. 코어는 8,730,112개다. | [TOP500, June 2022](https://www.top500.org/lists/top500/2022/06/) | 원문 확인 |
| 2024 | 11월 TOP500에서 미국의 El Capitan이 1.742 EFLOP/s로 1위에 올랐다. 코어는 11,039,616개다. | [TOP500, November 2024](https://www.top500.org/lists/top500/2024/11/) | 원문 확인 |
| 2026 | `검증 중` 6월에 Chatterjee 등이 이분 그래프의 매칭이 NC에 든다는 증명을 공개했다. 7월에는 다른 연구자들이 이 결과를 받아들여 판정 방법을 다듬은 논문을 냈다. 저자들은 11월에 원고를 고쳤고, 저자 라지(Raj)의 누리집에는 아직 심사 중이라고 나온다. | [Chatterjee et al. (2026-11-13 원고)](https://image.informatik.htw-aalen.de/~thierauf/Papers/BPM_NC.pdf), [저자 누리집](https://sites.google.com/view/roshan-raj), [Kopparty & Saraf, arXiv:2607.15554](https://arxiv.org/abs/2607.15554), [Aaronson의 소개 (2026-06-22)](https://scottaaronson.blog/?p=9851) | 초록 확인 |
| 2026 | 11월 TOP500에서 중국 선전의 LineShine이 2.1984 EFLOP/s로 1위를 지켰다. 6월 순위에 처음 올라 곧바로 1위가 된 컴퓨터다. 코어는 13,789,440개이고, 1993년 6월 1위보다 약 3,680만 배 빠르다. | [TOP500, November 2026](https://www.top500.org/lists/top500/2026/11/), [June 2026](https://www.top500.org/lists/top500/2026/06/) | 원문 확인 |

## 2026년 12월 현재

원서가 나올 때 병렬 컴퓨터는 이미 만든 것과 계획 중인 것이 섞여 있었다(410쪽). 지금은 개인용 컴퓨터의 그래픽 칩부터 슈퍼컴퓨터까지 모두 병렬로 계산한다. 그래도 프로세서를 $n^3$개나 쓰는 행렬 곱셈(410쪽)은 여전히 이론 속 이야기다. 프로세서 수는 한정되어 있고, 원서가 무시한 통신 비용(411쪽)도 실제 기계에서는 무시할 수 없다.

이론에서는 완전 매칭처럼 오래된 문제가 하나씩 정리되고 있다. 그러나 다항 시간에 풀리는 문제가 모두 NC에 드는지($\text{NC} \stackrel{?}{=} \text{P}$)는 아직 모른다.
