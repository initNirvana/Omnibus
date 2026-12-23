# 46장. 자기 복제 컴퓨터 (Self-Replicating Computers)

- 원서: 46장, 307–314쪽 (1993년판)
- 상태: 진전, 기록 경신
- 한 줄 요약: 일부만 시뮬레이션했던 E. F. 코드의 자기 복제 기계가 2010년에 통째로 구현되었지만, 한 번 복제하는 데 1,000년 넘게 걸린다.

## 원서의 말

원서는 존 폰 노이만(John von Neumann)의 29상태 자기 복제 기계가 "불완전한 명세로만 존재했다"(existed only as an incomplete specification)고 적는다(307쪽). 1960년대 중반에 E. F. 코드(Codd)가 이를 8상태로 줄인 범용 컴퓨터-구성자(UCC)를 내놓았다(308쪽).

312쪽에 따르면 코드의 기계는 부품이 맞는지 확인하려고 일부만 컴퓨터로 시뮬레이션했다. 원서는 몇백 년을 들일 사람이 있다면 실제로 만들 수 있을 만큼 명세가 자세하다며, 지금까지 구상된 가장 크고 복잡한 계산 장치일 것이라고 평한다. 313쪽은 범용 구성자가 아니어도 된다면 훨씬 단순해진다며 두 예를 든다. 크리스토퍼 랭턴(Christopher Langton)의 자동자는 8상태에 전이 219개다. 존 바일(John Byl)의 자동자는 6상태에 표 항목 56개, 처음 셀 11개다. 연습문제 2(314쪽)는 라이프 게임도 범용 계산을 한다는 것이 최근 밝혀졌다고 적는다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1993 | 제임스 레지아(James A. Reggia) 등이 랭턴의 고리에 있던 껍데기를 없앤 복제 구조를 발표했다. 가장 작은 것은 셀 5개로 시작한다. 313쪽 바일의 11개보다 작다. | [Reggia et al., *Science* 259](https://pubmed.ncbi.nlm.nih.gov/17732248/) / [Wikipedia, Langton's loops](https://en.wikipedia.org/wiki/Langton%27s_loops) | 2차 출처 |
| 1995 | 움베르토 페사벤토(Umberto Pesavento)가 폰 노이만 방식의 범용 구성자를 구현한 논문을 냈다. 기계는 레나토 노빌리(Renato Nobili)와 1994년에 함께 만들었다. 원래의 29상태에 신호를 교차시키는 상태 3개를 더한 32상태 규칙을 쓴다. 전체 자기 복제는 너무 오래 걸려 공개 데모는 작은 고리 하나만 짓는다. | [Pesavento, *Artificial Life* 2(4)](https://www-users.york.ac.uk/~gt512/BIC/pesavento95.pdf) | 원문 확인 |
| 1996 | 장이브 페리에(Jean-Yves Perrier) 등이 랭턴의 고리에 프로그램과 데이터 테이프를 붙여 범용 계산까지 하게 했다. 그 대신 상태가 64개로 늘었다. | [Perrier et al., *Physica D* 97](https://doi.org/10.1016/0167-2789%2896%2900091-7) / [Wikipedia, Langton's loops](https://en.wikipedia.org/wiki/Langton%27s_loops) | 2차 출처 |
| 1999 | 사야마 히로키(Hiroki Sayama)가 고리끼리 부딪치고 사라지면서 진화하는 자기 복제 고리 이볼루프(Evoloop)를 발표했다. 313쪽의 랭턴 고리를 넓힌 것이다. | [Sayama, *Artificial Life* 5(4)](https://doi.org/10.1162/106454699568818) / [Wikipedia, Langton's loops](https://en.wikipedia.org/wiki/Langton%27s_loops) | 2차 출처 |
| 2005–2008 | 윌리엄 버클리(William R. Buckley)가 29상태 규칙에서 신호를 교차시키는 방법을 연구했고(2005), 32상태용 복제 기계 두 개를 폰 노이만의 원래 29상태 규칙으로 옮겼다(2008). 307쪽의 규칙을 그대로 쓰는 복제 기계가 나왔다. | [Buckley & Mukherjee (2005)](https://doi.org/10.1007/11428848_53) / [Buckley, *Automata 2008* 자료집 453쪽부터](https://web.archive.org/web/20130201041116/http://uncomp.uwe.ac.uk/free-books/automata2008reducedsize.pdf) | 초록 확인 |
| 2009–2010 | 팀 허턴(Tim J. Hutton)이 코드의 기계를 통째로 구현했다. 설계에서 문제 네 가지를 찾아 조금 고쳤다. 몸체는 22,254×55,601셀, 데이터 테이프는 약 2억 800만 셀이다. 시험으로는 18셀짜리 무늬를 지었다. 전체 복제에는 적어도 $1.7 \times 10^{18}$걸음이 들어 1,000년이 넘게 걸린다고 추정했다. | [Hutton, *Artificial Life* 16(2)](https://web.archive.org/web/20120205001352/http://www.sq3.org.uk/papers/Hutton_CoddsSelfReplicatingComputer_2010.pdf) / [Hutton의 소개 글](https://timhutton.github.io/2010/03/10/30984.html) | 원문 확인 |
| 2010–2018 | 상태가 둘뿐인 라이프 게임에서도 자기를 짓는 패턴이 나왔다. 앤드루 웨이드(Andrew J. Wade)의 제미니(2010)는 새 몸체를 짓고 옛 몸체를 지운다. 데이브 그린(Dave Greene)의 2013년 패턴은 명령 테이프까지 복제한다. 애덤 가우처(Adam P. Goucher)의 2018년 패턴은 사본을 끝없이 늘린다. | [Wikipedia, Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life) / [Goucher의 글](https://cp4space.hatsya.com/2018/11/12/fully-self-directed-replication/) | 2차 출처 |
| 2023 | 보 양(Bo Yang)이 상태가 둘뿐인 새 규칙 아웃라이어(Outlier)를 공개했다. 사람이 설계한 무늬 없이 살아 있는 셀을 드문드문 무작위로 뿌려도 자기 복제 구조가 생긴다. 2026년에는 아렌트 힌체(Arend Hintze) 등이 무늬의 조상을 하나하나 추적해 진짜 복제임을 확인했다고 발표했다. | [Yang, arXiv:2305.19504](https://arxiv.org/abs/2305.19504) / [Hintze & Bohm, *npj Complexity* 3 (2026)](https://www.nature.com/articles/s44260-026-00074-2) | 초록 확인 |
| 2025 | 조던 코틀러(Jordan Cotler) 등이 범용 계산은 하지만 단순하지 않은 자기 복제는 할 수 없는 세포 자동자를 만들었다고 발표했다. 범용 계산이 되면 자기 복제도 된다는 짐작에 맞서는 예다. 심사 전이라 검증 중이다. | [Cotler et al., arXiv:2510.08342](https://arxiv.org/abs/2510.08342) | 초록 확인 |

## 2026년 12월 현재

307쪽의 불완전한 명세와 312쪽의 부분 시뮬레이션은 모두 실제 구현으로 바뀌었다. 폰 노이만의 기계는 규칙을 조금 넓힌 형태로 1995년에, 원래의 29상태 규칙으로는 2008년에 나왔다. 코드의 기계는 2010년에 전체가 설계대로 동작함을 작은 시험으로 확인했다. 다만 스스로를 한 번 다 복제할 때까지 이 기계를 돌렸다는 기록은 찾지 못했다.

313쪽의 말대로 범용성을 포기한 복제 기계는 더 작아져 셀 5개로 시작하는 것까지 나왔다. 상태 수는 29개에서 8개로 줄었고, 이제 상태가 둘뿐인 라이프 게임에서도 복제가 된다. 2023년에는 설계하지 않아도 자기 복제가 저절로 생기는 2상태 규칙도 나왔다.
