# 6장. 게임 트리 (Game Trees)

- 원서: 6장, 36–41쪽 (1993년판)
- 상태: 풀림, 전제 바뀜
- 한 줄 요약: 체커는 2007년에 풀려 양쪽이 완벽하게 두면 비긴다는 것이 증명되었다. 체스와 바둑은 아직 풀리지 않았다.

## 원서의 말

원서는 두 사람이 하는 게임을 트리 생성기, 위치 평가기(position evaluator), 미니맥스(minimax) 절차의 세 부분으로 설명한다(36–38쪽). 시간과 메모리가 모자라 전체 트리를 끝까지 만들 수 없으므로 중간 깊이에서 위치 평가기를 부른다. 평가 기준은 프로그래머가 정한다(37–38쪽).

원서는 Arthur Samuel이 1962년에 만든 체커 프로그램이 미국의 주 챔피언을 한 번 이겼다고 소개한다. 체스처럼 한 수마다 갈래가 많은 게임에서는 위치 평가기가 더 중요하고, 체스와 바둑처럼 복잡한 게임에서는 트리가 너무 커지지 않게 하는 가지치기가 특히 중요하다고 적는다(38쪽). 이어 알파-베타 가지치기(alpha-beta pruning)를 설명하며 대부분의 미니맥스 게임 프로그램이 이를 쓴다고 한다(38–40쪽).

Samuel의 승리 이야기는 자료마다 다르다. [2007년 Science 논문](https://www.cs.mcgill.ca/~dprecup/courses/AI/Materials/checkers_is_solved.pdf)은 1963년에 "실력 있는 상대(a capable player)"에게 한 판을 이긴 일이라고 하고, 이 결과가 시간이 지나며 부풀려졌다고 적는다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | 앨버타 대학교의 체커 프로그램 Chinook이 사람과 기계가 겨루는 세계 챔피언십의 우승자가 되었다. 챔피언 Marion Tinsley가 여섯 판을 비긴 뒤 병으로 물러났다. | [IEEE Spectrum, Checkers, Solved! (2007)](https://spectrum.ieee.org/checkers-solved) | 2차 출처 |
| 1997 | IBM의 Deep Blue가 체스 세계 챔피언 Garry Kasparov를 여섯 판 시합에서 3.5–2.5로 이겼다. | [IBM](https://www.ibm.com/history/deep-blue) · [Campbell et al., Artif. Intell. 2002](https://doi.org/10.1016/S0004-3702%2801%2900129-1) | 원문 확인 |
| 2006 | Rémi Coulom이 몬테카를로 트리 탐색(MCTS)을 바둑에 썼다. 무작위로 이어 둔 결과의 평균으로 국면을 평가하며 유망한 가지를 넓히는 방법이다. 같은 해 Levente Kocsis와 Csaba Szepesvári가 어느 가지를 볼지 정하는 UCT 알고리즘을 제안했다. | [Coulom, CG 2006](https://www.remi-coulom.fr/CG2006/) · [Kocsis & Szepesvári, ECML 2006](https://doi.org/10.1007/11871842_29) | 2차 출처 |
| 2007 | Jonathan Schaeffer 등이 약 $5 \times 10^{20}$개 국면이 있는 8×8 체커를 풀었다. 양쪽이 최선으로 두면 비긴다. 처음 국면의 결과와 그 결과를 지키는 방법을 구했을 뿐(weakly solved) 모든 국면의 답을 구한 것은 아니다. | [Schaeffer et al., Science 2007](https://doi.org/10.1126/science.1144079) · [논문 전문](https://www.cs.mcgill.ca/~dprecup/courses/AI/Materials/checkers_is_solved.pdf) | 원문 확인 |
| 2016 | DeepMind의 AlphaGo가 이세돌 9단을 4–1로 이겼다. 신경망으로 둘 만한 수와 형세를 평가하고 MCTS로 탐색했다. | [DeepMind](https://deepmind.google/research/alphago/) · [Silver et al., Nature 2016](https://www.nature.com/articles/nature16961) | 원문 확인 |
| 2017 | DeepMind의 AlphaZero가 체스·쇼기·바둑에서 당시의 최강급 프로그램을 이겼다. 사람의 기보나 손으로 만든 평가 함수 없이 혼자 두며 배웠다. 알파-베타 대신 MCTS를 썼다. 논문은 2018년 *Science*에 실렸다. | [Silver et al., arXiv:1712.01815](https://arxiv.org/abs/1712.01815) · [Science 2018](https://doi.org/10.1126/science.aar6404) | 원문 확인 |
| 2020 | 체스 프로그램 Stockfish 12에 신경망 평가 함수 NNUE가 들어갔다. 이 함수가 매긴 값은 여전히 알파-베타 탐색에 쓴다. 원서의 구조로 보면 위치 평가기만 바뀌었다. | [Stockfish 12 공식 발표](https://stockfishchess.org/blog/2020/stockfish-12/) | 원문 확인 |
| 2022 | Tony T. Wang 등이 바둑 프로그램 KataGo를 속이는 프로그램을 학습시켜 97% 넘게 이겼다. KataGo는 사람을 뛰어넘는 수준으로 설정했다. 바둑을 더 잘 둔 것이 아니라 KataGo가 큰 실수를 하게 만들었다. 2024년 후속 연구가 시험한 방어법 세 가지도 새로 학습한 공격을 막지 못했다. | [Wang et al., arXiv:2211.00241](https://arxiv.org/abs/2211.00241) · [Tseng et al., arXiv:2406.12843](https://arxiv.org/abs/2406.12843) | 초록 확인 |
| 2023 | Hiroki Takizawa가 8×8 오델로를 풀었고 완벽하게 두면 비긴다고 발표했다. 다른 사람이 재현했거나 정식으로 출판되었다는 기록을 찾지 못해 검증 중으로 둔다. 2026년 11월에는 이 결과를 증명 검사 프로그램 Lean으로 옮긴 풀이가 공개되었다. 처음 10수만 검사했고, 그 뒤의 값을 적은 Takizawa의 표는 맞다고 가정했다. | [Takizawa, arXiv:2310.19387](https://arxiv.org/abs/2310.19387) · [Lean 풀이](https://github.com/iasakura/tppmark2026/pull/1) · [소개 글](https://blog.computationalcomplexity.org/2023/11/othello-solved.html) | 원문 확인 |
| 2024 | DeepMind의 Anian Ruoss 등이 Stockfish 16의 평가값으로 트랜스포머(신경망의 한 종류)를 학습시켰다. 트리를 탐색하지 않고도 온라인 체스 사이트 Lichess의 블리츠 점수 2895를 얻었다. 논문은 이를 그랜드마스터 수준이라고 한다. | [Ruoss et al., arXiv:2402.04494](https://arxiv.org/abs/2402.04494) | 초록 확인 |

## 2026년 12월 현재

원서(38쪽)에 나오는 세 게임 가운데 풀린 것은 체커뿐이다. 체스(1997)와 바둑(2016)에서는 프로그램이 최고 수준의 사람을 이겼지만 그렇다고 게임이 풀린 것은 아니다. 두 게임 모두 양쪽이 최선으로 두면 누가 이기는지 아직 [증명되지 않았다](https://en.wikipedia.org/wiki/Solving_chess). 체스는 킹을 포함해 말이 7개 이하로 남은 끝내기까지 답이 모두 알려져 있다.

원서의 방법은 게임에 따라 다르게 남았다. 바둑에서는 미니맥스와 알파-베타 대신 MCTS와 신경망을 함께 쓰는 방식이 자리 잡았다. 체스의 Stockfish는 지금도 알파-베타로 탐색하지만 프로그래머가 손으로 만들던 위치 평가기를 신경망으로 바꿨다. 2024년에는 트리 탐색 없이 체스를 잘 두는 신경망도 나왔다.
