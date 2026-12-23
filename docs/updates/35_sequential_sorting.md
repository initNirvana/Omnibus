# 35장. 순차 정렬 (Sequential Sorting)

- 원서: 35장, 237–240쪽 (1993년판)
- 상태: 진전, 검증 중
- 한 줄 요약: 비교 정렬의 하한은 그대로지만, 비교에 기대지 않는 정수 정렬은 2002년 $O(n\sqrt{\log\log n})$까지 빨라졌다.

## 원서의 말

원서는 원소 $n$개를 정렬하는 데 걸리는 최소 시간을 묻는다(237쪽). 한 번에 두 원소를 비교하는 정렬은 결정 트리로 그릴 수 있다. 원서는 그 깊이를 따져 최악의 경우 적어도 $\lceil \log_2 n! \rceil$번, 곧 $n \log n$에 비례하는 횟수만큼 비교해야 함을 증명한다(237–239쪽). 이보다 훨씬 빠른 알고리즘은 다른 근거로 정렬하거나("on some other basis") 많은 비교를 병렬로 해야 한다고 적는다(239쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1995 | Andersson 등이 정수를 $O(n \log\log n)$ 시간에 정렬하는 알고리즘을 발표했다(학술지판은 1998년). 컴퓨터가 한 워드 안의 여러 비트를 한꺼번에 계산한다는 점을 이용한다. 239쪽이 말한 "다른 근거"의 예다. | [Andersson 등, *J. Comput. Syst. Sci.* (1998)](https://doi.org/10.1006/jcss.1998.1580) | 2차 출처 |
| 2002 | Han과 Thorup이 정수 $n$개를 평균 $O(n\sqrt{\log\log n})$ 시간에 정렬하는 알고리즘을 발표했다. 난수를 쓴다. | [Han & Thorup, *FOCS* (2002)](https://doi.org/10.1109/SFCS.2002.1181890) | 2차 출처 |
| 2002 | Tim Peters가 Python에 Timsort를 넣었다. 이미 정렬된 구간을 찾아 합치므로 정렬된 자료에서는 비교가 $n-1$번으로 끝난다. 최악의 경우 $O(n \log n)$이라는 증명은 2018년에 나왔다. | [CPython `Objects/listsort.txt`](https://github.com/python/cpython/blob/main/Objects/listsort.txt) / [Auger 등, arXiv:1805.08612 (2018)](https://arxiv.org/abs/1805.08612) | 원문 확인 / 초록 확인 |
| 2004 | Han이 난수 없이 정수를 $O(n \log\log n)$ 시간과 선형 공간에 정렬하는 알고리즘을 학술지에 실었다(학회 초판은 2002년 STOC). | [Han, *J. Algorithms* (2004)](https://doi.org/10.1016/j.jalgor.2003.09.001) | 2차 출처 |
| 2004–2022 | 원소 $n$개에 꼭 필요한 비교 횟수 $S(n)$이 컴퓨터 탐색으로 더 밝혀졌다. Peczarski가 $S(13)=34$, $S(14)=38$, $S(22)=71$을, Stober와 Weiß가 $S(16)=46$, $S(17)=50$, $S(18)=54$를 증명했다. 239쪽의 하한은 16개일 때 45이므로 실제로는 한 번 더 필요하다. | [Peczarski, *Algorithmica* (2004)](https://doi.org/10.1007/s00453-004-1100-7) / [Stober & Weiß, arXiv:2206.05597 (2022)](https://arxiv.org/abs/2206.05597) | 초록 확인 |
| 2018–2022 | Munro와 Wild가 정렬된 구간을 거의 최적의 순서로 합치는 Powersort를 발표했다. Python은 3.11부터 Timsort의 병합 순서를 이 방법으로 정한다. | [Munro & Wild, arXiv:1805.04154 (2018)](https://arxiv.org/abs/1805.04154) / [CPython `Objects/listsort.txt`](https://github.com/python/cpython/blob/main/Objects/listsort.txt) | 초록 확인 / 원문 확인 |
| 2023 | Google DeepMind의 AlphaDev가 강화학습으로 원소 3~5개를 정렬하는 더 짧은 기계어 코드를 찾았다. 이 코드는 C++ 표준 라이브러리인 LLVM `libc++`에 들어갔다. | [Mankowitz 등, *Nature* (2023)](https://doi.org/10.1038/s41586-023-06004-9) | 초록 확인 |
| 2026 | 10월 Li, Li, Liu가 메모리에 다 들어가지 않는 정수를 디스크에 두고 정렬할 때, 비교만 하는 정렬보다 디스크를 덜 읽고 쓰는 알고리즘을 공개했다. 메모리 크기 등이 일정한 범위에 있을 때의 결과다. 숫자를 비교하는 데 그치지 않고 계산에 쓰면 이런 일이 가능한지는 1988년에 Aggarwal과 Vitter가 물은 문제다. 저자들이 Lean(증명을 기계로 검사하는 프로그램) 증명을 붙였고 검증 중이다. | [Li, Li & Liu, arXiv:2610.20079 (2026)](https://arxiv.org/abs/2610.20079) | 초록 확인 |

## 2026년 12월 현재

비교 정렬에 $n \log n$에 비례하는 비교가 필요하다는 239쪽의 하한은 증명된 정리이고 바뀌지 않았다. 다른 근거를 쓰는 정수 정렬은 이 하한보다 빠르다. 다만 워드 길이에 상관없이 정수를 $O(n)$ 시간에 정렬할 수 있는지는 아직 모른다.

실제 정렬 프로그램은 다른 쪽에서 빨라졌다. Python의 Timsort와 Powersort는 일부가 이미 정렬된 자료를 잘 다루고, AlphaDev의 코드는 원소가 몇 개뿐일 때의 시간을 줄였다.
