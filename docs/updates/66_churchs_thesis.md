# 66장. 처치의 논제 (Church's Thesis)

- 원서: 66장, 434–441쪽 (1993년판)
- 상태: 전제 바뀜
- 한 줄 요약: 튜링 기계보다 많은 것을 계산하는 장치는 여전히 없다. 다만 속도까지 모두 비슷하다는 생각은 양자 컴퓨터 때문에 흔들린다.

## 원서의 말

원서는 알론조 처치(Alonzo Church)의 $\lambda$-계산법, 일반 재귀 함수, 튜링 기계가 모두 같은 것을 계산한다고 소개한다(434–435쪽). 아무리 애써도 튜링 기계보다 많은 것을 계산하는 장치는 정의할 방법이 없어 보인다고 적는다(435–436쪽).

원서는 이를 "충분히 일반적인 컴퓨터는 모두 동등하다"(All (sufficiently general) computers are created equal)로 요약한다(436쪽). 이어 테이프 세 개짜리 튜링 기계로 RAM의 `LDA` 명령을 흉내 내 보이며 논제의 근거를 하나 더한다(436–441쪽). 계산할 수 있는지만 따지고, 얼마나 빠른지는 다루지 않는다.

## 연도별 변화 (1993–2026)

아래의 "확장된 논제"는 합리적인 계산 장치라면 무엇이든 확률적 튜링 기계로 다항 시간 차이 안에서 흉내 낼 수 있다는 주장이다. 원서의 논제에 속도 조건을 더한 것이다.

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 이선 번스타인(Ethan Bernstein)과 우메시 바지라니(Umesh Vazirani)가 양자 튜링 기계는 확장된 논제를 어긴다는 첫 형식적 증거를 냈다. 오라클이라는 가상의 도우미를 둔 결과다. 복잡도 이론에 큰 진전이 없으면 조건 없이 증명할 수는 없다고 적었다. 학술지에는 1997년에 실렸다. | [Bernstein & Vazirani, *SIAM J. Comput.* 26(5)](https://cs.miami.edu/home/burt/learning/csc595.251/Bernstein-Vazirani-QTM.pdf) | 초록 확인 |
| 1994 | 피터 쇼어(Peter Shor)가 소인수분해와 이산로그를 다항 시간에 푸는 양자 알고리즘을 발표했다. 고전 컴퓨터로는 어렵다고 여겨지는 문제라서 확장된 논제의 유력한 반례 후보다. | [Shor, arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027) | 초록 확인 |
| 1994–2005 | 하바 시겔만(Hava Siegelmann)과 에두아르도 손택(Eduardo Sontag)의 아날로그 신경망처럼 튜링 기계를 넘어선다는 모형이 나왔다. 이런 모형에는 무한히 정밀한 실수가 필요하다. 마틴 데이비스(Martin Davis)는 2004년에 그런 실수는 관측으로 얻을 수 없다고 비판했다. 스콧 애런슨(Scott Aaronson)은 2005년에 아날로그 계산을 비롯한 여러 물리적 제안을 검토하고, 어느 것도 NP-완전 문제를 효율적으로 풀지 못하리라고 보았다. | [Siegelmann & Sontag (1994)](https://doi.org/10.1016/0304-3975%2894%2990178-3) / [Davis (2004)](https://doi.org/10.1007/978-3-662-05642-4_8) / [Aaronson, arXiv:quant-ph/0502072](https://arxiv.org/abs/quant-ph/0502072) | 2차 출처 |
| 2008 | 나훔 데르쇼비츠(Nachum Dershowitz)와 유리 구레비치(Yuri Gurevich)가 알고리즘이 지킬 조건을 공리로 두고 거기서 처치의 논제를 증명했다. 공리를 받아들여야 성립하는 증명이다. | [Dershowitz & Gurevich, *Bulletin of Symbolic Logic* 14(3)](https://doi.org/10.2178/bsl/1231081370) | 초록 확인 |
| 2010 | 애런슨과 알렉스 아르히포프(Alex Arkhipov)가 보손 샘플링을 제안했다. 범용 양자 컴퓨터가 아닌 빛 장치도 고전 컴퓨터로 효율적으로 흉내 내기 어렵다는 증거다. 근사까지 따지면 증명되지 않은 추측 두 개가 필요하다. | [Aaronson & Arkhipov, arXiv:1011.3245](https://arxiv.org/abs/1011.3245) | 초록 확인 |
| 2016 | 베니아미노 아카톨리(Beniamino Accattoli)와 우고 달 라고(Ugo Dal Lago)가 $\lambda$-계산법의 단계 수로 잰 시간이 RAM 같은 기계의 시간과 다항식 차이 안에서 맞음을 보였다. 435쪽의 동등함이 속도에서도 성립한다. | [Accattoli & Dal Lago, arXiv:1601.01233](https://arxiv.org/abs/1601.01233) | 초록 확인 |
| 2019–2021 | 구글이 53큐비트 칩 시커모어를 써서, 고전 슈퍼컴퓨터라면 약 10,000년 걸릴 표본 추출을 200초 만에 했다고 발표했다. 2021년에 펑 판(Feng Pan) 등은 같은 회로의 표본 추출을 GPU 512개로 약 15시간에 해냈다. | [Arute et al., *Nature* 574](https://www.nature.com/articles/s41586-019-1666-5) / [Pan et al., arXiv:2111.03011](https://arxiv.org/abs/2111.03011) | 초록 확인 |
| 2024 | 구글이 윌로우 칩에서 큐비트를 더 쓸수록 오류가 줄어드는 양자 오류 정정을 보였다. 부호 거리를 2 늘릴 때마다 논리 오류율이 2.14분의 1로 줄었다. 쇼어의 알고리즘을 크게 돌리는 데 필요한 조건이다. | [Google Quantum AI, arXiv:2408.13687](https://arxiv.org/abs/2408.13687) | 초록 확인 |
| 2026 | 7월에 IBM과 시카고대학교가 고전 컴퓨터로는 따라 하기 어려운 표본 추출을 논리 큐비트 70개로 약 15분 만에 했고, 결과가 얼마나 정확한지도 확인했다고 발표했다. 8월에 마나베(Hidetaka Manabe) 등은 GPU 256개로 37.3분 만에 IBM이 공개한 출력의 확률을 모두 계산했다. IBM은 회로를 64큐비트로 바꾸었다. 11월에 추(Zhongpu Qiu) 등은 바뀐 실험도 GPU 8개로 더 정확하게 표본을 뽑을 수 있다고 발표했다. 세 논문 모두 심사를 마쳤다는 기록이 없어 검증 중이다. | [IBM 발표](https://newsroom.ibm.com/2026-07-30-ibm-and-the-university-of-chicago-demonstrate-quantum-advantage,-establishing-trusted-quantum-computation-on-logical-circuits) / [IBM 논문, arXiv:2607.25941](https://arxiv.org/abs/2607.25941) / [Manabe et al., arXiv:2608.13110](https://arxiv.org/abs/2608.13110) / [Qiu et al., arXiv:2611.32757](https://arxiv.org/abs/2611.32757) | 초록 확인 |

## 2026년 12월 현재

435–436쪽의 말은 그대로다. 튜링 기계보다 많은 것을 계산하는 장치는 나오지 않았다. 양자 컴퓨터도 정지 문제는 풀지 못한다.

달라진 것은 속도다. 확장된 논제는 쇼어의 알고리즘 이후 의심받고 있지만, 틀렸다고 증명된 것은 아니다. 고전 컴퓨터가 소인수분해를 빨리 할 수 없다는 증명은 아직 없다. 양자 컴퓨터가 앞섰다는 발표와 고전 컴퓨터로도 할 수 있다는 반론도 2026년까지 되풀이되었다.
