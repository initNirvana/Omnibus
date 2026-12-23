# 61장. 문자열 탐색 (Searching Strings)

- 원서: 61장, 403–407쪽 (1993년판)
- 상태: `기록 경신, 전제 바뀜`
- 한 줄 요약: Boyer–Moore의 최악 비교 상한이 1994년 $3n$으로 확정되었고, 이후 FM-index(2000)와 r-index(2018–2020)가 텍스트 길이와 무관한 압축 색인 탐색으로 패러다임을 바꾸었으며 실무 스캔도 SIMD 기반으로 대체되었다.

## 원서의 말

원서는 텍스트 편집기와 워드프로세서의 일상적 작업으로 "길이 $n$ 문자열에서 주어진 패턴을 얼마나 빠르게 찾을 수 있는가?"를 묻고(403쪽), 오른쪽에서 왼쪽으로 비교하며 불일치 문자표(`table1`)와 일치 접미사표(`table2`)를 쓰는 Boyer–Moore(1977) 알고리즘을 소개한다(404–406쪽). 원서는 Boyer–Moore가 평균적으로 준선형(sublinear)이고 최악의 경우에도 $O(i + \text{width})$ 명령 안에 실행된다고 서술하며(406쪽), 큰 알파벳·짧은 패턴에서는 `table1`이, 작은 알파벳·긴 패턴에서는 `table2`가 더 유용하다고 설명한다(407쪽). 참고로 원서 405쪽 의사코드처럼 Galil 규칙 없이 단순 구현한 Boyer–Moore는 텍스트에 패턴이 여러 번 나타날 때 최악 $O(nm)$ 비교가 발생할 수 있으며, 비주기 패턴이나 첫 출현 탐색에 대한 정확한 최악 선형 상수는 원서 출간 직후에야 확정되었다.

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | Richard Cole이 Boyer–Moore 알고리즘의 최악 비교 횟수에 대한 엄밀 상·하한을 증명해, 텍스트 길이 $n$과 비주기 패턴에 대해 최대 약 $3n$회 비교가 필요함을 확정했다(학회 초판은 1991년 SODA). | [Cole, *SIAM J. Comput.* (1994)](https://doi.org/10.1137/S0097539791195543) | 2차 출처 |
| 1994 | Burrows와 Wheeler가 문자열의 순열을 이용해 가역적 블록 정렬 압축을 수행하는 Burrows–Wheeler 변환(BWT)을 발표했다. 이후 압축 전문 색인의 토대가 되었다. | [Wikipedia, Burrows–Wheeler transform (DEC SRC Report 124, 1994)](https://en.wikipedia.org/wiki/Burrows%E2%80%93Wheeler_transform) | 2차 출처 |
| 2000–2005 | Ferragina와 Manzini가 BWT 기반 압축 전문 색인인 **FM-index**를 발표했다(FOCS 2000 / JACM 2005). 텍스트를 압축 크기 안에 저장하면서 텍스트 길이 $n$에 무관하게 패턴 길이 $m$에 비례하는 $O(m)$ 시간에 출현 횟수를 탐색할 수 있게 되어, DNA(4글자 소알파벳·초대형 텍스트) 정렬 도구의 표준이 되었다. | [Ferragina & Manzini, *FOCS* (2000)](https://doi.org/10.1109/SFCS.2000.892127) / [*J. ACM* (2005)](https://doi.org/10.1145/1082036.1082039) | 2차 출처 |
| 2000–2003 | Ramesh(Hariharan)와 Vinay가 양자 탐색과 결정적 표본 추출을 결합해 길이 $n$ 텍스트에서 길이 $m$ 패턴을 $\tilde{O}(\sqrt{n}+\sqrt{m})$ 양자 시간에 찾는 알고리즘을 제시했다. | [Ramesh & Vinay, arXiv:quant-ph/0011049 (2000/2003)](https://arxiv.org/abs/quant-ph/0011049) | 초록 확인 |
| 2014 | Breslauer와 Galil이 Porat–Porat(2009)의 스트리밍 문자열 매칭을 발전시켜, $O(\log m)$ 작업 공간만으로 텍스트 문자가 도착하는 즉시 문자당 최악 $O(1)$ 실시간 처리하는 알고리즘을 발표했다. | [Breslauer & Galil, *ACM Trans. Algorithms* (2014)](https://doi.org/10.1145/2635814) | 2차 출처 |
| 2016 | Wojciech Muła 등이 AVX2 등 SIMD 벡터 명령어로 수십 바이트를 병렬 비교하는 부분 문자열 탐색 기법을 체계화했다. 이후 `ripgrep`, Rust `memchr`, 현대 C 라이브러리 구현에서 고전 Boyer–Moore를 대체했다. | [Muła, *SIMD-friendly algorithms for substring searching* (2016)](http://0x80.pl/notesen/2016-11-28-simd-strfind.html) | 원문 확인 |
| 2018–2020 | Gagie, Navarro, Prezza가 반복성이 큰 대규모 텍스트(팬게놈·버전 관리 코드 저장소 등)에서 BWT 런 수 $r$에 비례하는 $O(r)$ 공간으로 최적 시간 패턴 탐색과 위치 찾기를 지원하는 **r-index**를 발표했다(JACM 2020). | [Gagie, Navarro & Prezza, arXiv:1809.02792 (2018/2020)](https://arxiv.org/abs/1809.02792) | 초록 확인 |

## 2026년 12월 현재

원서가 전제한 "색인 없는 텍스트를 처음부터 훑는 온라인 스캔"에서는 1994년 Cole이 Boyer–Moore의 최악 $3n$ 비교 상한을 확정했고, 2009–2014년에는 $O(\log m)$ 초저메모리 실시간 스트리밍 매칭까지 이론이 확장되었다. 실무 텍스트 검색기와 편집기(403쪽)에서는 CPU의 SIMD 명령어와 분기 예측 특성 때문에 문자 단위 점프를 하는 고전 Boyer–Moore보다 SIMD 필터링과 Two-Way 알고리즘 조합이 표준이 되었다.

더 근본적인 변화는 탐색의 전제 자체가 색인 기반 압축 자료구조로 확장된 점이다. 원서 407쪽이 언급한 "작은 알파벳과 긴 패턴"의 대표 사례인 유전체 서열 탐색은 오늘날 온라인 스캔이 아니라 FM-index와 r-index 같은 압축 전문 색인으로 처리하며, 텍스트 길이 $n$이 수십억~수조 문자로 커져도 패턴 길이 $m$에만 비례하는 시간에 검색한다.
