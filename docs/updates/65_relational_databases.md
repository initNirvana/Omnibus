# 65장. 관계형 데이터베이스 (Relational Data Bases)

- 원서: 65장, 427–433쪽 (1993년판)
- 상태: `진전, 전제 바뀜`
- 한 줄 요약: 대형 컴퓨터의 표준이 되어 가던 SQL은 임베디드부터 클라우드까지 보편 표준(SQL:2023)으로 확장되었고, NoSQL·분산 SQL·컬럼형 엔진과 최악 경우 최적 조인 알고리즘으로 데이터 관리 모델과 이론이 함께 진화했다.

## 원서의 말

원서는 테이블(관계)과 튜플에 대한 수학적 이론인 관계 대수—선택($\sigma$), 투영($\pi$), 자연 조인($\bowtie$)—와 조인 전에 선택을 먼저 적용하는 질의 최적화, 정렬-병합 조인(sort-merge join) 등 구현 원리를 설명한다(429–431, 433쪽).

데이터 모델의 판도에 대해서는 1970년대에 등장한 계층형·네트워크형·관계형 3대 데이터베이스 중 **"관계형 데이터베이스가 가장 넓은 적용성과 유용성을 인정받았다"**며 관계형 모델만 다룬다(431쪽). 질의 언어로는 "최근 개발된 비절차적 질의 언어 **SQL**"을 소개하며, **"SQL은 현재 대형 컴퓨터용 관계형 데이터베이스 시스템의 업계 표준 질의 언어가 되어 가고 있다(SQL is currently becoming the industry standard query language for relational data base systems on large computers)"**는 말로 장을 맺는다(431–432쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1999–2016 | SQL 표준(ISO/IEC 9075)이 관계 대수의 기본 연산을 넘어 지속적으로 확장되었다. **SQL:1999**에서 재귀 질의(CTE)·트리거·객체-관계 확장이, **SQL:2003**에서 분석용 윈도우 함수와 XML이, **SQL:2011**에서 시간 데이터(temporal)가, **SQL:2016**에서 반정형 JSON 지원이 표준에 편입되었다. | [Wikipedia, SQL](https://en.wikipedia.org/wiki/SQL) | 2차 출처 |
| 2000 | D. Richard Hipp이 서버 없는 내장형 관계형 엔진 **SQLite**를 공개했다. SQL이 원서 432쪽의 "대형 컴퓨터"를 넘어 스마트폰·웹 브라우저·임베디드 기기 등 수십억 장치에서 가장 널리 배포되는 데이터베이스 엔진으로 확산되는 전환점이 되었다. | [SQLite 공식 사이트 (About SQLite)](https://www.sqlite.org/about.html) | 원문 확인 |
| 2006–2007 | Google의 **Bigtable**(OSDI 2006)과 Amazon의 **Dynamo**(SOSP 2007) 논문이 공개되며, 수평 확장성과 고가용성을 우선하는 **NoSQL**(키-값·문서·광폭 컬럼·그래프) 진영이 부상했다. 관계형 모델 일변도 구도(431쪽)에 처음으로 대규모 분산 웹 환경의 대안이 등장했다. | [Chang et al., OSDI 2006 (USENIX)](https://www.usenix.org/conference/osdi-06/bigtable-distributed-storage-system-structured-data), [DeCandia et al., SOSP 2007 (ACM)](https://doi.org/10.1145/1294261.1294281), [Wikipedia, NoSQL](https://en.wikipedia.org/wiki/NoSQL) | 초록 확인 |
| 2012 | 두 가지 큰 진전이 동시에 일어났다. ① Google이 **Spanner**(OSDI 2012)를 공개해 전 세계 분산 환경에서도 외부 일관성(강한 ACID)과 SQL을 제공하는 **분산 SQL / NewSQL** 시대를 열었다. ② Hung Q. Ngo, Ely Porat, Christopher Ré, Atri Rudra가 다중 테이블 자연 조인에서 기존 쌍별(binary) 조인 계획(430–431, 433쪽)보다 점근적으로 빠르며 정보이론적 출력 상한(AGM 경계)에 도달하는 **최악 경우 최적 조인(Worst-Case Optimal Join)** 알고리즘을 발표했다. | [Corbett et al., OSDI 2012 (USENIX)](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett), [Ngo et al., arXiv:1203.1952](https://arxiv.org/abs/1203.1952) | 초록 확인 |
| 2019 | 컬럼형 저장과 벡터화 실행을 내장형 프로세스에 결합한 분석용 관계형 DBMS **DuckDB**가 공개되어, 대형 데이터 웨어하우스뿐 아니라 단일 머신·클라우드 데이터 레이크(Parquet 등) 위에서도 고속 SQL 분석이 가능해졌다. | [DuckDB 공식 사이트 (Why DuckDB)](https://duckdb.org/why_duckdb.html) | 원문 확인 |
| 2023–2024 | **SQL:2023**(ISO/IEC 9075:2023)이 발간되며 관계형 테이블 위에 속성 그래프 질의를 직접 수행하는 **SQL/PGQ**(Part 16)가 표준화되었고, 2024년에는 같은 ISO 위원회가 독립 그래프 질의 언어 표준 **GQL**(ISO/IEC 39075:2024)을 제정했다. | [Deutsch et al., SIGMOD 2022 (ACM)](https://doi.org/10.1145/3514221.3526057), [Wikipedia, SQL:2023](https://en.wikipedia.org/wiki/SQL:2023), [Wikipedia, Graph Query Language](https://en.wikipedia.org/wiki/Graph_Query_Language) | 초록 확인 |

## 2026년 12월 현재

원서가 예측한 SQL의 표준화(432쪽)는 예상을 훨씬 뛰어넘어 실현되었다. SQL은 "대형 컴퓨터" 전용 언어가 아니라 임베디드(SQLite), 단일 머신 분석(DuckDB), 전 세계 분산 트랜잭션(Spanner 계열), 클라우드 데이터 레이크하우스까지 아우르는 보편 질의 인터페이스로 자리 잡았다.

동시에 "관계형 테이블과 쌍별 조인" 중심이던 원서의 전제(429–431쪽)는 크게 확장되었다. 2000년대 후반 NoSQL이 제기한 반정형·그래프·분산 확장 요구는 이후 관계형 데이터베이스 자체의 진화를 촉발했다. 2026년 현재 주류 관계형 DBMS는 JSON 문서, 속성 그래프(SQL/PGQ), AI 임베딩 벡터 검색을 단일 엔진 안에 통합하는 다중 모델(multi-model) 방향으로 수렴하고 있으며, 조인 이론에서도 쌍별 정렬-병합 조인을 넘어 다중 관계 최악 경우 최적 조인(WCOJ)이 그래프·분석 엔진에 구현되고 있다.
