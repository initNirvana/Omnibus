# 35장. 순차 정렬 (Sequential Sorting)

- 원서: 35장, 237–240쪽 (1993년판)
- 상태: `진전`
- 한 줄 요약: 비교 정렬의 $\Omega(n \log n)$ 하한은 불변이지만, 원서가 가능성을 열어 둔 비비교 정수 정렬은 2002년 $O(n\sqrt{\log\log n})$까지 내려왔고 실제 정렬 구현은 Powersort(2018/2022)와 강화학습 기반 AlphaDev(2023)로 고도화되었다.

## 원서의 말

원서는 "원소 $n$개 리스트를 컴퓨터가 정렬하는 데 걸리는 최소 시간은 얼마인가?"라는 질문을 던지고(237쪽), 한 번에 두 원소를 비교하는 결정 트리(decision tree) 모형에서 모든 비교 정렬이 최악의 경우 최소 $\lceil \log_2 n! \rceil = \Omega(n \log n)$번의 비교를 수행해야 함을 증명한다(237–239쪽). 마지막에 원서는 이 하한의 경계를 명확히 적는다. "이보다 본질적으로 훨씬 더 빠르게 동작하는 알고리즘은 다른 기준에 따라 정렬 결정을 내리거나(making its sorting decision on some other basis), 많은 비교를 병렬로 수행할 수 있어야 한다(62장 참조)"(239쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2002 | Tim Peters가 실제 데이터에 흔한 부분 정렬 구간(run)을 활용해 최선 $O(n)$·최악 $O(n \log n)$으로 동작하는 안정 적응형 정렬 Timsort를 Python에 도입했다(이후 Java 등 다수 언어 표준으로 확산). | [CPython `Objects/listsort.txt`](https://github.com/python/cpython/blob/main/Objects/listsort.txt) | 원문 확인 |
| 2002 | Yijie Han과 Mikkel Thorup이 원서가 언급한 비비교 모형(word RAM 정수 정렬)에서 기댓값 $O(n\sqrt{\log\log n})$ 시간과 선형 공간으로 $n$개 정수를 정렬하는 무작위 알고리즘을 발표했다. | [Han & Thorup, *FOCS* (2002)](https://doi.org/10.1109/SFCS.2002.1181890) | 2차 출처 |
| 2004 | Yijie Han이 word RAM 모형에서 선형 공간과 결정적 $O(n \log\log n)$ 시간에 정수를 정렬하는 알고리즘을 학술지에 출판했다(학회 초판은 2002년 STOC). | [Han, *J. Algorithms* (2004)](https://doi.org/10.1016/j.jalgor.2003.09.001) | 2차 출처 |
| 2004 | Marcin Peczarski가 컴퓨터 탐색을 통해 소규모 원소 정렬의 정확한 최악 최소 비교 횟수 $S(n)$을 확장 확정했다($S(13)=34, S(14)=38, S(22)=71$ 등 Ford–Johnson 알고리즘의 최적성 검증). | [Peczarski, *Algorithmica* (2004)](https://doi.org/10.1007/s00453-004-1100-7) | 2차 출처 |
| 2018–2022 | Munro와 Wild가 기존 정렬 구간의 병합 순서를 이론적으로 거의 최적으로 결정하는 Powersort를 제안했고(2018), 2022년 Python 3.11의 기본 리스트 정렬 병합 정책으로 Timsort 기존 휴리스틱을 대체했다. | [Munro & Wild, arXiv:1805.04154 (2018)](https://arxiv.org/abs/1805.04154) / [CPython `Objects/listsort.txt`](https://github.com/python/cpython/blob/main/Objects/listsort.txt) | 초록 확인 / 원문 확인 |
| 2023 | Google DeepMind의 AlphaDev가 심층 강화학습으로 3~5개 원소 고정 크기 정렬의 어셈블리 명령어 수를 기존 인간 설계보다 줄인 분기 없는(branchless) 루틴을 발견했고, 이는 LLVM `libc++` 표준 라이브러리에 통합되었다. | [Mankowitz et al., *Nature* (2023)](https://doi.org/10.1038/s41586-023-06004-9) | 2차 출처 |

## 2026년 12월 현재

비교 기반 순차 정렬의 $\Omega(n \log n)$ 최악 하한은 정보이론적 정리이므로 변하지 않았다. 그러나 원서 239쪽이 지목한 "다른 기준에 의한 정렬"인 word RAM 정수 정렬에서는 2002년 결정적 $O(n\log\log n)$과 무작위 $O(n\sqrt{\log\log n})$까지 상한이 내려와 $\Omega(n \log n)$ 장벽을 뚜렷이 밑돌았다. 다만 일반 정수 키에 대해 결정적 또는 무작위 선형시간 $O(n)$ 정렬이 가능한지는 2026년 12월 현재도 이론 전산학의 대표적 미해결 문제로 남아 있다.

비교 정렬 실무에서는 최악 점근 복잡도보다 부분 정렬 적응성과 저수준 명령어 수가 핵심이 되었다. Python 3.11의 Powersort 채택과 LLVM `libc++`의 AlphaDev 소규모 정렬 루틴 통합은 결정 트리 하한 안에서 상수 계수와 실제 입력 분포 성능을 극한까지 끌어올린 결과이다.
