# 원서가 나온 뒤에 밝혀진 것

원서(A. K. Dewdney, *The (New) Turing Omnibus*, 1993년판)에는 "아직 모른다", "지금까지의 최고 기록은", "앞으로는"이라고 적은 곳이 많다. 그 뒤 2026년 12월까지 무엇이 달라졌는지 53개 장을 조사했다.

장 이름을 누르면 원서가 했던 말, 연도별 변화, 2026년 12월 현재의 상황이 차례로 나온다. 점선 밑줄이 있는 말을 누르면 [용어집](glossary.md)의 풀이가 바로 뜬다.

## 먼저 볼 만한 것

| 원서에는 | 지금은 | 장 |
| --- | --- | --- |
| 소수를 빠르고 확실하게 판별하는 방법이 알려지지 않았다 | 2002년에 찾았다 | [50장](updates/50_detecting_primes.md) |
| 5상태 바쁜 비버의 값은 4098 이상이다 | 2024년에 정확히 4,098로 증명되었다 | [39장](updates/39_noncomputable_functions.md) |
| 섀넌 정리는 좋은 부호를 만드는 법을 알려 주지 않는다 | 1993년 터보 부호와 2008년 폴라 부호가 답을 내놓았다 | [49장](updates/49_shannons_theory.md) |
| 체커 프로그램이 사람을 한 번 이겼다 | 2007년에 완벽하게 두면 비긴다는 것이 증명되었다 | [6장](updates/06_game_trees.md) |
| RSA는 소인수분해가 어렵다는 믿음에 기댄다 | 큰 양자 컴퓨터가 나오면 깨진다. RSA를 대신할 표준이 2024년에 나왔다 | [37장](updates/37_public_key_cryptography.md) |
| 신경망은 소프트웨어 도구의 "작은 자리"를 얻었다 | 이미지와 언어 처리의 중심 기술이 되었다 | [36장](updates/36_neural_networks_that_learn.md) |
| P와 NP가 같은지 모른다 | 아직도 모른다 | [41장](updates/41_np_completeness.md) |

2026년 하반기에는 AI의 도움을 받은 큰 증명이 여럿 공개되었다. 행렬 곱셈([25장](updates/25_fast_multiplication.md)), 충족 가능성([34장](updates/34_satisfiability.md)), 근사의 한계([54장](updates/54_np_complete_problems.md)), 선형 계획법([57장](updates/57_linear_programming.md)), 리만 가설([58장](updates/58_predicate_calculus.md))이 대표적이다. 증명 검사 프로그램을 통과한 것도 있지만 사람의 심사가 끝나지 않아 `검증 중`으로 적었다.

## 장별 목차

상태는 원서와 견주어 무엇이 달라졌는지를 나타낸다.

| 상태 | 뜻 |
| --- | --- |
| <span class="status solved">풀림</span> | 원서가 미해결이라 한 문제에 답이 나왔다 |
| <span class="status open">미해결</span> | 아직 답이 없다 |
| <span class="status review">검증 중</span> | 답이 나왔다는 발표가 있지만 심사나 검토가 끝나지 않았다 |
| <span class="status progress">진전</span> | 완전한 답은 아니지만 새로 밝혀진 것이 있다 |
| <span class="status record">기록 경신</span> | 원서의 최고 기록이나 한계가 바뀌었다 |
| <span class="status changed">전제 바뀜</span> | 원서가 당연하게 여긴 조건이 달라졌다 |

| 장 | 주제 | 상태 | 요약 |
| --- | --- | --- | --- |
| 1 | [알고리즘](updates/01_algorithms.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | 사람에게 전하려고 쓴다던 느슨한 설명을 이제는 언어 모델도 읽고 프로그램으로 옮긴다. |
| 2 | [유한 오토마타](updates/02_finite_automata.md) | <span class="status progress">진전</span> | 속을 모르는 상자를 밖에서만 시험해 상태도를 그리는 방법이 은행 카드와 통신 프로그램을 검사하는 데 쓰인다. |
| 4 | [시뮬레이션](updates/04_simulation.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | 은행 콜센터의 1년 기록을 분석하니 상담 시간은 원서가 가정한 지수 분포를 따르지 않았다. |
| 5 | [괴델의 정리](updates/05_godels_theorem.md) | <span class="status open">미해결</span> <br><span class="status progress">진전</span> | <ul><li>증명되지 않은 명제의 예로 원서가 든 골드바흐 추측은 아직 미해결이다.</li><li>홀수에 대한 약한 추측은 2013년에 증명되었다.</li></ul> |
| 6 | [게임 트리](updates/06_game_trees.md) | <span class="status solved">풀림</span> <br><span class="status changed">전제 바뀜</span> | <ul><li>체커는 2007년에 풀려 양쪽이 완벽하게 두면 비긴다는 것이 증명되었다.</li><li>체스와 바둑은 아직 풀리지 않았다.</li></ul> |
| 7 | [촘스키 위계](updates/07_chomsky_hierarchy.md) | <span class="status open">미해결</span> | <ul><li>결정적 선형 유계 오토마타와 비결정적 선형 유계 오토마타의 능력은 같을까?</li><li>원서가 아무도 모른다고 한 이 문제는 지금도 미해결이다.</li></ul> |
| 8 | [난수](updates/08_random_numbers.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | <ul><li>원서는 진짜 난수를 제너 다이오드에 맡겼다.</li><li>이제는 벨 부등식 실험으로 장치를 믿지 않고도 난수를 보증할 수 있다.</li></ul> |
| 9 | [수학적 연구: 만델브로트 집합](updates/09_mathematical_research.md) | <span class="status open">미해결</span> <br><span class="status progress">진전</span> | <ul><li>만델브로트 집합이 어느 점 근처에서도 이어져 있다는 국소 연결성(MLC) 추측은 아직 미해결이다.</li><li>여러 점에서는 증명되었다.</li></ul> |
| 10 | [프로그램 정당성](updates/10_program_correctness.md) | <span class="status progress">진전</span> | 원서가 짧은 프로그램 하나로 보여 준 정당성 증명을 이제 C 컴파일러와 운영체제 커널에도 쓴다. |
| 12 | [오류 정정 부호](updates/12_error_correcting_codes.md) | <span class="status progress">진전</span> <br><span class="status record">기록 경신</span> | <ul><li>매리너 탐사선이 쓴 리드-멀러 부호가 섀넌 한계에 도달한다는 증명이 2023년에 나왔다.</li><li>오래 비어 있던 668차 아다마르 행렬은 2026년에 채워졌다.</li></ul> |
| 15 | [시간 복잡도와 공간 복잡도](updates/15_time_and_space_complexity.md) | <span class="status progress">진전</span> <br><span class="status record">기록 경신</span> <br><span class="status review">검증 중</span> | <ul><li>원서가 비교한 두 경로 문제가 모두 빨라졌다.</li><li>긴 경로를 지수 시간보다 빨리 찾는다는 2026년 결과는 검증 중이다.</li></ul> |
| 16 | [유전 알고리즘](updates/16_genetic_algorithms.md) | <span class="status record">기록 경신</span> <br><span class="status progress">진전</span> | <ul><li>유전 알고리즘이 2025년에 세계 1,904,711개 도시를 도는 외판원 문제의 최단 기록을 고쳤다.</li><li>원서가 부호 만드는 법을 설명할 때 예로 든 문제다.</li></ul> |
| 17 | [랜덤 액세스 머신](updates/17_random_access_machine.md) | <span class="status changed">전제 바뀜</span> | 어느 주소나 똑같이 빨리 읽는다는 가정이 실제 컴퓨터와 멀어져, 메모리의 거리를 셈하는 모형이 나왔다. |
| 18 | [스플라인 곡선](updates/18_spline_curves.md) | <span class="status progress">진전</span> <br><span class="status changed">전제 바뀜</span> | 유연하지 않아 쓸 수 없다던 2차 곡선으로도 점을 매끄럽게 잇는 방법이 2017년에 나왔다. |
| 19 | [컴퓨터 비전](updates/19_computer_vision.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | 다면체 그림의 선에 이름을 붙이던 규칙 대신, 이제는 학습한 신경망이 보통 사진에서 1초 안에 3차원 구조를 구한다. |
| 20 | [카르노 맵](updates/20_karnaugh_maps.md) | <span class="status progress">진전</span> <br><span class="status review">검증 중</span> | <ul><li>변수 5개까지는 가장 짧은 식의 길이를 컴퓨터로 모두 구했다.</li><li>일반적인 식 줄이기는 NP-완전보다 어려울 것으로 본다.</li></ul> |
| 21 | [뉴턴-랩슨 방법](updates/21_newton_raphson_method.md) | <span class="status progress">진전</span> | <ul><li>다항식이라면 첫 추측을 어디에 둘지 미리 정할 수 있게 되었다.</li><li>10억 차가 넘는 다항식의 근도 모두 구했다.</li></ul> |
| 22 | [최소 신장 트리](updates/22_minimum_spanning_trees.md) | <span class="status record">기록 경신</span> <br><span class="status review">검증 중</span> | 최소 신장 트리를 난수 없이 간선 수에 비례하는 시간에 구하는 알고리즘이 2026년 11월에 공개되어 검증 중이다. |
| 25 | [빠른 곱셈](updates/25_fast_multiplication.md) | <span class="status record">기록 경신</span> <br><span class="status review">검증 중</span> | <ul><li>정수 곱셈은 $O(n \log n)$에 도달했다.</li><li>행렬 곱셈 지수는 상한 2.25에 이어 하한도 2.25라는 주장이 나와 검증 중이다.</li></ul> |
| 26 | [비결정성](updates/26_nondeterminism.md) | <span class="status open">미해결</span> | 비결정적 선형 유계 오토마타가 결정적인 것보다 강력한지, P와 NP가 같은지는 2026년 12월에도 모두 미해결이다. |
| 27 | [퍼셉트론](updates/27_perceptrons.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | <ul><li>단층 퍼셉트론이 연결성을 가리지 못한다는 증명은 그대로 맞다.</li><li>연결성은 오늘날의 신경망에도 까다로운 시험 문제로 쓰인다.</li></ul> |
| 29 | [CT 스캐닝](updates/29_cat_scanning.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | <ul><li>필터 설계가 중심이던 CT 재구성에 반복 계산과 신경망이 더해졌다.</li><li>검출기는 X선 광자를 하나씩 세게 되었다.</li></ul> |
| 30 | [분할 문제](updates/30_partition_problem.md) | <span class="status review">검증 중</span> <br><span class="status progress">진전</span> | <ul><li>표를 채우는 원서의 풀이는 훨씬 빨라졌다.</li><li>2026년에는 최악의 경우에도 $2^{n/2}$보다 빠르다는 풀이가 나와 검증을 기다린다.</li></ul> |
| 32 | [고속 푸리에 변환](updates/32_fast_fourier_transform.md) | <span class="status record">기록 경신</span> <br><span class="status review">검증 중</span> | <ul><li>FFT의 $n \log n$ 앞에 붙는 상수가 줄었다.</li><li>2026년에는 $n \log n$보다 적은 연산으로 계산할 수 있다는 주장이 나와 검증 중이다.</li></ul> |
| 33 | [아날로그 계산](updates/33_analog_computation.md) | <span class="status open">미해결</span> <br><span class="status progress">진전</span> | <ul><li>아날로그 장치가 NP-완전 문제를 빠르게 푼다는 증거는 아직 없다.</li><li>다만 신경망 계산용 아날로그 칩은 다시 연구되고 있다.</li></ul> |
| 34 | [충족 가능성](updates/34_satisfiability.md) | <span class="status progress">진전</span> <br><span class="status review">검증 중</span> | 절의 길이를 고정한 충족 가능성 문제를 지수 시간보다 빨리 푼다는 알고리즘이 2026년 10월에 나와 검증 중이다. |
| 35 | [순차 정렬](updates/35_sequential_sorting.md) | <span class="status progress">진전</span> <br><span class="status review">검증 중</span> | <ul><li>비교 정렬의 하한은 그대로다.</li><li>비교에 기대지 않는 정수 정렬은 2002년 $O(n\sqrt{\log\log n})$까지 빨라졌다.</li></ul> |
| 36 | [학습하는 신경망](updates/36_neural_networks_that_learn.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | 원서가 소프트웨어 도구 중에 "작은 자리"를 얻었다고 한 신경망은 2012년 이후 이미지와 언어 처리의 중심 기술이 되었다. |
| 37 | [공개키 암호](updates/37_public_key_cryptography.md) | <span class="status changed">전제 바뀜</span> <br><span class="status record">기록 경신</span> | 양자 컴퓨터라면 소인수분해를 다항 시간에 할 수 있다는 쇼어의 1994년 결과로, RSA가 기댄 전제가 바뀌었다. |
| 39 | [계산 불가능한 함수](updates/39_noncomputable_functions.md) | <span class="status solved">풀림</span> <br><span class="status open">미해결</span> | <ul><li>원서가 4098 이상이라고만 적은 5상태 바쁜 비버의 값은 2024년에 정확히 4,098로 증명되었다.</li><li>6상태는 아직 풀리지 않았다.</li></ul> |
| 41 | [NP-완전성](updates/41_np_completeness.md) | <span class="status open">미해결</span> | <ul><li>P와 NP가 같은지는 2026년 12월에도 미해결이다.</li><li>2000년에 100만 달러가 걸린 밀레니엄 문제로 뽑혔다.</li></ul> |
| 42 | [컴퓨터를 위한 수 체계](updates/42_number_systems.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | 널리 쓰이지 않는다던 나머지 수 체계가 암호화한 채 계산하는 동형암호의 기본 도구가 되었다. |
| 43 | [해싱 저장](updates/43_storage_by_hashing.md) | <span class="status record">기록 경신</span> <br><span class="status changed">전제 바뀜</span> <br><span class="status review">검증 중</span> | 넣은 키를 옮기지 않는 해시 테이블의 탐색 한계를 두고 1985년 Yao가 세운 추측이 2025년에 반증되었다. |
| 44 | [세포 자동자](updates/44_cellular_automata.md) | <span class="status progress">진전</span> <br><span class="status solved">풀림</span> | 원서가 "머릿속" 존재라고 한 범용 계산과 자기 복제가 라이프 게임에서 실제로 돌아가는 패턴으로 만들어졌다. |
| 46 | [자기 복제 컴퓨터](updates/46_self_replicating_computers.md) | <span class="status progress">진전</span> <br><span class="status record">기록 경신</span> | <ul><li>일부만 시뮬레이션했던 E. F. 코드의 자기 복제 기계가 2010년에 통째로 구현되었다.</li><li>한 번 복제하는 데 1,000년 넘게 걸린다.</li></ul> |
| 47 | [이미지 저장](updates/47_storing_images.md) | <span class="status progress">진전</span> | 그림을 넷으로 거듭 나누는 쿼드트리는 2013년 HEVC부터 동영상 압축 표준에서 블록을 나누는 기본 구조가 되었다. |
| 49 | [섀넌의 이론](updates/49_shannons_theory.md) | <span class="status solved">풀림</span> | 섀넌 정리가 알려 주지 않는다던 '좋은 부호를 만드는 법'은 1993년 터보 부호와 2008년 폴라 부호로 답이 나왔다. |
| 50 | [소수 판별](updates/50_detecting_primes.md) | <span class="status solved">풀림</span> <br><span class="status record">기록 경신</span> | 소수를 다항 시간에 확실히 판별하는 방법을 아직 아무도 찾지 못했다던 원서의 첫 문장은 2002년 AKS 알고리즘이 나오면서 옛말이 되었다. |
| 51 | [범용 튜링 기계](updates/51_universal_turing_machines.md) | <span class="status record">기록 경신</span> <br><span class="status progress">진전</span> | <ul><li>작은 범용 튜링 기계도 지수적으로 느리지는 않다는 사실이 2006년에 증명되었다.</li><li>2009년에는 기계 크기가 15상태 2기호까지 작아졌다.</li></ul> |
| 52 | [텍스트 압축](updates/52_text_compression.md) | <span class="status progress">진전</span> <br><span class="status record">기록 경신</span> | <ul><li>허프만 부호는 지금도 압축 형식 안에서 쓰인다.</li><li>압축률 기록은 다음 글자를 예측하는 신경망이 세우고 있다.</li></ul> |
| 53 | [디스크 운영체제](updates/53_disk_operating_systems.md) | <span class="status changed">전제 바뀜</span> <br><span class="status progress">진전</span> | <ul><li>쓸 수 없다던 시작 프로그램의 메모리는 고쳐 쓸 수 있게 되었다.</li><li>컴퓨터를 켜는 순서도 달라졌다.</li></ul> |
| 54 | [NP-완전 문제들](updates/54_np_complete_problems.md) | <span class="status record">기록 경신</span> <br><span class="status review">검증 중</span> | <ul><li>NP-완전 문제의 다항시간 해법은 여전히 없다.</li><li>정점 덮개와 외판원 문제를 얼마나 가깝게 근사할 수 있는지는 훨씬 정밀하게 밝혀졌다.</li></ul> |
| 56 | [VLSI 컴퓨터](updates/56_vlsi_computers.md) | <span class="status changed">전제 바뀜</span> <br><span class="status record">기록 경신</span> | 원서가 설명한 알루미늄 배선, 폴리실리콘 게이트, 평면 트랜지스터는 첨단 칩에서 모두 다른 것으로 바뀌었다. |
| 57 | [선형 계획법](updates/57_linear_programming.md) | <span class="status progress">진전</span> <br><span class="status review">검증 중</span> | <ul><li>심플렉스 방법은 최악의 경우 지수적으로 느리지만 실제로는 빠르다.</li><li>그 까닭을 2001년에 나온 평활 분석이 이론으로 설명했다.</li></ul> |
| 58 | [술어 논리](updates/58_predicate_calculus.md) | <span class="status progress">진전</span> <br><span class="status review">검증 중</span> | <ul><li>1996년 자동 증명기가 로빈스 문제를 풀었다.</li><li>2026년에는 AI의 도움으로 쓴 리만 가설 증명이 기계 검사를 통과했다.</li><li>사람의 심사는 남아 있다.</li></ul> |
| 59 | [정지 문제](updates/59_halting_problem.md) | <span class="status progress">진전</span> | <ul><li>정지 문제는 여전히 풀 수 없다.</li><li>다만 2024년에는 빈 테이프에서 시작하는 5상태 기계가 멈추는지 하나도 빠짐없이 밝혀졌다.</li></ul> |
| 60 | [컴퓨터 바이러스](updates/60_computer_viruses.md) | <span class="status changed">전제 바뀜</span> | <ul><li>감염될 수 없다던 시작 프로그램이 공격받았다.</li><li>웜은 대형 컴퓨터를 넘어 개인용 컴퓨터와 작은 기기로 퍼졌다.</li></ul> |
| 61 | [문자열 탐색](updates/61_searching_strings.md) | <span class="status record">기록 경신</span> <br><span class="status changed">전제 바뀜</span> | 색인을 미리 만들어 두면 텍스트가 아무리 길어도 패턴이 몇 번 나오는지를 패턴 길이에 비례하는 시간에 셀 수 있게 되었다. |
| 62 | [병렬 컴퓨팅](updates/62_parallel_computing.md) | <span class="status record">기록 경신</span> <br><span class="status progress">진전</span> | <ul><li>시스톨릭 어레이는 AI 칩의 계산 장치가 되었다.</li><li>2026년에는 이분 매칭이 NC에 든다는 증명이 공개되어 검증 중이다.</li></ul> |
| 63 | [단어 문제](updates/63_word_problem.md) | <span class="status progress">진전</span> <br><span class="status open">미해결</span> | <ul><li>치환 규칙이 셋뿐인데도 단어 문제를 풀 수 없는 사전이 있음이 1996년에 밝혀졌다.</li><li>관계가 하나뿐일 때는 아직 모른다.</li></ul> |
| 64 | [논리 프로그래밍](updates/64_logic_programming.md) | <span class="status changed">전제 바뀜</span> | <ul><li>Prolog를 기본 언어로 삼으려던 제5세대 컴퓨터는 상품이 되지 못했다.</li><li>논리 프로그래밍은 특정 분야의 도구로 남았다.</li></ul> |
| 65 | [관계형 데이터베이스](updates/65_relational_databases.md) | <span class="status progress">진전</span> <br><span class="status changed">전제 바뀜</span> | <ul><li>대형 컴퓨터의 표준이 되어 가던 SQL은 휴대전화까지 퍼졌다.</li><li>표를 둘씩 합치는 조인보다 빠른 방법도 나왔다.</li></ul> |
| 66 | [처치의 논제](updates/66_churchs_thesis.md) | <span class="status changed">전제 바뀜</span> | <ul><li>튜링 기계보다 많은 것을 계산하는 장치는 여전히 없다.</li><li>다만 속도까지 모두 비슷하다는 생각은 양자 컴퓨터 때문에 흔들린다.</li></ul> |

## 확인 표시

장별 문서의 표에는 출처를 얼마나 확인했는지도 적었다. `원문 확인`은 논문이나 공식 페이지의 해당 부분을, `초록 확인`은 초록이나 소개 글을 직접 읽은 것이다. `2차 출처`는 원문을 열지 못해 다른 자료로 확인한 것이다.

## 문서가 없는 장

나머지 13개 장(3, 11, 13, 14, 23, 24, 28, 31, 38, 40, 45, 48, 55장)은 기본 개념이나 이미 끝난 증명을 설명한다. 원서의 말과 바로 이어지는 변화를 찾지 못해 문서를 만들지 않았다. 45장(쿡의 정리)이 언급하는 P와 NP 문제는 [41장](updates/41_np_completeness.md)에서 다룬다.
