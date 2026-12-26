# 65장. 관계형 데이터베이스 (Relational Data Bases)

- 원서: 65장, 427–433쪽 (1993년판)
- 상태: 진전, 전제 바뀜
- 한 줄 요약: 대형 컴퓨터의 표준이 되어 가던 SQL은 휴대전화까지 퍼졌다. 표를 둘씩 합치는 조인보다 빠른 방법도 나왔다.

## 원서의 말

원서는 표를 다루는 관계 대수의 연산인 선택($\sigma$), 투영($\pi$), 자연 조인($\bowtie$)을 설명한다(429–430쪽). 큰 표를 먼저 합치지 말고 선택부터 하면 질의가 빨라진다(430–431쪽). 선택은 표를 한 행씩 훑어 구현하고, 큰 표 둘의 조인은 정렬한 다음 합칠 때 가장 빠르다(431쪽).

1970년대에 나온 계층형, 네트워크형, 관계형 시스템 가운데 관계형이 가장 두루 쓸 수 있고 유용한 시스템으로 인정받는다면서 관계형만 다룬다(431쪽). 질의 언어로는 최근에 개발된 **SQL**을 소개하고, SQL이 대형 컴퓨터의 관계형 데이터베이스에서 업계 표준이 되어 가고 있다고 말한다(431–432쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1999–2016 | SQL 표준이 원서의 기본형(431–432쪽)을 넘어 계속 커졌다. SQL:1999에 재귀 질의(부품의 부품을 끝까지 찾는 것처럼 되풀이하는 질의)가, SQL:2003에 윈도우 함수와 XML이, SQL:2011에 시간 데이터가, SQL:2016에 JSON이 들어갔다. | [Eisenberg & Melton, *SIGMOD Record* 28(1) (1999)](https://users.dcc.uchile.cl/~cgutierr/cursos/BD/standards.pdf), [Michels et al., *SIGMOD Record* (2018)](https://sigmodrecord.org/2018/10/19/the-new-and-improved-sql2016-standard/), [Wikipedia, SQL](https://en.wikipedia.org/wiki/SQL) | 원문 확인 (1999), 초록 확인 (2016), 2차 출처 (2003, 2011) |
| 2000 | D. Richard Hipp이 프로그램 안에 넣어 쓰는 작은 데이터베이스 SQLite를 공개했다. 지금은 모든 안드로이드 기기와 아이폰에 들어 있다. SQL이 "대형 컴퓨터"(432쪽)를 넘어 손안의 기기까지 갔다. | [SQLite 변경 기록](https://www.sqlite.org/changes.html), [보급 현황](https://www.sqlite.org/mostdeployed.html) | 원문 확인 |
| 2005 | Stonebraker 등이 표를 행이 아니라 열 단위로 저장하는 C-Store를 발표했다. 행을 하나씩 훑는 방식(431쪽)과 달리 분석에 필요한 열만 읽는다. | [Stonebraker et al., VLDB 2005](https://people.csail.mit.edu/tdanford/6830papers/stonebraker-cstore.pdf) | 원문 확인 |
| 2006–2007 | Google이 수많은 서버에 데이터를 나눠 담는 Bigtable을 발표하면서 완전한 관계형 모델은 지원하지 않는다고 밝혔다. 이듬해 Amazon은 키와 값을 저장하는 Dynamo를 발표했다. 이런 시스템을 묶어 NoSQL이라 부른다. 관계형을 가장 두루 쓸 수 있다는 말(431쪽)에 큰 예외가 생겼다. | [Chang et al., OSDI 2006](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf), [DeCandia et al., SOSP 2007 (ACM)](https://doi.org/10.1145/1294261.1294281) | 원문 확인 (Bigtable), 초록 확인 (Dynamo) |
| 2012 | Google이 세계 여러 곳에 흩어진 서버에서도 트랜잭션(여러 변경을 한 묶음으로 처리하는 일)과 SQL 방식의 질의를 지원하는 Spanner를 발표했다. 2017년 논문은 Spanner가 SQL 시스템으로 바뀐 과정을 다룬다. | [Corbett et al., OSDI 2012](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett), [Bacon et al., SIGMOD 2017](https://research.google/pubs/spanner-becoming-a-sql-system/) | 원문 확인 (2012), 초록 확인 (2017) |
| 2012 | Ngo 등이 표 여러 개의 자연 조인을 최악의 경우에도 이론적 한계만큼 빠르게 계산하는 알고리즘을 발표했다. 표를 둘씩 합치는 방식(430–431쪽)으로는 이 한계에 이르지 못하는 질의가 있다. | [Ngo et al., arXiv:1203.1952](https://arxiv.org/abs/1203.1952) | 초록 확인 |
| 2019 | 분석용 데이터베이스 DuckDB가 공개되었다. SQLite처럼 프로그램 안에 넣어 쓰고, C-Store처럼 열 단위로 다룬다. 행을 하나씩 처리하지 않고(431쪽) 값을 큰 묶음으로 한꺼번에 처리한다. | [DuckDB, Why DuckDB](https://duckdb.org/why_duckdb.html) | 원문 확인 |
| 2023–2024 | 표를 그래프(점과 선으로 이은 자료)로 보고 질의하는 SQL/PGQ가 SQL 표준에 더해졌다. 이듬해에는 그래프 전용 질의 언어 GQL이 따로 국제 표준이 되었다. | [ISO/IEC 9075-16:2023](https://committee.iso.org/standard/79473.html), [ISO/IEC 39075:2024](https://committee.iso.org/standard/76120.html), [Deutsch et al., SIGMOD 2022 (ACM)](https://doi.org/10.1145/3514221.3526057) | 원문 확인 (발행), 초록 확인 (Deutsch) |
| 2024–2025 | Xiao Hu가 여러 표를 조인한 뒤 합계 같은 값을 구하는 질의에서 1981년의 야나카키스(Yannakakis) 알고리즘을 개선했다(2024년 공개, PODS 2025 게재). 표들이 고리 모양으로 얽히지 않은 경우를 다룬다. 계산 시간은 입력과 결과의 크기로 따진다. 덧셈과 곱셈만 쓰는 부류의 알고리즘으로는 이보다 더 줄일 수 없다는 것도 증명했다. 저자는 자신이 아는 한 40년 만에 처음으로 계산량의 차수를 낮췄다고 설명한다. | [Hu, PODS 2025 (DOI)](https://doi.org/10.1145/3725241), [arXiv:2406.05536](https://arxiv.org/abs/2406.05536) | 초록 확인 |

## 2026년 12월 현재

SQL이 표준이 되리라는 전망(432쪽)은 맞았다. 대형 컴퓨터뿐 아니라 휴대전화, 웹 브라우저, 여러 대륙에 걸친 서버에서도 SQL을 쓴다. 표준도 그래프 질의를 담으며 계속 넓어지고 있다.

관계형이 모든 일을 맡지는 않는다. 열 단위 저장, 키와 값만 다루는 저장소, 그래프 데이터베이스가 함께 쓰인다. Spanner처럼 SQL 시스템으로 바뀌어 간 대규모 시스템도 있다. 조인에서는 표를 둘씩 합치는 방법(430–431쪽)이 언제나 최선은 아니라는 것이 증명되었다.
