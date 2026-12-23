# 용어집

[장별 뒷이야기](since_the_book.md)를 읽다가 막히는 말을 찾아보는 곳이다. 분야별로 나누고 그 안에서는 가나다순으로 적었다. 사이트의 검색창에 낱말을 넣으면 더 빨리 찾는다.

"나오는 곳"은 그 말이 나오는 대표적인 장이고, 전부는 아닐 수 있다.

## 계산과 복잡도

### ∃R-완전 (∃R-complete)

여러 개의 다항식 등식과 부등식을 한꺼번에 만족하는 실수가 있는지 묻는 문제만큼 어렵다는 뜻이다. NP-완전 문제보다 쉽지 않다는 것은 증명되었고, 더 어려울 것으로 본다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 3-SAT과 k-SAT (3-SAT, k-SAT)

SAT에서 절마다 변수를 3개까지만 쓰도록 제한하면 3-SAT이고, 일반적으로 $k$개까지 쓰게 하면 $k$-SAT이다. 문헌에 따라 정확히 $k$개로 정하기도 한다. 2-SAT은 다항 시간에 풀리지만 3-SAT부터는 NP-완전이다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [34장](updates/34_satisfiability.md)

### 가역 튜링 기계 (reversible Turing machine)

계산을 거꾸로 되짚을 수 있는 튜링 기계다. 어떤 순간을 보아도 바로 앞 단계가 많아야 하나뿐이다. 보통의 튜링 기계보다 조건이 까다로워서 작게 만들기가 더 어렵다.

나오는 곳: [51장](updates/51_universal_turing_machines.md)

### 강한 다항 시간 (strongly polynomial time)

계산 횟수가 숫자의 개수로만 정해지고 숫자가 몇 자리인지와는 상관없는 다항 시간이다. 표에 적힌 값이 5에서 5,000,000으로 커져도 덧셈과 곱셈의 횟수에 대한 보장이 그대로다.

나오는 곳: [57장](updates/57_linear_programming.md)

### 결정적/비결정적 (Deterministic/Nondeterministic)

다음에 할 일이 언제나 하나로 정해지면 결정적이고, 여러 갈래 가운데 고를 수 있으면 비결정적이다. 비결정적 기계는 답으로 가는 갈래가 하나라도 있으면 답을 찾은 것으로 친다. 이론에서 쓰는 가상의 기계이며 동전을 던져 고르는 무작위와는 다르다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md), [41장](updates/41_np_completeness.md)

### 계산 불가능한 함수 (noncomputable function)

값은 분명히 정해져 있지만 모든 입력에서 그 값을 구해 주는 프로그램은 있을 수 없는 함수다. 바쁜 비버 함수가 대표적이다. 5처럼 정해진 입력 하나의 값은 따로 증명해 알아낼 수도 있다.

나오는 곳: [39장](updates/39_noncomputable_functions.md)

### 공간 (Space)

계산하는 동안 쓰는 메모리의 양이다. 메모리는 지우고 다시 쓸 수 있지만 지나간 시간은 다시 쓸 수 없어서, 적은 공간으로도 긴 계산을 할 수 있다. $\mathrm{DSPACE}(n)$은 결정적 기계가, $\mathrm{NSPACE}(n)$은 비결정적 기계가 입력 길이 $n$에 비례하는 공간으로 푸는 문제의 모임이다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md), [27장](updates/27_perceptrons.md), [41장](updates/41_np_completeness.md)

### 규칙 110 (Rule 110)

한 줄로 늘어선 칸이 자기와 양옆 칸만 보고 0과 1을 바꾸는 세포 자동자다. 가능한 256가지 규칙 중 110번이다. 이렇게 단순해도 무엇이든 계산할 수 있다는 것이 증명되었다.

나오는 곳: [44장](updates/44_cellular_automata.md)

### 글라이더와 글라이더 건 (glider, glider gun)

글라이더는 라이프 게임에서 모양을 되찾으며 비스듬히 움직이는 다섯 칸짜리 무늬다. 네 세대마다 대각선으로 한 칸 간다. 글라이더 건은 글라이더를 일정한 간격으로 계속 내보내는 무늬다.

나오는 곳: [44장](updates/44_cellular_automata.md)

### 논리 회로 (Boolean Circuit)

"그리고", "또는", "아님"을 계산하는 소자를 이어 만든 계산 모형이다. 불 회로라고도 한다. 소자의 개수를 크기, 입력에서 출력까지 거치는 소자의 최대 개수를 깊이라고 한다. 상수 차수 회로는 소자 하나에 들어오는 선의 수를 정해 둔 것이고, 임계 회로는 합이 기준값을 넘는지 따지는 소자를 쓴다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [27장](updates/27_perceptrons.md), [41장](updates/41_np_completeness.md), [56장](updates/56_vlsi_computers.md)

### 다항 계층과 Σ₂ᵖ-완전 (polynomial hierarchy, Σ₂ᵖ-complete)

NP보다 어려워 보이는 문제들을 층층이 나눈 것이다. NP의 바로 위층이 $\Sigma_2^p$이고, 그 층에서 가장 어려운 문제를 $\Sigma_2^p$-완전이라고 한다. "이 식과 같은 뜻인 더 짧은 식이 있는가"가 그런 문제다. 짧은 식을 받아도 뜻이 같은지 확인하는 일부터 어렵다.

나오는 곳: [20장](updates/20_karnaugh_maps.md)

### 다항 시간 (Polynomial Time)

걸리는 시간이 입력 크기 $n$의 $n^2$이나 $n^3$ 같은 거듭제곱을 넘지 않는다는 뜻이다. $n=100$일 때 $n^2$은 1만이지만 $2^n$은 31자리 수다. 복잡도 이론에서는 다항 시간에 풀리면 대체로 풀 만한 문제로 친다. 다만 $n^{100}$도 다항 시간이라서 늘 실제로 빠르다는 말은 아니다.

나오는 곳: [30장](updates/30_partition_problem.md), [37장](updates/37_public_key_cryptography.md), [50장](updates/50_detecting_primes.md), [54장](updates/54_np_complete_problems.md), [57장](updates/57_linear_programming.md)

### 단어 문제 (word problem)

정해진 규칙대로 글자를 바꿔 한 문자열에서 다른 문자열로 갈 수 있는지 묻는 문제다. 규칙이 "ab를 ba로" 하나뿐이면 aab는 aba를 거쳐 baa가 된다. 어떤 규칙 묶음에는 답을 언제나 알아내는 방법이 없다.

나오는 곳: [63장](updates/63_word_problem.md)

### 라이프 게임 (Game of Life)

칸마다 삶과 죽음 두 상태만 있는 세포 자동자다. 살아 있는 칸은 이웃 여덟 칸 중 둘이나 셋이 살아 있으면 살아남고, 죽은 칸은 정확히 셋이면 살아난다. 존 콘웨이가 1970년에 발표했다.

나오는 곳: [44장](updates/44_cellular_automata.md), [46장](updates/46_self_replicating_computers.md)

### 로그 (Logarithm)

어떤 수를 몇 번 곱해야 목표한 수가 되는지 센 값이다. 2를 20번 곱하면 약 100만이므로 $\log_2 1{,}000{,}000$은 약 20이다. 입력이 두 배로 늘어도 이 값은 1만 늘어서, 로그에 비례하는 시간은 아주 천천히 늘어난다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [25장](updates/25_fast_multiplication.md), [32장](updates/32_fast_fourier_transform.md), [33장](updates/33_analog_computation.md), [35장](updates/35_sequential_sorting.md)

### 로그공간 (Logarithmic Space)

입력 길이의 로그에 비례하는 아주 적은 메모리만 쓰는 계산이다. 입력은 읽기만 하고 이 메모리에 넣지 않는다. 입력이 100만 글자여도 약 20비트의 몇 배만 쓰므로 글자의 위치 몇 개를 적어 두는 정도다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 무작위 알고리즘 (Randomized Algorithm)

계산하는 도중에 동전을 던지듯 난수를 써서 다음에 할 일을 고르는 방법이다. 답은 늘 맞고 시간만 달라지는 것도 있고, 시간은 정해져 있지만 작은 확률로 틀리는 것도 있다. 틀릴 수 있는 방법도 여러 번 되풀이하면 틀릴 확률을 아주 작게 줄일 때가 많다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [8장](updates/08_random_numbers.md), [22장](updates/22_minimum_spanning_trees.md), [30장](updates/30_partition_problem.md), [54장](updates/54_np_complete_problems.md)

### 바쁜 비버 (busy beaver)

빈 테이프에서 시작해 언젠가 멈추는 튜링 기계 가운데 1을 가장 많이 남기거나 가장 오래 도는 기계를 찾는 문제다. 2상태 기계는 1을 많아야 4개 남긴다. 상태가 늘면 값이 너무 빨리 커져서 모든 크기에 통하는 계산법은 없다.

나오는 곳: [39장](updates/39_noncomputable_functions.md)

### 범용 계산 (universal computation)

알맞은 입력을 주면 튜링 기계가 하는 계산을 무엇이든 해낼 수 있는 능력이다. 규칙이 아주 단순한 라이프 게임도 이 능력이 있다. 할 수 있다는 뜻일 뿐 빠르다는 뜻은 아니다.

나오는 곳: [33장](updates/33_analog_computation.md), [44장](updates/44_cellular_automata.md), [46장](updates/46_self_replicating_computers.md)

### 범용 구성자 (universal constructor)

설계도를 읽어 적힌 대로 다른 기계를 지어 주는 기계다. 자기 자신의 설계도를 넣고 설계도까지 베끼게 하면 자기 복제가 된다. 폰 노이만이 세포 자동자 위에 설계했다.

나오는 곳: [46장](updates/46_self_replicating_computers.md)

### 범용 튜링 기계 (universal Turing machine)

다른 튜링 기계의 설명서를 입력으로 받아 그 기계처럼 움직이는 튜링 기계다. 프로그램을 바꿔 넣으면 다른 일을 하는 오늘날의 컴퓨터와 같은 생각이다. `(15, 2)`는 상태 15개와 기호 2개로 만든 범용 기계를 가리킨다.

나오는 곳: [44장](updates/44_cellular_automata.md), [51장](updates/51_universal_turing_machines.md), [정오표](errata.md)

### 보손 샘플링 (boson sampling)

빛 알갱이 여러 개를 거울이 얽힌 장치에 통과시켜 어느 출구로 나오는지 표본을 뽑는 일이다. 모든 계산을 하는 장치는 아니다. 그래도 보통 컴퓨터로 똑같이 흉내 내기는 어렵다고 본다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 복잡도 클래스 (Complexity Class)

비슷한 시간이나 메모리로 풀리는 문제를 한데 묶은 모임이다. P는 다항 시간에 풀리는 문제의 묶음이다. 두 클래스가 같다는 증명은 달라 보이던 두 조건이 사실은 같은 힘을 낸다는 뜻이다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md), [33장](updates/33_analog_computation.md), [36장](updates/36_neural_networks_that_learn.md), [41장](updates/41_np_completeness.md)

### 분할 문제와 부분집합 합 (Partition, Subset Sum)

분할 문제는 여러 정수를 합이 같은 두 묶음으로 나눌 수 있는지 묻는다. 3, 1, 4, 2는 3+2와 1+4로 나눌 수 있다. 부분집합 합은 몇 개를 골라 정해진 합을 만들 수 있는지 묻는다. 둘 다 NP-완전이지만 수가 작으면 빨리 풀린다.

나오는 곳: [30장](updates/30_partition_problem.md), [37장](updates/37_public_key_cryptography.md)

### 상대화와 대수화 장벽 (relativization, algebrization)

P 대 NP 문제를 못 푸는 증명 기법이 어떤 것인지 가려내는 기준이다. 답을 바로 알려 주는 가상의 도우미(오라클)를 붙여도 그대로 통하는 기법은 상대화한다고 한다. 그런 기법으로는 이 문제를 풀 수 없다. 대수화 장벽은 여기에 다항식을 쓰는 기법까지 더해도 모자란다는 결과다.

나오는 곳: [41장](updates/41_np_completeness.md)

### 상수 시간 (constant time, O(1))

자료가 많아져도 걸리는 시간이 일정한 한도를 넘지 않는다는 뜻이다. 자료가 천 개든 십억 개든 몇 단계 안에 끝난다면 상수 시간이다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 상전이와 문턱 (Phase Transition, Threshold)

조건을 조금씩 바꾸다가 어떤 값을 지나는 순간 성질이 갑자기 바뀌는 현상이 상전이이고, 그 값이 문턱이다. 물이 0도 근처에서 어는 것과 닮아서 물리학의 말을 빌렸다. 무작위로 만든 3-SAT 식은 절의 수가 변수의 약 4.27배를 넘으면 대부분 풀리지 않게 된다.

나오는 곳: [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md)

### 상태와 기호, 전이 (state, symbol, transition)

튜링 기계의 크기를 재는 말이다. 상태는 기계가 지금 어느 단계에 있는지 나타내고, 기호는 테이프 한 칸에 적을 수 있는 글자다. 전이는 "이 상태에서 이 글자를 읽으면 이렇게 하라"는 규칙 하나다. 5상태 2기호 기계라면 전이가 많아야 열 개다.

나오는 곳: [5장](updates/05_godels_theorem.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [39장](updates/39_noncomputable_functions.md), [46장](updates/46_self_replicating_computers.md), [59장](updates/59_halting_problem.md)

### 상한 (Upper Bound)

아무리 많아도 이만큼을 넘지 않는다고 알려진 값이다. 어떤 문제를 $n^2$ 시간에 푸는 방법을 찾으면 그 문제에 필요한 시간의 상한은 $n^2$이 된다. 더 빠른 방법이 나오면 상한이 내려간다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [32장](updates/32_fast_fourier_transform.md)

### 선형 유계 오토마타 (Linear Bounded Automaton, LBA)

입력 길이에 비례하는 만큼만 테이프를 쓰는 튜링 기계다. 입력이 1,000글자면 1,000칸이나 그 몇 배까지만 쓴다. 푸시다운 오토마타보다 강하고, 테이프를 마음껏 쓰는 튜링 기계보다는 약하다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 세포 자동자 (cellular automaton)

바둑판 같은 칸들이 이웃을 보고 한꺼번에 상태를 바꾸는 계산 모형이다. 모든 칸이 같은 규칙을 따른다. 규칙이 간단해도 복잡한 무늬가 생긴다.

나오는 곳: [44장](updates/44_cellular_automata.md)

### 스타이너 트리 (Steiner Tree)

정해진 점들을 모두 잇는 가장 짧은 연결망을 찾는 문제다. 중간에 다른 점을 거쳐도 된다는 점이 최소 신장 트리와 다르다. 정삼각형의 세 꼭짓점은 두 변으로 잇는 것보다 가운데에 점을 하나 두고 잇는 편이 짧다. 33장에는 슈타이너로 적혀 있다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [33장](updates/33_analog_computation.md)

### 약한 범용 (weakly universal)

테이프 양쪽에 정해진 무늬가 끝없이 되풀이되어 있어도 된다는 조건을 붙인 범용 튜링 기계다. 보통은 입력 바깥이 빈칸이어야 한다. 조건이 느슨한 만큼 기계를 더 작게 만들 수 있다.

나오는 곳: [51장](updates/51_universal_turing_machines.md)

### 언어 (Formal Language)

계산 이론에서는 조건에 맞는 글자열을 모두 모은 것을 언어라고 부른다. $a$를 몇 번 쓴 뒤 $b$를 똑같은 횟수만큼 쓴 글자열($ab$, $aabb$, $aaabbb$)의 모임도 언어다. 기계가 언어를 받아들인다는 말은 어떤 글자열이 그 모임에 드는지 가려낸다는 뜻이다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 여집합 (Complement)

어떤 모임에 들지 않는 것을 모두 모은 것이다. 짝수의 여집합은 홀수다. 계산 이론에서는 "그렇다"와 "아니다"를 뒤집은 문제를 말하며, 비결정적 기계에서는 뒤집은 문제가 더 어려울 수도 있다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 역모노이드 (inverse monoid)

글자를 이어 붙이는 계산에서 글자마다 되돌리는 짝을 둔 구조다. 짝을 붙여도 글자가 깨끗이 지워지지는 않는다는 점이 보통의 역수와 다르다. $a$와 짝 $a'$ 사이에는 $a\,a'a = a$가 성립한다.

나오는 곳: [63장](updates/63_word_problem.md)

### 오라클 (oracle)

정해진 물음에 한 걸음 만에 답해 준다고 가정한 가상의 도우미다. 실제로 있는 장치는 아니다. 도우미를 똑같이 붙여 주고 어느 기계가 더 빠른지 견줄 때 쓴다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 오토마타 (Automata)

글자를 차례로 읽으며 정해진 규칙대로 상태를 바꾸고, 마지막에 그 글자열을 받아들일지 정하는 이론상의 기계다. 메모리를 얼마나 주느냐에 따라 종류가 나뉜다. 상태만 있는 것이 유한 오토마타이고, 맨 위에만 쌓고 꺼내는 기억 장치를 더한 것이 푸시다운 오토마타다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 외판원 문제 (Traveling Salesman Problem, TSP)

여러 도시를 한 번씩 모두 들르고 출발지로 돌아오는 가장 짧은 길을 찾는 문제다. 도시가 20개만 되어도 도는 순서가 약 6경 가지다. 아주 짧은 길을 찾는 방법은 많지만, 그보다 짧은 길이 없다고 증명하기는 훨씬 어렵다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [33장](updates/33_analog_computation.md), [41장](updates/41_np_completeness.md), [54장](updates/54_np_complete_problems.md)

### 유사다항 시간 (Pseudopolynomial Time)

입력에 나오는 수의 크기로 재면 다항 시간이지만, 수를 적은 자릿수로 재면 그렇지 않은 경우다. 10억은 열 자리면 적지만, 1부터 10억까지 칸을 만드는 표는 10억 칸이 필요하다. 그래서 수가 작으면 빠르고 자릿수가 많아지면 급격히 느려진다.

나오는 곳: [30장](updates/30_partition_problem.md)

### 유일 게임 추측 (Unique Games Conjecture, UGC)

근사 알고리즘이 어디까지 가까워질 수 있는지 설명하려고 2002년에 나온 추측이다. 변수를 둘씩 묶고, 한쪽 값을 정하면 다른 쪽 값도 하나로 정해지는 조건을 잔뜩 준다고 하자. 조건을 거의 다 지킬 수 있는 경우와 거의 못 지키는 경우를 가리는 일이 NP-난해라고 말한다.

나오는 곳: [54장](updates/54_np_complete_problems.md)

### 의사난수 생성기 (pseudorandom generator)

짧은 진짜 난수를 늘려 무작위처럼 보이는 긴 수열을 만드는 계산이다. 시작값이 같으면 결과도 늘 같으므로 진짜 난수는 아니다. 강한 생성기의 출력은 웬만한 계산으로는 진짜 난수와 구별하지 못한다.

나오는 곳: [8장](updates/08_random_numbers.md), [41장](updates/41_np_completeness.md)

### 일반 재귀 함수 (general recursive function)

0과 "1 더하기" 같은 간단한 함수에서 시작해 정해진 방법으로 조립한 함수다. 앞의 값으로 다음 값을 구하는 방법과 조건에 맞는 가장 작은 수를 찾는 방법을 쓴다. 이렇게 만든 함수는 튜링 기계로 계산할 수 있는 함수와 정확히 같다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 자연 증명 장벽 (Natural Proofs barrier)

P와 NP가 다르다는 것을 흔한 방식으로는 증명할 수 없는 까닭을 밝힌 결과다. 회로의 한계를 보인 증명은 대개 비슷한 틀을 쓴다. 좋은 의사난수 생성기가 있다면 그 틀로는 P와 NP를 가를 수 없다.

나오는 곳: [41장](updates/41_np_completeness.md)

### 전수 탐색 (Exhaustive Search)

가능한 경우를 하나도 빠짐없이 시험하는 방법이다. 네 자리 비밀번호라면 0000부터 9999까지 1만 가지를 모두 넣어 보는 일과 같다. 답을 놓치지 않지만 경우의 수가 조금만 커져도 쓸 수 없게 된다.

나오는 곳: [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md)

### 절과 CNF (Clause, Conjunctive Normal Form)

절은 변수나 그 부정을 "또는"으로 묶은 조각이고, CNF는 절을 모두 "그리고"로 이은 논리식이다. "($x$ 또는 $y$) 그리고 ($x$가 아님 또는 $z$)"는 절이 두 개인 CNF다. 식 전체가 참이 되려면 모든 절이 참이어야 한다.

나오는 곳: [34장](updates/34_satisfiability.md), [54장](updates/54_np_complete_problems.md), [58장](updates/58_predicate_calculus.md), [64장](updates/64_logic_programming.md), [정오표](errata.md)

### 점근적 (asymptotic)

입력이 한없이 커질 때 어떻게 되는지만 본다는 뜻이다. 두 방법이 점근적으로 같다면 크기가 커질수록 걸리는 시간의 비가 1에 가까워진다. 입력이 작을 때는 차이가 날 수 있다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 정규 언어와 문맥 자유 언어 (Regular and Context-Free Languages)

촘스키 위계에서 가장 단순한 두 단계의 언어다. 유한 오토마타가 가려내는 것이 정규 언어이고, 비결정적 푸시다운 오토마타가 가려내는 것이 문맥 자유 언어다. 괄호가 제대로 짝지어졌는지 따지는 일은 겹치는 깊이에 제한이 없으면 정규 언어로는 안 되고 문맥 자유 언어로는 된다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md)

### 정지 문제 (halting problem)

프로그램과 입력을 받아 언젠가 멈추는지 영원히 도는지 알아맞히는 문제다. 모든 프로그램에 통하는 방법은 없다는 것이 증명되어 있다. 한 프로그램만 놓고 멈추는지 알아내는 일은 가능할 때가 많다.

나오는 곳: [59장](updates/59_halting_problem.md), [63장](updates/63_word_problem.md), [66장](updates/66_churchs_thesis.md)

### 준다항 시간 (quasi-polynomial time)

다항 시간보다는 길지만 지수 시간보다는 훨씬 짧은 시간이다. $n^{\log n}$처럼 지수가 입력 크기의 로그를 따라 천천히 커진다.

나오는 곳: [54장](updates/54_np_complete_problems.md)

### 지수 시간 (Exponential Time)

걸리는 시간이 $2^n$처럼 입력 크기만큼 거듭제곱되어 늘어난다는 뜻이다. $2^n$번 계산하는 방법은 입력이 하나 늘 때마다 두 배로 오래 걸린다. $n=30$이면 약 10억 번이고 $n=60$이면 그 10억 배쯤이다.

나오는 곳: [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md), [51장](updates/51_universal_turing_machines.md), [57장](updates/57_linear_programming.md)

### 채이틴 상수 Ω (Chaitin's Constant)

아무렇게나 고른 프로그램이 언젠가 멈출 확률이다. 0과 1 사이의 정해진 수이지만 모든 자릿수를 차례로 계산해 주는 프로그램은 없다. 프로그램을 적는 방식에 따라 값이 달라진다. Ω 표기와 글자만 같고 다른 말이다.

나오는 곳: [8장](updates/08_random_numbers.md)

### 처치의 논제 (Church's thesis)

사람이 절차대로 계산할 수 있는 것은 모두 튜링 기계로도 계산할 수 있다는 주장이다. "절차대로 계산한다"는 말이 수학 용어가 아니어서 보통의 정리처럼 증명하지는 못한다. 다만 지금까지 나온 계산 방식이 모두 이 주장에 들어맞았다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 촘스키 위계 (Chomsky Hierarchy)

언어를 만드는 규칙이 얼마나 자유로운지에 따라 네 단계로 나눈 분류다. 각 단계에는 그 언어를 알아보는 기계가 짝지어진다. 유한 오토마타, 비결정적 푸시다운 오토마타, 비결정적 선형 유계 오토마타, 튜링 기계 순서로 강해진다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md)

### 최악의 경우와 평균 (Worst Case and Average Case)

같은 방법이라도 입력에 따라 걸리는 시간이 다르다. 그중 가장 오래 걸리는 때를 재면 최악의 경우이고, 여러 입력이나 무작위 선택에 걸쳐 고르게 재면 평균이다. 카드 100장을 앞에서부터 뒤져 한 장을 찾으면 최악은 100번, 평균은 약 50번이다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [30장](updates/30_partition_problem.md), [35장](updates/35_sequential_sorting.md), [43장](updates/43_storage_by_hashing.md), [61장](updates/61_searching_strings.md)

### 콜라츠 추측 (Collatz conjecture)

어떤 양의 정수에서 시작해도 언젠가 1이 된다는 추측이다. 짝수면 2로 나누고 홀수면 3을 곱해 1을 더하는 일을 되풀이한다. 6은 3, 10, 5, 16, 8, 4, 2, 1로 간다. 규칙은 쉽지만 증명은 아직 없다.

나오는 곳: [39장](updates/39_noncomputable_functions.md)

### 콜모고로프 복잡도 (Kolmogorov Complexity)

어떤 글자열을 출력하는 가장 짧은 프로그램의 길이다. 0을 100만 번 쓴 글자열은 짧은 프로그램으로 만들 수 있어 복잡도가 낮다. 규칙이 없어 그대로 적는 것보다 줄일 수 없는 글자열은 무작위라고 본다. 아무 글자열이나 받아 이 값을 구해 주는 프로그램은 없다.

나오는 곳: [8장](updates/08_random_numbers.md), [41장](updates/41_np_completeness.md)

### 튜링 기계 (Turing Machine)

계산이 무엇인지 따지려고 1936년에 앨런 튜링이 생각해 낸 상상 속의 단순한 기계다. 긴 테이프의 칸을 하나씩 읽고 쓰며 정해진 규칙표대로 움직인다. 단순하지만 메모리가 모자라지 않다면 오늘날의 컴퓨터가 하는 계산을 모두 해낸다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [44장](updates/44_cellular_automata.md), [51장](updates/51_universal_turing_machines.md), [59장](updates/59_halting_problem.md), [66장](updates/66_churchs_thesis.md)

### 판정할 수 없는 문제 (Undecidable Problem)

어떤 입력에도 "예"나 "아니요"를 옳게 답하고 끝나는 프로그램이 아예 없는 문제다. 아직 방법을 못 찾은 것이 아니라 없다는 것이 증명되었다. 아무 프로그램이나 받아 그것이 언젠가 멈추는지 가리는 문제가 대표적이다.

나오는 곳: [5장](updates/05_godels_theorem.md), [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md), [41장](updates/41_np_completeness.md), [63장](updates/63_word_problem.md)

### 평활 분석 (smoothed analysis)

최악의 입력을 아주 조금 무작위로 흔든 뒤 평균 시간을 재는 분석이다. 흔들었을 때 빨라진다면 느린 입력은 숫자가 정교하게 맞아떨어진 드문 경우라고 볼 수 있다. 심플렉스 방법이 실제로 빠른 까닭을 이 방법으로 설명했다.

나오는 곳: [57장](updates/57_linear_programming.md)

### 하한 (Lower Bound)

아무리 적어도 이만큼은 필요하다고 증명된 값이다. 비교만으로 $n$개를 정렬하려면 $n \log n$에 비례하는 횟수가 꼭 필요한데, 이것이 정렬의 하한이다. 상한과 하한이 만나면 가장 좋은 방법을 찾은 것이다. 하한을 구하려면 아직 나오지 않은 방법까지 모두 따져야 해서 증명하기가 어렵다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [30장](updates/30_partition_problem.md), [32장](updates/32_fast_fourier_transform.md), [35장](updates/35_sequential_sorting.md), [39장](updates/39_noncomputable_functions.md)

### 해밀턴 경로 (Hamiltonian Path)

그래프의 모든 점을 정확히 한 번씩 지나는 길이다. 이런 길이 있는지 묻는 문제는 NP-완전이다. 점이 조금만 늘어도 따져 볼 순서가 폭발적으로 많아진다.

나오는 곳: [33장](updates/33_analog_computation.md)

### 확장된 논제 (extended Church–Turing thesis)

처치의 논제에 속도를 더한 주장이다. 현실의 어떤 계산 장치든 난수를 쓰는 튜링 기계로 흉내 낼 수 있고, 이때 시간은 다항식만큼만 더 든다고 말한다. 양자 컴퓨터가 유력한 반례 후보다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 환원 (reduction)

어떤 문제를 다른 문제로 바꿔 푸는 일이다. A를 B로 빠르게 바꿀 수 있으면 B를 푸는 방법으로 A도 풀 수 있고, A가 어려우면 B도 어렵다. 문서에는 "변환"이나 "바꾸는 과정"으로도 나온다.

나오는 곳: [41장](updates/41_np_completeness.md), [54장](updates/54_np_complete_problems.md)

### 회로 복잡도 (circuit complexity)

함수를 계산하는 회로를 만들 때 부품이 얼마나 필요한지 따지는 분야다. 여기서 회로는 AND와 OR 같은 간단한 연산을 이어 놓은 그림이다. 어떤 NP 문제에 다항식보다 큰 회로가 꼭 필요하다는 것을 보이면 P와 NP가 다르다는 증명이 된다.

나오는 곳: [41장](updates/41_np_completeness.md), [56장](updates/56_vlsi_computers.md)

### ETH (Exponential Time Hypothesis)

3-SAT을 풀려면 최악의 경우 변수 수에 따라 지수로 늘어나는 시간이 꼭 필요하다는 가설이다. 우리말로는 지수 시간 가설이라고 한다. P와 NP가 다르다는 것보다 강한 가정이라서 ETH가 거짓이어도 P와 NP는 다를 수 있다. 2026년 10월에 거짓이라는 증명이 공개되어 검증 중이다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md)

### L, NL, UL, SL, RL, BPL (Logspace Classes)

모두 로그공간으로 푸는 문제의 모임이고, 기계가 다음 할 일을 고르는 방식만 다르다. L은 결정적, NL은 비결정적이며 SL은 갔던 길을 거꾸로도 갈 수 있는 대칭적인 비결정적 기계다. RL과 BPL은 난수를 쓰며, 틀릴 확률이 RL은 답이 "예"일 때만 있고 BPL은 양쪽에 다 있다. UL은 비결정적이지만 답으로 가는 갈래가 많아야 하나다. $L = SL$은 증명되었고 $L = NL$인지는 모른다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [26장](updates/26_nondeterminism.md), [62장](updates/62_parallel_computing.md)

### L/poly (Logspace with Polynomial Advice)

로그공간 기계에 입력 길이마다 미리 만든 도움말을 하나씩 주었을 때 풀리는 문제의 모임이다. 길이가 같은 입력은 모두 같은 도움말을 쓴다. 도움말의 길이는 입력 길이의 다항식을 넘지 않아야 한다.

나오는 곳: [26장](updates/26_nondeterminism.md)

### MIP*=RE

양자 얽힘을 나눠 가진 두 사람에게 따로 질문해 확인할 수 있는 문제의 범위를 밝힌 정리다. 그 범위에는 정지 문제까지 들어간다. 이런 게임에서 이길 확률이 얼마나 되는지 어림하는 알고리즘도 없다는 뜻이 된다.

나오는 곳: [59장](updates/59_halting_problem.md)

### NC (Nick's Class)

프로세서를 많이 쓰면 아주 빨리 끝나는 문제의 모임이다. 프로세서 수는 입력 크기의 다항식 이내, 시간은 로그의 다항식 이내여야 한다. 행렬 곱셈이 여기에 든다. P에 드는 문제가 모두 NC에도 드는지는 모른다.

나오는 곳: [62장](updates/62_parallel_computing.md)

### NEXP와 ACC0

NEXP는 답을 받았을 때 맞는지 지수 시간 안에 확인할 수 있는 문제의 모임이다. ACC0는 깊이가 정해진 작은 회로로 풀리는 문제의 모임이고, 이 회로에는 "1의 개수가 3의 배수인가" 같은 것을 세는 부품도 쓴다. 2011년에 NEXP의 어떤 문제는 이런 회로로 풀 수 없다는 것이 증명되었다.

나오는 곳: [41장](updates/41_np_completeness.md)

### NP (Nondeterministic Polynomial Time)

답이 "예"일 때 그 근거를 받으면 맞는지 다항 시간에 확인할 수 있는 문제의 모임이다. 다 채운 스도쿠는 규칙에 맞는지 금방 확인하지만 직접 채우기는 어려운 것과 비슷하다. 이름은 비결정적 기계로 다항 시간에 풀린다는 뜻이며 "다항 시간이 아니다"의 준말이 아니다. P의 문제도 모두 NP에 든다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [41장](updates/41_np_completeness.md), [54장](updates/54_np_complete_problems.md)

### NP-난해 (NP-Hard)

적어도 NP의 모든 문제만큼 어렵다는 뜻이다. NP-완전과 달리 그 문제 자체가 NP에 들지 않아도 된다. 가장 짧은 경로를 구하는 외판원 문제가 그 예다. P와 NP가 다르다면 NP-난해 문제를 다항 시간에 정확히 푸는 방법은 없다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [54장](updates/54_np_complete_problems.md)

### NP-완전 (NP-Complete)

NP에 들면서 NP의 다른 모든 문제만큼 어려운 문제다. NP의 어떤 문제든 다항 시간에 이 문제로 바꿀 수 있다. 그래서 NP-완전 문제 하나라도 다항 시간에 풀면 NP의 모든 문제가 다항 시간에 풀린다. SAT와 부분집합 합 문제가 그 예다.

나오는 곳: [30장](updates/30_partition_problem.md), [33장](updates/33_analog_computation.md), [36장](updates/36_neural_networks_that_learn.md), [41장](updates/41_np_completeness.md), [54장](updates/54_np_complete_problems.md)

### O 표기 (Big-O Notation)

입력이 커질 때 걸리는 시간이나 공간이 얼마나 빨리 늘어나는지 적는 방법이다. $O(n^2)$은 입력 크기 $n$이 충분히 크면 시간이 $n^2$의 일정한 배수를 넘지 않는다는 뜻이다. 시간이 실제로 $n^2$에 비례하면 입력이 두 배일 때 시간은 네 배가 된다. 몇 배인지 나타내는 상수는 빼고 적으므로 실제로 몇 초가 걸리는지는 알 수 없다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [25장](updates/25_fast_multiplication.md), [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md), [43장](updates/43_storage_by_hashing.md)

### Õ와 O* (Soft-O, O-star)

O 표기에서 덜 중요한 부분까지 빼고 적는 방법이다. $\tilde{O}$는 로그가 붙은 부분을 생략해서 $n \log n$도 $\tilde{O}(n)$이라고 적는다. $O^*$는 $n^2$이나 $n^3$ 같은 다항식 부분까지 생략하며 지수 시간을 비교할 때 쓴다.

나오는 곳: [30장](updates/30_partition_problem.md), [37장](updates/37_public_key_cryptography.md), [50장](updates/50_detecting_primes.md), [54장](updates/54_np_complete_problems.md), [57장](updates/57_linear_programming.md)

### P (Polynomial Time)

다항 시간에 풀 수 있는 문제의 모임이다. 정확히는 답이 "예"나 "아니요"인 문제를 다룬다. 두 지점 사이에 길이 있는지 묻는 문제나 어떤 수가 소수인지 묻는 문제가 P에 든다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [33장](updates/33_analog_computation.md), [41장](updates/41_np_completeness.md)

### P = NP 문제 (P versus NP Problem)

답을 빨리 확인할 수 있는 문제라면 답을 찾는 것도 빨리 할 수 있는지 묻는 문제다. 여기서 "빨리"는 다항 시간을 말한다. 많은 연구자가 둘이 다르다고 짐작하지만 아직 증명되지 않았다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [34장](updates/34_satisfiability.md), [41장](updates/41_np_completeness.md)

### PSPACE

입력 크기의 다항식만큼의 메모리로 풀 수 있는 문제의 모임이다. 시간은 얼마가 걸려도 된다. P에 드는 문제는 모두 PSPACE에도 들지만 둘이 정말 다른지는 증명되지 않았다.

나오는 곳: [41장](updates/41_np_completeness.md)

### QMA (Quantum Merlin Arthur)

NP의 양자판이다. NP에서는 답이 맞다는 근거를 글자열로 받아 확인하지만, QMA에서는 근거를 양자 상태로 받아 양자 컴퓨터로 확인한다. 확인할 때 작은 확률로 틀리는 것을 허용한다.

나오는 곳: [26장](updates/26_nondeterminism.md)

### SAT (Boolean Satisfiability Problem)

참과 거짓만 갖는 변수로 된 논리식을 참으로 만드는 값이 있는지 묻는 문제다. "$x$ 또는 $y$"이면서 "$x$가 아님"이라는 식은 $x$를 거짓, $y$를 참으로 두면 풀린다. 충족 가능성 문제라고도 하며 NP-완전임이 처음 밝혀진 문제다. 변수가 $n$개면 따져 볼 경우가 $2^n$가지다.

나오는 곳: [34장](updates/34_satisfiability.md), [41장](updates/41_np_completeness.md), [64장](updates/64_logic_programming.md)

### SETH (Strong Exponential Time Hypothesis)

ETH보다 더 강한 가정으로, 강한 지수 시간 가설이라고 한다. 절의 길이를 충분히 길게 허용하면 SAT을 푸는 데 드는 시간이 $2^n$에 얼마든지 가까워진다는 내용이다. "SETH가 참이면 이보다 빨라질 수 없다"는 꼴의 하한을 증명할 때 전제로 쓴다.

나오는 곳: [30장](updates/30_partition_problem.md)

### VP와 VNP

P와 NP의 관계를 식 계산으로 옮긴 것이다. VP는 덧셈과 곱셈을 많이 하지 않고도 계산되는 다항식의 모임이다. VNP는 그런 식의 값을 아주 많은 경우에 걸쳐 더해 얻는 다항식까지 담는다.

나오는 곳: [41장](updates/41_np_completeness.md)

### ε과 o(1) (Epsilon, Little-o)

둘 다 아주 작은 양을 나타내는 기호다. $\varepsilon$은 0보다 큰 작은 수이고, "$1+\varepsilon$배"는 1배보다 조금 큰 배수를 말한다. $o(1)$은 입력이 커질수록 0에 가까워지는 양이라서 $n^{1+o(1)}$은 $n$에 거의 비례한다는 뜻이다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [22장](updates/22_minimum_spanning_trees.md), [25장](updates/25_fast_multiplication.md), [30장](updates/30_partition_problem.md), [32장](updates/32_fast_fourier_transform.md), [37장](updates/37_public_key_cryptography.md), [54장](updates/54_np_complete_problems.md)

### λ-계산법 (lambda calculus)

함수를 만들고 값을 끼워 넣는 두 가지 일만으로 모든 계산을 나타내는 표기법이다. $\lambda x.\,x+1$은 받은 값에 1을 더하는 함수다. 알론조 처치가 1930년대에 만들었고 튜링 기계와 계산 능력이 같다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### Ω 표기 (Big-Omega Notation)

"적어도 이만큼은 든다"를 적는 방법이다. O 표기가 위쪽 한계라면 Ω는 아래쪽 한계다. 시간이 $\Omega(n^2)$이면 $n$이 충분히 클 때 $n^2$의 일정한 배수보다 빨리 끝날 수 없다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [32장](updates/32_fast_fourier_transform.md), [34장](updates/34_satisfiability.md), [57장](updates/57_linear_programming.md)

## 논리와 증명

### 4색 정리 (Four Color Theorem)

평면 지도는 네 가지 색만 있으면 이웃한 나라끼리 색이 겹치지 않게 칠할 수 있다는 정리다. 한 나라의 땅은 모두 이어져 있어야 하고, 한 점에서만 만나는 나라는 이웃으로 치지 않는다. 1976년에 많은 경우를 컴퓨터로 확인해 증명했다.

나오는 곳: [9장](updates/09_mathematical_research.md), [58장](updates/58_predicate_calculus.md)

### 건전성과 일관성 (Soundness, Consistency)

건전한 공리계에서는 참인 명제만 증명된다. 일관된 공리계에서는 어떤 명제와 그 반대가 함께 증명되는 일, 곧 모순이 없다. 모순이 하나라도 있으면 보통의 논리에서는 아무 명제나 증명되어 버려 쓸모가 없다.

나오는 곳: [5장](updates/05_godels_theorem.md), [59장](updates/59_halting_problem.md)

### 골드바흐 추측 (Goldbach's Conjecture)

2보다 큰 모든 짝수는 두 소수의 합이라는 추측이다. 10은 3+7이고 28은 5+23이다. 아직 증명되지 않았다. 5보다 큰 홀수를 세 소수의 합으로 나타내는 약한 추측은 2013년에 증명이 공개되었다.

나오는 곳: [5장](updates/05_godels_theorem.md), [39장](updates/39_noncomputable_functions.md)

### 공리계 (Axiomatic System)

증명 없이 받아들이기로 한 출발점(공리)과 거기서 결론을 끌어내는 규칙을 모은 것이다. "모든 자연수에는 바로 다음 수가 있다"가 자연수의 공리 가운데 하나다. 무엇을 증명할 수 있는지는 어떤 공리계를 쓰느냐에 따라 달라진다.

나오는 곳: [5장](updates/05_godels_theorem.md), [39장](updates/39_noncomputable_functions.md), [59장](updates/59_halting_problem.md), [66장](updates/66_churchs_thesis.md)

### 괴델 수 매기기 (Gödel Numbering)

논리식과 증명마다 서로 다른 자연수를 하나씩 붙이는 방법이다. 글자를 숫자 부호로 바꿔 저장하는 컴퓨터와 비슷하다. 이렇게 하면 수에 관한 식이 "이 식은 증명할 수 있다" 같은 말까지 담게 된다.

나오는 곳: [5장](updates/05_godels_theorem.md)

### 논리 프로그래밍과 Prolog (logic programming)

푸는 순서를 적는 대신 사실과 규칙을 적어 두고 컴퓨터가 답을 찾게 하는 방식이다. "부모의 부모는 조부모다"라는 규칙과 가족 관계를 넣으면 할머니가 누구인지 물을 수 있다. Prolog는 이런 방식의 대표 언어다.

나오는 곳: [64장](updates/64_logic_programming.md)

### 단언 (Assertion)

프로그램의 어느 지점에서 반드시 참이어야 하는 조건이다. 나눗셈 바로 앞에 붙이는 "나누는 수는 0이 아니다"가 그 예다. 모든 지점의 단언이 참임을 차례로 증명하면 프로그램의 결과가 맞다는 결론에 이른다.

나오는 곳: [10장](updates/10_program_correctness.md)

### 단일화 (unification)

두 식이 같아지도록 빈자리에 값을 채우는 일이다. "부모($x$, 민수)"와 "부모(영희, 민수)"는 $x$에 영희를 넣으면 같아진다. Prolog가 규칙과 물음을 맞춰 볼 때 쓴다.

나오는 곳: [64장](updates/64_logic_programming.md)

### 대각선 논법 (Diagonal Argument)

목록의 모든 항목과 적어도 한 군데씩 다른 것을 만들어, 목록에 빠진 것이 있음을 보이는 증명법이다. 첫째 수와는 첫째 자리가, 둘째 수와는 둘째 자리가 다른 식으로 새 수를 만든다. 고친 자리가 표의 대각선에 놓여서 이런 이름이 붙었다.

나오는 곳: [5장](updates/05_godels_theorem.md)

### 도출법 (resolution)

두 절에서 서로 반대되는 부분을 지우고 나머지를 이어 새 절을 얻는 규칙이다. "비가 온다"와 "비가 오지 않거나 길이 젖는다"에서 "길이 젖는다"가 나온다. 증명할 말의 반대를 넣고 이 일을 되풀이해 모순이 나오면 증명이 끝난다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 되짚기 (backtracking)

하나씩 골라 나아가다가 막히면 마지막 갈림길로 돌아가 다른 쪽을 고르는 방법이다. 미로를 찾는 방식과 같다. 갈림길이 많으면 시간이 아주 오래 걸릴 수 있다.

나오는 곳: [64장](updates/64_logic_programming.md)

### 명세 (Specification)

프로그램이 무엇을 해야 하는지 정확히 적은 것이다. 정렬 프로그램이라면 "결과는 작은 수부터 놓이고 원래 있던 수가 그대로 들어 있다"가 명세다. 뒷부분을 빠뜨리면 빈 목록만 내놓는 프로그램도 합격한다. 검증은 프로그램이 명세에 맞는지만 따지므로 명세가 틀리면 소용이 없다.

나오는 곳: [10장](updates/10_program_correctness.md), [46장](updates/46_self_replicating_computers.md)

### 반례 (Counterexample)

어떤 주장이 틀렸음을 보여 주는 예다. "모든 소수는 홀수다"라는 말은 2라는 반례 하나로 틀린 것이 된다. 반대로 반례를 아무리 찾아도 없었다는 것만으로는 증명이 되지 않는다.

나오는 곳: [5장](updates/05_godels_theorem.md), [39장](updates/39_noncomputable_functions.md), [57장](updates/57_linear_programming.md), [66장](updates/66_churchs_thesis.md)

### 불 대수와 로빈스 대수 (Boolean algebra, Robbins algebra)

불 대수는 참과 거짓을 "그리고", "또는", "아니다"로 계산하는 규칙이다. 로빈스 대수는 이것보다 적은 규칙만 적어 놓은 것이다. 둘이 사실은 같다는 것을 1996년에 컴퓨터가 증명했다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 불완전성 정리 (Incompleteness Theorems)

쿠르트 괴델이 1931년에 발표한 두 정리다. 첫째는 자연수의 덧셈과 곱셈을 다룰 만큼 강하고 모순이 없는 공리계에는 증명도 반증도 할 수 없는 명제가 있다는 것이다. 둘째는 그런 공리계가 자기에게 모순이 없다는 사실을 스스로 증명하지 못한다는 것이다. 공리를 기계적으로 가려낼 수 있어야 한다는 조건이 붙는다.

나오는 곳: [5장](updates/05_godels_theorem.md)

### 술어 논리 (Predicate Logic)

"모든"과 "어떤"을 기호로 적을 수 있는 논리다. $\forall x$는 "모든 $x$에 대해", $\exists x$는 "어떤 $x$가 있어서"로 읽는다. 27장의 술어는 조금 다른 뜻으로, 그림의 일부를 보고 0이나 1을 내는 함수를 가리킨다.

나오는 곳: [5장](updates/05_godels_theorem.md), [27장](updates/27_perceptrons.md), [58장](updates/58_predicate_calculus.md)

### 응답 집합 프로그래밍 (Answer Set Programming, ASP)

답이 지켜야 할 조건만 적으면 조건에 맞는 답을 통째로 찾아 주는 논리 프로그래밍 방식이다. 시간표 짜기처럼 조건이 얽힌 문제에 알맞다. clingo가 널리 쓰이는 프로그램이다.

나오는 곳: [34장](updates/34_satisfiability.md), [64장](updates/64_logic_programming.md)

### 자동 증명기 (automated theorem prover)

사람의 도움 없이 증명을 스스로 찾는 프로그램이다. EQP와 Vampire가 여기에 든다. 사람이 쓴 증명을 검사하는 증명 보조기와는 하는 일이 다르다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 전문가 시스템 (expert system)

전문가의 지식을 "이러하면 저러하다"는 규칙으로 적어 두고 판단을 돕게 한 프로그램이다. 감염 진단과 기계 수리에 쓰였다. 데이터로 배우는 신경망과 달리 규칙을 사람이 적는다.

나오는 곳: [64장](updates/64_logic_programming.md)

### 제5세대 컴퓨터 (Fifth Generation Computer)

일본이 1982년부터 추진한 병렬 컴퓨터 사업이다. 논리 프로그래밍으로 추론하는 컴퓨터를 만들려고 했다. 연구 성과는 남겼지만 널리 팔리는 제품은 나오지 않았다.

나오는 곳: [58장](updates/58_predicate_calculus.md), [64장](updates/64_logic_programming.md)

### 증명 보조기 (Proof Assistant)

증명의 모든 단계가 규칙에 맞는지 검사하는 프로그램이다. 사람이나 AI가 증명을 컴퓨터 언어로 적으면 빠진 단계나 틀린 단계를 찾아낸다. 증명이 맞는지는 확인해 주지만, 적은 명제가 원래 말하려던 뜻과 같은지는 사람이 읽고 확인해야 한다.

나오는 곳: [5장](updates/05_godels_theorem.md), [9장](updates/09_mathematical_research.md), [10장](updates/10_program_correctness.md), [51장](updates/51_universal_turing_machines.md), [58장](updates/58_predicate_calculus.md)

### 진리표 (truth table)

입력의 참과 거짓을 모두 늘어놓고 그때마다 결과를 적은 표다. 입력이 둘이면 네 줄, 셋이면 여덟 줄이 된다.

나오는 곳: [27장](updates/27_perceptrons.md), [정오표](errata.md)

### 최소 완전 기저 (minimal complete basis)

모든 논리 함수를 만들어 낼 수 있는 연산의 모음 가운데 하나라도 빼면 그럴 수 없게 되는 것이다. "그리고"와 "아니다" 두 개면 모든 논리 함수를 만들 수 있다. NAND는 혼자서도 된다.

나오는 곳: [정오표](errata.md)

### 추측 (Conjecture)

참이라고 여길 까닭은 있지만 아직 증명되지 않은 명제다. 수많은 예에서 맞았더라도 증명이 없으면 추측으로 남는다. 증명되면 정리라고 부른다.

나오는 곳: [5장](updates/05_godels_theorem.md), [9장](updates/09_mathematical_research.md), [39장](updates/39_noncomputable_functions.md), [43장](updates/43_storage_by_hashing.md), [54장](updates/54_np_complete_problems.md)

### 케플러 추측 (Kepler conjecture)

크기가 같은 공을 가장 빽빽하게 쌓는 방법은 과일 가게처럼 쌓는 것이라는 주장이다. 이때 공이 공간의 약 74%를 채운다. 400년 가까이 추측이었고 지금은 증명되었다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 형식 증명 (formal proof)

컴퓨터가 한 단계씩 검사할 수 있도록 빈틈없이 적은 증명이다. "분명하다"며 건너뛰는 곳이 없어야 한다. 기계는 증명이 적힌 명제와 맞는지만 본다. 명제를 뜻대로 옮겨 적었는지는 사람이 따로 확인해야 한다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 형식화 (Formalization)

사람의 말로 쓴 수학이나 프로그램 설명을 기계가 검사할 수 있는 엄밀한 언어로 옮기는 일이다. 논문에서 "분명히"라고 넘어간 대목도 빠짐없이 채워야 한다. 그래서 원래 증명보다 훨씬 길어지기 쉽다.

나오는 곳: [5장](updates/05_godels_theorem.md)

### Coq(Rocq)와 Isabelle/HOL (Coq, Rocq, Isabelle/HOL)

Lean보다 먼저 나온 증명 보조기다. Coq는 4색 정리의 증명과 C 컴파일러를 검증하는 데 쓰였고 2025년에 Rocq로 이름을 바꾸었다. Isabelle/HOL은 운영체제 커널 seL4를 검증하는 데 쓰였다.

나오는 곳: [5장](updates/05_godels_theorem.md), [10장](updates/10_program_correctness.md), [39장](updates/39_noncomputable_functions.md), [51장](updates/51_universal_turing_machines.md), [58장](updates/58_predicate_calculus.md)

### Datalog

Prolog를 간단하게 줄인 언어다. 적은 사실과 규칙에서 끌어낼 수 있는 사실을 모두 구한다. 기본형은 계산이 언제나 끝나므로 프로그램 분석에 쓰기 좋다.

나오는 곳: [64장](updates/64_logic_programming.md)

### Lean (Lean Theorem Prover)

요즘 수학 증명을 검사할 때 널리 쓰는 증명 보조기이자 프로그래밍 언어다. Mathlib은 여러 사람이 Lean으로 쌓아 온 큰 수학 자료집이다. "Lean 증명이 있다"는 말은 Lean에 적은 명제까지는 기계가 확인했다는 뜻이다. 논문의 주장 전체가 확인되었다는 뜻은 아닐 수 있다. 2026년에는 Lean의 검사 프로그램에서도 버그가 나와 고쳤다. 그래서 중요한 증명은 따로 만든 검사기로 한 번 더 확인하기도 한다. cslib-frontier는 컴퓨터 과학의 증명을 Lean으로 모으는 공개 라이브러리다.

나오는 곳: [5장](updates/05_godels_theorem.md), [10장](updates/10_program_correctness.md), [22장](updates/22_minimum_spanning_trees.md), [25장](updates/25_fast_multiplication.md), [32장](updates/32_fast_fourier_transform.md), [39장](updates/39_noncomputable_functions.md), [57장](updates/57_linear_programming.md), [58장](updates/58_predicate_calculus.md)

### SMT 솔버 (SMT Solver)

수나 배열이 섞인 조건을 주면 모두 만족하는 값이 있는지 자동으로 따지는 프로그램이다. "$x > 3$이면서 $x + y = 5$이고 $y > 2$"를 주면 그런 정수는 없다고 답한다. SAT이 참과 거짓만 다루는 데 비해 SMT는 수식까지 다룬다. Z3가 널리 알려져 있다.

나오는 곳: [10장](updates/10_program_correctness.md), [58장](updates/58_predicate_calculus.md)

### ZFC (Zermelo–Fraenkel Set Theory with Choice)

오늘날 수학 대부분의 바탕으로 쓰는 표준 공리계다. 수와 도형 같은 수학의 대상을 모두 집합으로 나타낸다. 이름은 체르멜로와 프렝켈, 그리고 선택 공리(Choice)에서 왔고 선택 공리를 빼면 ZF다. 튜링 기계 가운데는 영원히 도는데도 ZFC로는 그 사실을 증명할 수 없는 것이 있다.

나오는 곳: [5장](updates/05_godels_theorem.md), [39장](updates/39_noncomputable_functions.md), [59장](updates/59_halting_problem.md)

## 수와 암호

### 공개키 암호 (public-key cryptography)

잠그는 열쇠와 여는 열쇠가 다른 암호다. 잠그는 열쇠는 누구에게나 알려도 되므로 미리 만나 비밀을 나눌 필요가 없다. RSA가 대표적이다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

### 국소 연결성과 MLC 추측 (Local Connectivity, MLC)

도형의 어느 점을 아무리 확대해도 그 근처가 잘게 끊기지 않고 이어져 있는 성질이 국소 연결성이다. 빗살이 한쪽으로 끝없이 촘촘해지는 빗은 전체가 이어져 있어도, 빗살이 몰리는 곳을 확대하면 떨어진 선들만 보인다. MLC는 만델브로트 집합이 국소적으로 연결되어 있다는 추측이다.

나오는 곳: [9장](updates/09_mathematical_research.md)

### 나머지 연산 (mod)

나눗셈의 나머지를 구하는 계산이다. $17 \bmod 5$는 2다. 시계가 12시 다음에 1시로 돌아가는 것도 같은 계산이다.

나오는 곳: [8장](updates/08_random_numbers.md), [37장](updates/37_public_key_cryptography.md), [43장](updates/43_storage_by_hashing.md)

### 난수와 의사난수 (Random and Pseudorandom Numbers)

난수는 다음에 무엇이 나올지 예측할 수 없는 수이고, 의사난수는 계산으로 만들었지만 난수처럼 보이는 수다. 의사난수는 시작값(씨앗)이 같으면 언제나 똑같은 순서로 나온다. 게임이나 모의실험에는 이것으로 충분할 때가 많지만 암호에는 예측하기 어렵게 만든 전용 생성기를 써야 한다.

나오는 곳: [8장](updates/08_random_numbers.md), [22장](updates/22_minimum_spanning_trees.md), [35장](updates/35_sequential_sorting.md), [41장](updates/41_np_completeness.md), [61장](updates/61_searching_strings.md)

### 동형암호 (homomorphic encryption)

자료를 암호화한 채로 계산하는 기술이다. 암호를 풀면 원래 자료로 계산한 것과 같은 결과가 나온다. 자료를 보여 주지 않고 남의 컴퓨터에 계산을 맡길 수 있지만 보통 계산보다 훨씬 느리다.

나오는 곳: [42장](updates/42_number_systems.md)

### 리만 가설 (Riemann Hypothesis)

소수가 얼마나 고르게 퍼져 있는지를 말해 주는 1859년의 가설이다. 리만 제타 함수의 값이 0이 되는 곳은 이미 아는 단순한 자리(음의 짝수)를 빼면 모두 한 직선 위에 있다는 내용이다. 참이면 어떤 수까지 소수가 몇 개인지 어림한 값의 오차가 아주 작다는 결론이 나온다. 2026년 11월에 Lean 증명이 공개되었고 사람의 검토가 진행 중이다.

나오는 곳: [5장](updates/05_godels_theorem.md), [39장](updates/39_noncomputable_functions.md), [50장](updates/50_detecting_primes.md), [58장](updates/58_predicate_calculus.md)

### 만델브로트 집합 (Mandelbrot Set)

0에서 시작해 "제곱하고 $c$를 더하기"를 되풀이해도 값이 끝없이 커지지 않는 복소수 $c$를 모은 것이다. $c = 1$이면 0, 1, 2, 5, 26으로 커지므로 들지 않는다. $c = -1$이면 0과 -1을 오가므로 든다. 이런 점을 칠하면 가장자리가 끝없이 복잡한 그림이 나온다.

나오는 곳: [9장](updates/09_mathematical_research.md)

### 메르센 소수 (Mersenne prime)

2를 여러 번 곱하고 1을 뺀 꼴의 소수다. $2^3-1=7$이 그 예다. 이런 꼴은 빨리 시험하는 방법이 따로 있어 아주 큰 소수의 기록은 대개 여기서 나온다.

나오는 곳: [50장](updates/50_detecting_primes.md)

### 버치-스위너턴다이어 추측 (Birch and Swinnerton-Dyer conjecture)

타원곡선에 유리수 점이 얼마나 많은지를 그 곡선에서 만든 함수 하나로 알 수 있다는 추측이다. 리만 가설, P와 NP 문제와 함께 상금이 걸린 밀레니엄 문제다.

나오는 곳: [58장](updates/58_predicate_calculus.md)

### 벨 부등식 (Bell Inequality)

두 입자를 멀리 떼어 놓고 잰 결과가 얼마나 서로 맞아떨어질 수 있는지 정한 한계다. 결과가 미리 정해져 있고 서로 빛보다 빨리 신호를 주고받지 못한다면 이 한계를 넘지 못한다. 양자 입자는 실험에서 이 한계를 넘는다. 측정 방향을 자유롭게 골랐다고 보면 결과가 미리 정해져 있지 않았다는 뜻이라서 난수를 보증하는 데 쓴다.

나오는 곳: [8장](updates/08_random_numbers.md)

### 복소수 (Complex Number)

제곱하면 -1이 되는 수 $i$를 써서 $3 + 2i$처럼 나타내는 수다. 앞의 수를 가로, 뒤의 수를 세로로 잡으면 평면 위의 점 하나가 된다. 만델브로트 집합 그림의 점 하나하나가 복소수다.

나오는 곳: [9장](updates/09_mathematical_research.md), [16장](updates/16_genetic_algorithms.md), [25장](updates/25_fast_multiplication.md)

### 선형 합동법 (Linear Congruential Generator, LCG)

앞의 수에 일정한 수를 곱하고 더한 뒤 나눈 나머지를 다음 수로 쓰는 의사난수 생성법이다. "5를 곱하고 3을 더해 16으로 나눈 나머지"라는 규칙이면 1 다음은 8이고 그다음은 11이다. 빠르고 간단하지만 규칙이 단순해서 다음 수를 알아맞히기 쉽다.

나오는 곳: [8장](updates/08_random_numbers.md)

### 소수와 소인수분해 (Prime, Integer Factorization)

소수는 1과 자기 자신으로만 나누어떨어지는 1보다 큰 정수다. 2, 3, 5, 7이 소수다. 6처럼 더 작은 수의 곱이 되는 수는 합성수라고 한다. 어떤 수를 소수의 곱으로 나타내는 일이 소인수분해이고, 12는 2×2×3이다. 소수인지 알아내는 일은 빠르지만 큰 수를 소인수로 쪼개는 빠른 방법은 보통의 컴퓨터에서는 알려지지 않았다.

나오는 곳: [5장](updates/05_godels_theorem.md), [25장](updates/25_fast_multiplication.md), [32장](updates/32_fast_fourier_transform.md), [33장](updates/33_analog_computation.md), [37장](updates/37_public_key_cryptography.md), [50장](updates/50_detecting_primes.md), [66장](updates/66_churchs_thesis.md)

### 쇼어의 알고리즘 (Shor's algorithm)

양자 컴퓨터로 소인수분해와 이산 로그를 다항 시간에 푸는 방법이다. 거듭제곱의 나머지가 되풀이되는 주기를 찾아 소인수를 알아낸다. 큰 RSA를 깨려면 오류를 바로잡는 큰 양자 컴퓨터가 있어야 한다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [66장](updates/66_churchs_thesis.md)

### 수체 체 (number field sieve)

큰 수를 소인수분해할 때 지금까지 알려진 가장 빠른 보통 컴퓨터용 방법이다. 분해에 쓸모 있는 관계식을 체로 거르듯 많이 모아 합친다. CADO-NFS는 이 방법을 구현한 프로그램이다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

### 쌍곡성 추측 (Density of Hyperbolicity)

만델브로트 집합의 안쪽, 곧 경계가 아닌 곳에 있는 점이라면 되풀이한 계산이 결국 몇 개의 값을 도는 순환에 가까워진다는 추측이다. $c = -1$에서 0과 -1을 오가는 것이 그런 순환이다. MLC 추측이 참이면 이 추측도 참이다.

나오는 곳: [9장](updates/09_mathematical_research.md)

### 이산 로그 (discrete logarithm)

어떤 수를 몇 번 거듭제곱해야 주어진 나머지가 나오는지 찾는 문제다. $3^x$을 7로 나눈 나머지가 6이라면 $x$는 3이다. 수가 커지면 거듭제곱은 쉬워도 거꾸로 찾기는 어려워 암호에 쓴다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [66장](updates/66_churchs_thesis.md)

### 일반화 리만 가설 (Generalized Riemann Hypothesis)

리만 가설을 디리클레 L-함수라는 비슷한 함수들까지 넓힌 가설이다. 10으로 나눈 나머지가 3인 소수처럼 특정한 꼴의 소수가 얼마나 고르게 나오는지 말해 준다. 이 가설이 참이라고 가정하고 소수 판별법의 속도를 증명한 결과가 여럿 있다.

나오는 곳: [5장](updates/05_godels_theorem.md), [50장](updates/50_detecting_primes.md)

### 일방향 함수 (One-Way Function)

계산하기는 쉽지만 결과만 보고 원래 값을 찾기는 어려운 함수다. 큰 소수 두 개를 곱하기는 쉬워도 곱한 값에서 두 소수를 찾기는 어려운 것이 후보로 꼽힌다. 암호 대부분이 이런 함수가 있다는 가정에 기댄다. 정말 있는지는 아직 증명되지 않았고, 있다면 P와 NP는 다르다.

나오는 곳: [8장](updates/08_random_numbers.md), [41장](updates/41_np_completeness.md)

### 전자서명과 키 교환 (digital signature, key exchange)

전자서명은 문서를 보낸 사람이 맞고 내용이 바뀌지 않았음을 확인하는 방법이다. 키 교환은 남이 엿듣는 통신로에서 둘만 아는 열쇠를 정하는 방법이다. 둘 다 공개키 암호의 쓰임새다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

### 주기 (Period)

되풀이되는 수열이 처음으로 돌아오기까지의 길이다. 1, 4, 2, 1, 4, 2라면 주기는 3이다. 의사난수는 언젠가 되풀이되므로 주기가 길어야 하지만, 길다고 해서 꼭 좋은 난수인 것은 아니다.

나오는 곳: [8장](updates/08_random_numbers.md), [27장](updates/27_perceptrons.md), [44장](updates/44_cellular_automata.md), [51장](updates/51_universal_turing_machines.md)

### 줄리아 집합 (Julia Set)

만델브로트 집합과 같은 계산에서 $c$를 하나로 정해 두고 시작값을 바꿔 가며 얻는 도형이다. 값이 끝없이 커지는 시작값과 그렇지 않은 시작값의 경계를 모은다. $c$마다 모양이 다르다.

나오는 곳: [9장](updates/09_mathematical_research.md)

### 증인 (witness)

소수 판별에서 시험 삼아 골라 쓰는 수다. 합성수를 시험하면 대부분의 수가 "이것은 소수가 아니다"라고 드러내 준다. 엄밀하게는 이렇게 드러내는 데 성공한 수만 증인이라고 한다.

나오는 곳: [50장](updates/50_detecting_primes.md)

### 체와 유한체 (Field, Finite Field)

체는 더하기, 빼기, 곱하기와 0이 아닌 수로 나누기를 마음껏 할 수 있는 수 체계다. 분수로 나타낼 수 있는 수 전체나 복소수가 체다. 유한체는 수가 몇 개뿐인 체이며, 0과 1만 있고 1+1을 0으로 치는 것이 가장 작다.

나오는 곳: [25장](updates/25_fast_multiplication.md)

### 타원곡선 (elliptic curve)

$y^2=x^3+ax+b$ 꼴의 식을 만족하는 점들의 모임이다. 점끼리 더하는 계산을 정할 수 있어 암호와 소수 증명에 쓴다. 타원곡선 암호는 RSA보다 짧은 열쇠를 쓰지만 큰 양자 컴퓨터가 나오면 역시 깨진다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [50장](updates/50_detecting_primes.md)

### 타원곡선 소수 증명 (ECPP)

큰 수가 소수임을 확실하게 증명하는 방법이다. 타원곡선을 써서 더 작은 수가 소수인지 묻는 문제로 거듭 줄인다. 결과로 남는 증명서를 다른 사람이 훨씬 빨리 확인할 수 있다.

나오는 곳: [50장](updates/50_detecting_primes.md)

### 프랙탈과 하우스도르프 차원 (Fractal, Hausdorff Dimension)

프랙탈은 확대해도 복잡한 모양이 계속 나타나는 도형이다. 하우스도르프 차원은 그런 도형이 공간을 얼마나 빽빽하게 채우는지 재는 수다. 매끈한 선은 1, 면은 2이고 눈송이 모양의 코흐 곡선은 약 1.26이다. 차원이 2라고 해서 꼭 넓이가 있는 것은 아니다.

나오는 곳: [9장](updates/09_mathematical_research.md)

### 행렬 (Matrix)

수를 가로세로로 늘어놓은 표다. $4 \times 4$ 행렬은 수 16개로 되어 있다. 행렬의 곱은 한쪽의 가로줄과 다른 쪽의 세로줄을 짝지어 곱하고 더하는 계산이다. 신경망과 그래픽 계산의 많은 부분이 행렬 곱이다. 행렬의 원소가 되는 보통의 수를 스칼라라고 한다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [25장](updates/25_fast_multiplication.md), [33장](updates/33_analog_computation.md), [57장](updates/57_linear_programming.md), [62장](updates/62_parallel_computing.md)

### 행렬 곱셈 지수 ω (Matrix Multiplication Exponent)

$n \times n$ 행렬 두 개를 곱할 때 $n$이 커지면 연산이 얼마나 빨리 느는지 나타내는 수다. 연산이 대략 $n^\omega$번 든다는 뜻이다. 학교에서 배우는 방법이면 3이고, 결과에 적을 수만 $n^2$개라서 2보다 작을 수는 없다. 상수 배를 무시한 이론값이라 이 수가 작은 방법이 실제로도 빠른 것은 아니다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [54장](updates/54_np_complete_problems.md), [57장](updates/57_linear_programming.md), [62장](updates/62_parallel_computing.md)

### 확률적 소수 판별 (probabilistic primality test)

무작위로 고른 수로 시험해 소수인지 아닌지 가리는 빠른 방법이다. "합성수"라는 답은 언제나 맞다. "소수"라는 답은 틀릴 수 있지만, 라빈의 방법에서는 시험을 되풀이할수록 틀릴 확률이 급히 줄어든다.

나오는 곳: [50장](updates/50_detecting_primes.md)

### AKS 알고리즘 (AKS primality test)

소수인지 아닌지를 언제나 정확하게 다항 시간에 가리는 첫 알고리즘이다. 난수도, 증명되지 않은 가설도 쓰지 않는다. 실제로는 확률적 방법이 훨씬 빨라서 잘 쓰지 않는다.

나오는 곳: [50장](updates/50_detecting_primes.md)

### ML-KEM, ML-DSA, SLH-DSA, HQC

큰 양자 컴퓨터가 나와도 버티도록 만든 암호들이다. ML-KEM과 HQC는 키 교환에, ML-DSA와 SLH-DSA는 전자서명에 쓴다. 소인수분해 대신 다른 어려운 문제에 기댄다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

### RSA

큰 소수 두 개를 곱한 수를 공개 열쇠에 쓰는 암호다. 그 수를 소인수분해하면 암호가 풀리므로 분해가 어렵다는 믿음에 기댄다. RSA-2048은 이 수가 2048비트, 약 617자리라는 뜻이다. RSA-260처럼 자릿수를 붙인 이름도 있다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

## 알고리즘과 자료구조

### 3-채색 (3-coloring)

그래프의 점을 세 가지 색으로 칠하면서 선으로 이어진 두 점의 색을 다르게 할 수 있는지 묻는 문제다. 두 가지 색이면 쉽게 답할 수 있지만 세 가지 색부터는 NP-완전이다.

나오는 곳: [34장](updates/34_satisfiability.md), [41장](updates/41_np_completeness.md)

### 게임 트리와 미니맥스 (Game Tree, Minimax)

게임 트리는 지금 국면에서 둘 수 있는 수와 그 뒤의 수를 가지처럼 모두 펼친 그림이다. 미니맥스는 나는 내게 가장 좋은 수를, 상대는 내게 가장 나쁜 수를 둔다고 보고 다음 수를 고르는 방법이다. 한 수마다 30가지씩 있으면 네 수 앞만 보아도 81만 가지다.

나오는 곳: [6장](updates/06_game_trees.md)

### 게임을 풀었다 (Solved Game)

양쪽이 가장 잘 두었을 때 누가 이기는지, 또는 비기는지를 증명했다는 뜻이다. 프로그램이 사람을 이겼다는 말과는 다르다. 약하게 풀었다(weakly solved)는 말은 첫 국면의 결과와 그 결과를 지키는 방법만 안다는 뜻이고, 나올 수 있는 모든 국면의 답까지 아는 것은 아니다.

나오는 곳: [6장](updates/06_game_trees.md)

### 결정 트리 (decision tree)

"예"와 "아니요"로 갈라지는 물음을 나무처럼 그린 그림이다. 스무고개를 떠올리면 된다. 갈림길을 가장 많이 거치는 길의 길이가 최악의 경우 물어야 하는 횟수다.

나오는 곳: [35장](updates/35_sequential_sorting.md)

### 고속 푸리에 변환 (Fast Fourier Transform, FFT)

이산 푸리에 변환을 빨리 계산하는 방법이다. 곧이곧대로 하면 $n^2$번쯤 드는 연산을 $n \log n$번쯤으로 줄인다. $n$이 100만이면 약 1조 번이 약 2,000만 번이 된다. 결과는 같고 계산 순서만 다르다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [32장](updates/32_fast_fourier_transform.md)

### 공짜 점심 없음 정리 (No Free Lunch Theorem)

가능한 모든 문제를 똑같은 비중으로 놓고 평균을 내면 어떤 탐색 방법도 다른 방법보다 낫지 않다는 정리다. 한쪽 문제에서 잘하면 다른 쪽에서 그만큼 못한다. 실제로 만나는 문제에는 규칙이 있으므로 문제에 맞는 방법을 고르면 이득이 있다.

나오는 곳: [16장](updates/16_genetic_algorithms.md)

### 관계 대수와 조인 (relational algebra, join)

표에서 원하는 표를 만들어 내는 계산이다. 선택은 조건에 맞는 행을, 투영은 필요한 열을 고른다. 조인은 두 표에서 같은 값을 가진 행을 이어 붙인다. 주문표와 고객표를 고객 번호로 합치는 일이 조인이다.

나오는 곳: [65장](updates/65_relational_databases.md)

### 균등 해싱 (uniform hashing)

키마다 칸을 살펴보는 순서가 완전히 무작위라고 가정한 이상적인 모형이다. 실제로 쓰는 방법이 얼마나 좋은지 견줄 때 기준으로 삼는다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 그래프 동형 (graph isomorphism)

두 그래프가 점의 이름만 다르고 이어진 모양은 같은지 묻는 문제다. 다항 시간에 풀리는지도, NP-완전인지도 알려지지 않은 드문 문제다.

나오는 곳: [54장](updates/54_np_complete_problems.md)

### 그래프, 정점, 간선 (Graph, Vertex, Edge)

그래프는 점과 그 점을 잇는 선으로 이루어진 그림이다. 점을 정점, 선을 간선이라고 한다. 지하철 노선도에서 역이 정점이고 역 사이의 선로가 간선이다. 간선에 방향이 있으면 유향, 없으면 무향 그래프다. 간선마다 붙인 거리나 비용은 가중치라고 한다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [22장](updates/22_minimum_spanning_trees.md), [27장](updates/27_perceptrons.md), [54장](updates/54_np_complete_problems.md), [62장](updates/62_parallel_computing.md), [65장](updates/65_relational_databases.md)

### 근사 알고리즘과 근사 배수 (Approximation Algorithm, Approximation Ratio)

가장 좋은 답 대신 거기에 가까운 답을 빨리 구하고, 얼마나 가까운지도 보장하는 방법이다. 근사 배수는 가장 좋은 답과 견주어 많아야 몇 배까지 나빠지는지를 나타내며 근사비라고도 한다. 가장 짧은 길이 100킬로미터일 때 1.5배 근사라면 길이가 150킬로미터를 넘지 않는 답을 준다. 1에 가까울수록 좋다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [33장](updates/33_analog_computation.md), [54장](updates/54_np_complete_problems.md)

### 기댓값 (expected value)

같은 일을 아주 여러 번 했을 때의 평균값이다. 주사위 눈의 기댓값은 3.5다. 난수를 쓰는 알고리즘의 시간은 흔히 기댓값으로 적는다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 다면체 (polytope)

평평한 면으로 둘러싸인 도형이다. 정육면체는 3차원 다면체다. 선형 계획법의 조건을 모두 지키는 점을 모으면 고차원 다면체 모양의 영역이 되고, 가장 좋은 답은 꼭짓점에서 찾을 수 있다.

나오는 곳: [19장](updates/19_computer_vision.md), [57장](updates/57_linear_programming.md)

### 매칭 (matching)

그래프에서 점이 겹치지 않게 둘씩 짝지은 것이다. 모든 점에 짝이 생기면 완전 매칭, 짝의 수가 가장 많으면 최대 매칭이다. NP-완전 문제와 달리 다항 시간에 풀린다.

나오는 곳: [54장](updates/54_np_complete_problems.md), [62장](updates/62_parallel_computing.md)

### 몬테카를로 트리 탐색 (Monte Carlo Tree Search, MCTS)

게임의 여러 갈래를 시험 삼아 두어 보고, 결과가 좋은 갈래를 더 자주 살피는 방법이다. 처음에는 끝까지 무작위로 두어 이긴 비율을 세는 식이었다. 알파고는 신경망이 유망한 수를 고르고 형세를 매기는 일을 도왔다.

나오는 곳: [6장](updates/06_game_trees.md)

### 문자열 탐색과 Boyer–Moore (string searching)

긴 글에서 찾는 말이 어디 있는지 알아내는 일이다. Boyer–Moore 방법은 찾는 말을 끝 글자부터 견주고, 어긋나면 여러 칸을 한꺼번에 건너뛴다. 그래서 글자를 다 읽지 않고도 찾을 때가 많다.

나오는 곳: [61장](updates/61_searching_strings.md)

### 버로스-휠러 변환 (Burrows–Wheeler transform, BWT)

글자의 순서를 바꿔 비슷한 글자가 한데 모이게 하는 방법이다. 같은 글자가 이어지면 짧게 줄이기 쉽다. 바꾼 글에서 원래 글을 그대로 되살릴 수 있다.

나오는 곳: [52장](updates/52_text_compression.md), [61장](updates/61_searching_strings.md)

### 분할 정복 (Divide and Conquer)

큰 문제를 같은 꼴의 작은 문제로 쪼개 풀고 답을 합치는 방법이다. 카드를 절반씩 나누어 정렬한 뒤 합치는 것이 그 예다. 쪼갠 문제도 다시 쪼갠다. 고속 푸리에 변환과 빠른 곱셈이 이 방법을 쓴다.

나오는 곳: [30장](updates/30_partition_problem.md), [32장](updates/32_fast_fourier_transform.md)

### 비교 기반 알고리즘 (Comparison-Based Algorithm)

수의 크기를 서로 비교하기만 하고 자릿수를 들여다보거나 다른 계산에 쓰지 않는 방법이다. 양팔 저울만 가지고 무게를 가리는 일과 같다. 할 수 있는 일이 정해져 있어서 비교가 적어도 몇 번 필요한지 증명하기가 쉬워진다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [35장](updates/35_sequential_sorting.md)

### 비교 정렬 (comparison sort)

두 값 중 어느 쪽이 큰지만 물어 가며 순서대로 늘어놓는 정렬이다. $n$개를 정렬하려면 최악의 경우 $n \log n$에 비례하는 횟수만큼 비교해야 한다. 숫자의 자릿수를 직접 보는 정렬은 이 제한을 받지 않는다.

나오는 곳: [35장](updates/35_sequential_sorting.md)

### 뻐꾸기 해싱 (cuckoo hashing)

키마다 갈 수 있는 칸을 둘만 두는 해시 방법이다. 두 칸만 보면 되므로 찾는 시간이 늘 짧다. 넣을 칸이 차 있으면 먼저 있던 키를 그 키의 다른 칸으로 밀어낸다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 삼각 부등식 (triangle inequality)

어디를 거쳐 가는 길이 곧장 가는 길보다 짧을 수 없다는 조건이다. 실제 거리는 이 조건을 지킨다. 비행기 표 값은 경유가 더 쌀 때도 있어 지키지 않는다.

나오는 곳: [54장](updates/54_np_complete_problems.md)

### 색인 (index)

빨리 찾으려고 미리 만들어 두는 자료다. 책 뒤의 찾아보기와 같다. 만드는 데 시간과 공간이 들지만 여러 번 찾을 때는 이득이다.

나오는 곳: [61장](updates/61_searching_strings.md)

### 선형 계획법 (linear programming, LP)

조건이 모두 일차식일 때 가장 큰 이익이나 가장 적은 비용을 찾는 방법이다. 밀가루와 설탕의 양이 정해졌을 때 어떤 빵을 몇 개 구울지 정하는 문제가 그렇다. 빵의 수가 소수점으로 나와도 되는 경우를 다룬다.

나오는 곳: [57장](updates/57_linear_programming.md)

### 심플렉스 방법과 피벗 (simplex method, pivot)

다면체의 꼭짓점에서 모서리를 따라 더 나은 꼭짓점으로 옮겨 가며 선형 계획법 문제를 푸는 방법이다. 한 번 옮기는 계산을 피벗이라고 한다. 실제로는 빠르지만 피벗이 지수적으로 많이 필요한 문제도 있다.

나오는 곳: [57장](updates/57_linear_programming.md), [정오표](errata.md)

### 알파-베타 가지치기 (Alpha-Beta Pruning)

결과를 바꿀 수 없는 가지를 건너뛰어 미니맥스를 빠르게 하는 방법이다. 어떤 수에 상대의 좋은 응수가 하나 있어 이미 찾은 수보다 나쁘다면, 나머지 응수는 볼 필요가 없다. 건너뛰어도 고르는 수의 값은 전부 볼 때와 같다.

나오는 곳: [6장](updates/06_game_trees.md)

### 역 아커만 함수 α (Inverse Ackermann Function)

끝없이 커지기는 하지만 너무 느려서 실제로는 상수나 마찬가지인 함수다. 엄청나게 빨리 커지는 아커만 함수를 뒤집은 것이다. 우주의 원자 수만큼 큰 입력을 넣어도 5를 넘지 않는다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md)

### 열 단위 저장 (column store)

표를 가로 행이 아니라 세로 열끼리 모아 저장하는 방식이다. 고객 100만 명의 나이 평균을 낼 때 나이 열만 읽으면 된다. 한 사람의 정보를 통째로 자주 고치는 일에는 잘 맞지 않는다.

나오는 곳: [65장](updates/65_relational_databases.md)

### 염색체, 교차, 개체군 (Chromosome, Crossover, Population)

유전 알고리즘에서 염색체는 답 하나를 비트열이나 숫자열로 적은 것이고, 개체군은 그런 답을 모아 놓은 것이다. 교차는 두 답을 잘라 붙여 새 답을 만드는 일이다. 000111과 110010을 가운데에서 잘라 바꾸면 000010과 110111이 된다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [46장](updates/46_self_replicating_computers.md)

### 위치 평가기와 평가 함수 (Position Evaluator, Evaluation Function)

게임을 끝까지 내다보지 않고 지금 국면이 얼마나 유리한지 점수로 매기는 부분이다. 체스라면 남은 말의 값을 더하는 것이 가장 단순한 예다. 예전에는 사람이 기준을 정했지만 지금은 신경망이 배워서 정하는 프로그램이 많다.

나오는 곳: [6장](updates/06_game_trees.md)

### 유전 알고리즘 (Genetic Algorithm)

생물의 진화를 흉내 내 좋은 답을 찾는 방법이다. 답 여러 개를 만들어 놓고 좋은 것을 골라 섞고 조금씩 바꾸기를 되풀이한다. 꽤 좋은 답을 찾아도 그것이 가장 좋은 답인지는 알려 주지 않는다.

나오는 곳: [16장](updates/16_genetic_algorithms.md)

### 이분 그래프 (bipartite graph)

점을 두 무리로 나누면 선이 언제나 서로 다른 무리의 점을 잇는 그래프다. 사람과 일자리를 두고 할 수 있는 일을 선으로 이은 그림이 그렇다. 사람끼리는 선이 없다.

나오는 곳: [54장](updates/54_np_complete_problems.md), [62장](updates/62_parallel_computing.md)

### 이진 탐색 (Binary Search)

순서대로 놓인 자료의 가운데를 보고 절반씩 버리며 찾는 방법이다. 사전을 반으로 펼쳐 앞쪽인지 뒤쪽인지 정하는 일과 같다. 자료가 100만 개여도 20번쯤이면 찾는다.

나오는 곳: [10장](updates/10_program_correctness.md)

### 이진 트리와 노드 (binary tree, node)

한 점에서 많아야 두 갈래로 뻗어 나가는 나무 모양의 자료 구조다. 노드는 나무를 이루는 점 하나다. 가족 나무처럼 위에서 아래로 그린다.

나오는 곳: [47장](updates/47_storing_images.md), [52장](updates/52_text_compression.md)

### 적재율 (load factor)

해시 테이블이 얼마나 찼는지 나타내는 비율이다. 100칸에 키 90개가 있으면 0.9다. 1에 가까울수록 빈칸을 찾기 어려워진다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 정점 덮개 (Vertex Cover, VC)

그래프의 모든 선이 적어도 한쪽 끝에서 닿도록 점을 고르는 문제다. 복도의 교차점에 경비원을 세워 모든 복도를 지키는 일과 같다. 되도록 적은 점을 고르는 것이 어렵다.

나오는 곳: [41장](updates/41_np_completeness.md), [54장](updates/54_np_complete_problems.md)

### 지수 분포 (exponential distribution)

언제 일어날지 모르는 일을 기다리는 시간을 나타낼 때 쓰는 확률 분포다. 짧은 시간이 흔하고 길어질수록 드물다. 지금까지 얼마나 기다렸는지는 앞으로 기다릴 시간에 영향을 주지 않는다.

나오는 곳: [4장](updates/04_simulation.md)

### 체이닝과 오픈 어드레싱 (chaining, open addressing)

해시 테이블에서 충돌을 처리하는 두 방법이다. 체이닝은 같은 칸에 온 키를 목록으로 이어 둔다. 오픈 어드레싱은 정해진 순서로 다른 칸을 살펴 빈칸에 넣는다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 최대 유량 (maximum flow)

관마다 흐를 수 있는 양이 정해져 있을 때 출발점에서 도착점까지 얼마나 많이 보낼 수 있는지 구하는 문제다. 수도관이나 도로망을 떠올리면 된다. 이분 그래프의 매칭도 이 문제로 바꿔 풀 수 있다.

나오는 곳: [54장](updates/54_np_complete_problems.md)

### 최소 신장 트리 (Minimum Spanning Tree, MST)

그래프의 모든 점을 가장 적은 비용으로 잇는 간선의 묶음이다. 여러 마을을 전선으로 이을 때 전체 길이가 가장 짧은 방법을 찾는 일과 같다. 전선은 마을에서만 갈라진다. 고리가 있으면 한 줄을 빼도 이어져 있으므로 답에는 고리가 없다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md)

### 최적해와 지역 최적 (Optimal Solution, Local Optimum)

최적해는 가능한 답 가운데 가장 좋은 답이다. 지역 최적은 조금씩 바꿔서는 더 나아지지 않지만 멀리 보면 더 좋은 답이 있는 상태다. 안개 낀 산에서 오르막만 따라가다 낮은 봉우리에 멈춘 것과 같다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [22장](updates/22_minimum_spanning_trees.md), [33장](updates/33_analog_computation.md), [54장](updates/54_np_complete_problems.md)

### 충돌 (hash collision)

서로 다른 두 키가 해시 테이블의 같은 칸에 배정되는 일이다. 칸이 100개일 때 나머지로 자리를 정하면 7과 107이 부딪친다. 일부러 충돌을 많이 일으켜 서버를 느리게 만드는 공격도 있다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 쿼드트리와 옥트리 (quadtree, octree)

쿼드트리는 그림을 넷으로 나누고, 복잡한 조각만 다시 넷으로 나누는 나무 구조다. 전부 흰 조각은 하나로 적으면 되므로 공간이 준다. 옥트리는 같은 일을 3차원에서 여덟 조각으로 한다.

나오는 곳: [47장](updates/47_storing_images.md)

### 타원체법과 내부점법 (ellipsoid method, interior-point method)

선형 계획법 문제를 다항 시간에 푸는 두 방법이다. 타원체법은 답이 든 타원체를 점점 줄여 간다. 내부점법은 다면체의 안쪽을 지나 답에 다가간다. 실제로는 내부점법을 많이 쓴다.

나오는 곳: [57장](updates/57_linear_programming.md)

### 탐사 (probe)

오픈 어드레싱에서 칸을 하나 들여다보는 일이다. 탐사 횟수가 적을수록 빠르다. 바로 옆 칸을 차례로 보면 선형 탐사, 키마다 다른 보폭으로 건너뛰면 이중 해싱이다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 탐욕 알고리즘 (Greedy Algorithm)

매번 지금 당장 가장 좋아 보이는 것을 고르고 되돌아가지 않는 방법이다. 최소 신장 트리는 이렇게 해도 가장 좋은 답이 나온다. 많은 문제에서는 그렇지 않다. 동전이 1, 3, 4원짜리일 때 6원을 만들며 큰 것부터 고르면 4+1+1로 세 개지만 3+3이면 두 개다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md)

### 트랜잭션 (transaction)

여러 변경을 모두 하거나 하나도 하지 않게 묶은 것이다. 계좌 이체에서 한쪽 돈만 빠지고 끝나면 안 되므로 출금과 입금을 한 묶음으로 처리한다.

나오는 곳: [65장](updates/65_relational_databases.md)

### 편집 거리 (edit distance)

한 문자열을 다른 문자열로 바꾸려면 글자를 적어도 몇 번 넣거나 빼거나 바꾸어야 하는지 센 값이다. "고양이"와 "고등어"의 편집 거리는 2다. 맞춤법 검사와 유전자 비교에 쓴다.

나오는 곳: [15장](updates/15_time_and_space_complexity.md)

### 푸리에 변환 (Fourier Transform)

소리 같은 신호를 여러 높낮이의 단순한 파동으로 나누어, 어떤 파동이 얼마나 들어 있는지 구하는 계산이다. 화음을 듣고 어떤 음이 섞였는지 알아내는 일과 비슷하다. 이산 푸리에 변환(DFT)은 일정한 간격으로 잰 값 $n$개를 다룬다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [29장](updates/29_cat_scanning.md), [32장](updates/32_fast_fourier_transform.md)

### 해시 함수와 해시 테이블 (hash function, hash table)

해시 함수는 이름이나 번호 같은 키를 받아 자리 번호를 계산하는 함수다. 해시 테이블은 그 번호의 칸에 자료를 넣어 두는 표다. 처음부터 뒤지지 않고 칸으로 바로 가므로 대개 아주 빨리 찾는다.

나오는 곳: [43장](updates/43_storage_by_hashing.md)

### 허쉬 추측 (Hirsch conjecture)

다면체의 두 꼭짓점은 모서리를 몇 개만 지나면 이어진다는 추측이었다. 면이 $n$개인 $d$차원 다면체라면 $n-d$개로 충분하다고 보았다. 2010년에 반례가 나왔다. 다항 허쉬 추측은 필요한 모서리 수가 다항식을 넘지 않는다고만 말하는 느슨한 꼴이다.

나오는 곳: [57장](updates/57_linear_programming.md)

### Concorde와 LKH

둘 다 외판원 문제를 푸는 이름난 프로그램이다. LKH는 아주 짧은 길을 빨리 찾지만 그보다 짧은 길이 없다는 보장은 하지 않는다. Concorde는 더 짧은 길이 없다는 것까지 증명한다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [54장](updates/54_np_complete_problems.md)

### DPLL과 CDCL (DPLL, CDCL)

SAT 풀이기가 답을 찾는 방식이다. DPLL은 변수의 값을 하나씩 정해 보다가 막히면 되돌아간다. CDCL은 막힐 때 까닭을 따져 새 조건으로 적어 두어 같은 실패를 되풀이하지 않는다. 오늘날의 풀이기는 대부분 CDCL을 바탕으로 한다.

나오는 곳: [34장](updates/34_satisfiability.md)

### FM-index

글을 압축한 채로 그 안에서 말을 찾을 수 있게 만든 색인이다. BWT를 바탕으로 한다. 글이 아무리 길어도 찾는 말의 길이에 비례하는 시간에 몇 번 나오는지 센다.

나오는 곳: [61장](updates/61_searching_strings.md)

### log* n (Iterated Logarithm)

어떤 수에 로그를 몇 번 거듭해야 1 이하가 되는지 센 값이다. 밑이 2인 로그로 65,536은 16, 4, 2, 1로 줄어드니 네 번이다. 자릿수가 2만 개에 가까운 $2^{65536}$도 다섯 번이면 된다.

나오는 곳: [25장](updates/25_fast_multiplication.md)

### n-체 문제 (n-body problem)

서로 끌어당기는 물체 여러 개가 어떻게 움직이는지 계산하는 문제다. 물체가 1,000개면 힘을 주고받는 쌍이 약 50만 개다. 쌍마다 따로 계산할 수 있어 병렬 컴퓨터에 알맞다.

나오는 곳: [62장](updates/62_parallel_computing.md)

### NoSQL

표 사이의 관계를 따지는 방식에서 벗어난 데이터베이스를 묶어 부르는 말이다. 키를 주면 값을 돌려주는 단순한 저장소가 흔한 예다. 수많은 서버에 나눠 담기 쉽게 만든 것이 많다.

나오는 곳: [65장](updates/65_relational_databases.md)

### SAT 풀이기 (SAT Solver)

SAT 문제를 자동으로 푸는 프로그램이다. 최악의 경우에는 오래 걸리지만 실제로 만나는 문제는 변수가 아주 많아도 푸는 일이 흔하다. 퍼즐이나 칩 설계, 수학 문제를 논리식으로 바꿔 맡긴다.

나오는 곳: [34장](updates/34_satisfiability.md)

### SQL

표로 된 데이터베이스에 묻고 고치라고 시키는 언어다. "서울에 사는 고객의 이름을 보여라"처럼 원하는 결과를 적으면 찾는 순서는 데이터베이스가 정한다.

나오는 곳: [60장](updates/60_computer_viruses.md), [65장](updates/65_relational_databases.md)

### Timsort와 Powersort

이미 순서대로 놓인 구간을 찾아 서로 합치는 정렬 방법이다. 일부가 정렬된 자료를 특히 빨리 처리한다. Powersort는 어느 구간부터 합칠지 더 잘 정하는 규칙이고, Python이 두 방법을 함께 쓴다.

나오는 곳: [35장](updates/35_sequential_sorting.md)

## 부호와 정보

### 네트워크 코딩 추측 (network coding conjecture)

네트워크의 중간 지점에서 자료를 섞어 보내도, 나눠서 전달하기만 할 때보다 더 빨라지지 않는다는 추측이다. 방향이 없는 연결망에서 여러 쌍이 저마다 자료를 주고받는 경우를 말한다. 2026년에 반례를 찾았다는 논문이 나왔다.

나오는 곳: [25장](updates/25_fast_multiplication.md)

### 데시벨 (decibel, dB)

두 세기의 비율을 로그로 나타낸 단위다. 3 dB는 약 2배, 10 dB는 10배다. 부호가 섀넌 한계에서 0.7 dB 떨어졌다면 필요한 신호 세기가 한계보다 약 17% 많다는 뜻이다.

나오는 곳: [49장](updates/49_shannons_theory.md)

### 리드-멀러 부호 (Reed–Muller Code)

1954년에 나온 오래된 오류 정정 부호다. 매리너 화성 탐사선이 사진을 보낼 때 썼다. 부호어를 규칙적으로 만들어 구조가 단순하고 대칭이 많다. 섀넌 한계에 도달한다는 사실은 2023년에야 증명이 마무리되었다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [49장](updates/49_shannons_theory.md)

### 리드-솔로몬 부호와 목록 복호 (Reed-Solomon code, list decoding)

리드-솔로몬 부호는 QR 코드와 CD에도 쓰인 오류 정정 부호다. 자료를 다항식으로 보고 여러 점에서 잰 값을 보낸다. 목록 복호는 답을 하나로 정하지 않고 가능한 답을 짧은 목록으로 내놓는 방법이다. 오류가 더 많아도 답을 찾을 수 있다.

나오는 곳: [12장](updates/12_error_correcting_codes.md)

### 부호어와 복호 (Codeword, Decoding)

부호어는 여분까지 붙여 실제로 보내는 글자열이고, 복호는 받은 글자열에서 원래 자료를 되찾는 일이다. `(32, 5)` 부호는 자료 5비트를 32비트 부호어로 늘린다. 보낼 수 있는 부호어는 $2^5$인 32가지뿐이라서 조금 틀려도 어느 것이었는지 가려낸다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [49장](updates/49_shannons_theory.md)

### 산술 부호화와 ANS (arithmetic coding, asymmetric numeral systems)

글자마다 비트를 따로 주지 않고 글 전체를 수 하나로 바꾸는 압축 방법들이다. 그래서 글자 하나에 평균 0.3비트처럼 정수가 아닌 비트를 쓴 효과가 난다. ANS는 산술 부호화만큼 줄이면서 계산이 더 빠르다.

나오는 곳: [52장](updates/52_text_compression.md)

### 섀넌 한계와 용량 (Shannon Limit, Channel Capacity)

잡음이 있는 통신로로 오류를 얼마든지 줄이며 보낼 수 있는 최대 속도가 용량이다. 클로드 섀넌이 1948년에 이 한계가 있음을 증명했다. 용량보다 느리게 보내면 틀릴 확률을 원하는 만큼 낮추는 부호가 있고, 더 빠르게 보내면 그럴 수 없다. "용량에 도달한다"는 말은 부호가 이 한계에 얼마든지 가까워진다는 뜻이다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [49장](updates/49_shannons_theory.md)

### 소거 채널과 대칭 채널 (Erasure Channel, Symmetric Channel)

통신로에서 오류가 생기는 방식을 단순하게 나타낸 모형이다. 소거 채널에서는 비트가 지워지고, 어디가 지워졌는지 받는 쪽이 안다. 비트가 뒤바뀌는 대표적인 대칭 채널에서는 0과 1이 같은 확률로 뒤집히고 어느 비트가 틀렸는지 모른다. 그래서 대칭 채널이 다루기 더 까다롭다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [49장](updates/49_shannons_theory.md)

### 아다마르 행렬 (Hadamard Matrix)

+1과 -1로만 채운 정사각형 표로, 어느 두 줄을 견주어도 같은 자리와 다른 자리의 수가 똑같다. 두 줄짜리는 (+1, +1)과 (+1, -1)이다. 1차와 2차를 빼면 크기가 4의 배수여야 한다. 4의 배수마다 이런 표가 정말 있는지는 아직 모르며 이것을 아다마르 추측이라고 한다.

나오는 곳: [12장](updates/12_error_correcting_codes.md)

### 압축 센싱 (Compressed Sensing)

신호에 0이 아닌 값이 적다는 사실을 이용해, 보통 필요한 것보다 훨씬 적게 재고도 전체를 되살리는 방법이다. 1,000칸 가운데 10칸만 값이 있다면 1,000번을 다 재지 않아도 된다. MRI의 촬영 시간을 줄이는 데 쓰인다. 신호가 이 조건에 맞지 않으면 정확히 되살리지 못한다.

나오는 곳: [29장](updates/29_cat_scanning.md)

### 오류 정정 부호 (Error-Correcting Code)

보내는 자료에 여분을 덧붙여, 도중에 일부가 틀려도 받는 쪽이 원래대로 고치게 하는 방법이다. 0을 000으로, 1을 111로 보내면 010이 와도 0이었다고 짐작할 수 있다. 우주 통신과 QR 코드, 저장 장치에 쓰인다. 여기서 부호는 비밀을 숨기는 암호와 다른 말이다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [37장](updates/37_public_key_cryptography.md)

### 웨이블릿 변환 (wavelet transform)

그림을 큰 윤곽과 세밀한 부분으로 거듭 나누는 계산이다. 윤곽만 꺼내면 작은 그림이 되고 세밀한 부분을 더할수록 선명해진다. JPEG 2000이 이 방법을 쓴다.

나오는 곳: [47장](updates/47_storing_images.md)

### 점 구름 (point cloud)

물체나 공간의 모양을 3차원 점 수백만 개로 나타낸 자료다. 자율주행차의 레이저 센서가 이런 자료를 만든다. 용량이 커서 압축이 필요하다.

나오는 곳: [47장](updates/47_storing_images.md)

### 터보 부호와 LDPC (Turbo Code, LDPC Code)

섀넌 한계에 아주 가까운 속도를 내면서 실제로 쓸 만큼 빨리 풀리는 오류 정정 부호다. 받은 비트가 0일지 1일지 확률로 어림하고, 그 어림을 여러 번 고쳐 가며 답에 다가간다. LDPC는 저밀도 패리티 검사의 준말이며 5G와 와이파이에도 쓰인다.

나오는 곳: [12장](updates/12_error_correcting_codes.md), [49장](updates/49_shannons_theory.md)

### 폴라 부호 (Polar codes)

통신로를 여러 번 섞어 아주 좋은 길과 아주 나쁜 길로 나누고 좋은 길로만 정보를 보내는 부호다. 만드는 법이 분명하면서 섀넌 용량에 이른다고 증명된 부호다. 5G의 제어 신호에 쓴다.

나오는 곳: [49장](updates/49_shannons_theory.md)

### 해밍 거리 (Hamming Distance)

길이가 같은 두 글자열에서 서로 다른 자리의 개수다. 10110과 10011은 두 자리가 다르므로 거리가 2다. 부호어끼리 멀리 떨어져 있을수록 오류를 많이 고친다. 어느 두 부호어든 거리가 16 이상이면 오류를 7개까지 고친다.

나오는 곳: [12장](updates/12_error_correcting_codes.md)

### 허프만 부호화 (Huffman coding)

자주 나오는 글자에는 짧은 부호를, 드문 글자에는 긴 부호를 주는 압축 방법이다. 글자마다 비트를 1개, 2개처럼 정수로만 줄 수 있다. 이 조건에서는 평균 길이가 가장 짧다.

나오는 곳: [19장](updates/19_computer_vision.md), [52장](updates/52_text_compression.md)

### HEVC, VVC, AV1

동영상을 작게 줄이는 방식의 이름이다. 화면을 네모난 블록으로 나누고, 이미 푼 부분에서 짐작한 것과 실제의 차이만 저장한다. 복잡한 곳은 블록을 더 잘게 나눈다.

나오는 곳: [47장](updates/47_storing_images.md)

### LZ77

앞에 나온 내용이 또 나오면 "몇 글자 앞에서 몇 글자를 베껴라"로 바꾸는 압축 방법이다. 되풀이가 많은 글일수록 많이 준다. ZIP과 PNG에도 이 방법이 들어 있다. 여기에 허프만 부호화를 더한 형식이 DEFLATE다.

나오는 곳: [52장](updates/52_text_compression.md)

## 신경망과 최적화

### 가중치와 매개변수 (Weight, Parameter)

신경망이 배우면서 고치는 숫자다. 가중치는 들어온 값마다 얼마나 중요하게 볼지 정하는 수이고, 이 수를 곱해 더한 값을 가중합이라고 한다. 매개변수는 가중치를 비롯해 학습으로 정하는 수를 통틀어 부르는 말이다. 그래프에서는 간선에 붙인 거리나 비용도 가중치라고 한다.

나오는 곳: [8장](updates/08_random_numbers.md), [16장](updates/16_genetic_algorithms.md), [22장](updates/22_minimum_spanning_trees.md), [27장](updates/27_perceptrons.md), [36장](updates/36_neural_networks_that_learn.md)

### 강화학습 (Reinforcement Learning)

정답을 알려 주지 않고 결과에 점수만 주며 배우게 하는 방법이다. 바둑이라면 한 판이 끝난 뒤 이겼는지 졌는지만 알려 준다. 프로그램은 여러 번 해 보며 점수가 높아지는 쪽으로 행동을 바꾼다.

나오는 곳: [25장](updates/25_fast_multiplication.md), [35장](updates/35_sequential_sorting.md), [36장](updates/36_neural_networks_that_learn.md)

### 거듭제곱 법칙 (power law)

한 값이 몇 배가 될 때마다 다른 값도 늘 같은 비율로 바뀌는 관계다. 정사각형의 변이 2배가 되면 넓이는 언제나 4배가 된다. 언어 모델은 크기를 몇 배로 늘릴 때마다 손실이 일정한 비율로 조금씩 줄었다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 경사 하강법 (gradient descent)

오차가 줄어드는 쪽으로 가중치를 조금씩 옮기는 일을 되풀이하는 학습 방법이다. 안개 속에서 발밑의 기울기만 보고 산을 내려가는 것과 비슷하다. 가장 낮은 곳에 닿는다는 보장은 없다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 골짜기와 안장점 (local minimum, saddle point)

골짜기는 주변보다 오차가 작아서 어느 쪽으로 조금 움직여도 오차가 커지는 곳이다. 더 낮은 곳이 멀리 따로 있을 수 있다. 안장점은 말안장 가운데처럼 한쪽은 오르막이고 다른 쪽은 내리막인 곳이다. 바닥은 아니지만 기울기가 거의 없어 학습이 느려진다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 볼록 최적화 (Convex Optimization)

그릇처럼 가운데로 갈수록 낮아지고 다른 웅덩이가 없는 문제에서 가장 낮은 곳을 찾는 일이다. 가까운 곳에서 가장 낮으면 전체에서도 가장 낮으므로 엉뚱한 곳에 멈출 걱정이 없다. 그래서 다른 최적화 문제보다 다루기 쉽다.

나오는 곳: [25장](updates/25_fast_multiplication.md)

### 손실 (loss)

신경망의 답이 얼마나 틀렸는지 나타내는 숫자다. 학습은 이 숫자를 줄이는 일이다. 문서에서 말하는 학습 오차와 비슷한 뜻이다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 시그모이드와 쌍곡탄젠트 (sigmoid, tanh)

아무리 큰 수가 들어와도 정해진 범위 안으로 눌러 주는 S자 모양의 함수다. 쌍곡탄젠트의 값은 언제나 -1과 1 사이다. 신경망이 직선만으로는 나타낼 수 없는 관계를 배우려면 이런 함수가 필요하다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md), [정오표](errata.md)

### 신경망 (Neural Network)

간단한 계산을 하는 단위를 층층이 이어 만든 계산 모형이다. 뇌의 신경세포에서 이름을 따왔지만 실제로는 많은 곱셈과 덧셈이다. 사람이 규칙을 적어 주는 대신 예를 보여 주고 숫자를 조금씩 고쳐 원하는 답에 가까워지게 한다. 층이 여러 개면 심층 신경망이라고 한다.

나오는 곳: [6장](updates/06_game_trees.md), [19장](updates/19_computer_vision.md), [27장](updates/27_perceptrons.md), [33장](updates/33_analog_computation.md), [36장](updates/36_neural_networks_that_learn.md)

### 심층 신뢰망 (deep belief network)

층을 하나씩 차례로 학습시켜 쌓아 올린 초기의 깊은 신경망이다. 2006년에 깊은 망도 학습할 수 있음을 보여 관심을 다시 모았다. 지금은 거의 쓰지 않는다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 언어 모델 (Language Model)

앞에 나온 글을 보고 다음에 올 말을 예측하도록 배운 신경망이다. 많은 글로 학습하면 질문에 답하고 프로그램도 쓴다. 그럴듯하지만 틀린 답을 내기도 하므로 16장의 FunSearch는 언어 모델이 만든 프로그램을 자동 채점기로 걸러 낸다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [36장](updates/36_neural_networks_that_learn.md), [52장](updates/52_text_compression.md)

### 역전파 (backpropagation)

출력의 오차를 뒤에서 앞으로 거슬러 계산해 가중치마다 어느 쪽으로 얼마나 바꿔야 하는지 알아내는 방법이다. 그 결과로 경사 하강법이 가중치를 고친다. 지금의 신경망도 거의 다 이 방법으로 배운다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md), [정오표](errata.md)

### 은닉층 (hidden layer)

신경망에서 입력과 출력 사이에 있는 층이다. 중간층이라고도 한다. 층이 많은 신경망을 심층 신경망이라고 부르고, 이를 쓰는 학습을 딥러닝이라고 한다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md), [정오표](errata.md)

### 이중 하강 (double descent)

신경망을 키우면 처음 보는 자료의 오차가 줄었다가 늘고, 더 키우면 다시 줄어드는 현상이다. 너무 크면 나빠지기만 한다는 예전의 생각과 달랐다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### 이징 머신 (Ising Machine)

가장 좋은 조합을 찾는 문제를 작은 자석들의 에너지로 바꾸어 푸는 장치다. 자석마다 위나 아래를 가리키고, 전체 에너지가 가장 낮은 배치가 답이 된다. 빛이나 전자 회로로도 만든다. 가장 낮은 상태에 이른다는 보장은 없다.

나오는 곳: [33장](updates/33_analog_computation.md)

### 트랜스포머 (Transformer)

입력의 각 조각이 다른 조각을 얼마나 참고할지 스스로 정하는 신경망 구조다. "그가 문을 열었다"의 "그"를 읽을 때 앞 문장의 사람 이름에 무게를 두는 식이다. 2017년에 번역용으로 나왔고 지금은 ChatGPT나 Claude 같은 언어 모델의 바탕이다. 사진과 체스에도 쓰인다.

나오는 곳: [6장](updates/06_game_trees.md), [19장](updates/19_computer_vision.md), [27장](updates/27_perceptrons.md), [36장](updates/36_neural_networks_that_learn.md), [52장](updates/52_text_compression.md)

### 퍼셉트론과 임계값 (Perceptron, Threshold)

퍼셉트론은 1950년대 후반에 나온 가장 단순한 신경망이다. 입력에 가중치를 곱해 더하고 그 합이 기준값을 넘으면 1, 아니면 0을 낸다. 이 기준값이 임계값이다. 층이 하나뿐이면 "둘 중 하나만 참"인지 가리는 간단한 일도 두 입력만으로는 해내지 못한다.

나오는 곳: [27장](updates/27_perceptrons.md)

### 학습과 추론 (Training, Inference)

학습은 예를 보여 주며 신경망의 가중치를 고치는 일이고, 추론은 다 배운 신경망에 새 입력을 넣어 답을 얻는 일이다. 고양이 사진 수만 장으로 가중치를 맞추면 학습이고, 처음 보는 사진을 넣어 고양이인지 물으면 추론이다. 대체로 학습에 훨씬 많은 계산이 든다.

나오는 곳: [6장](updates/06_game_trees.md), [19장](updates/19_computer_vision.md), [27장](updates/27_perceptrons.md), [29장](updates/29_cat_scanning.md), [36장](updates/36_neural_networks_that_learn.md)

### 합성곱 신경망 (Convolutional Neural Network, CNN)

작은 창을 사진 위로 옮겨 가며 같은 무늬를 찾는 신경망이다. 사진의 왼쪽에서 배운 모서리 찾기를 오른쪽에서도 그대로 쓴다. 층을 거칠수록 선에서 모양, 모양에서 물체로 넓은 범위를 보게 된다.

나오는 곳: [19장](updates/19_computer_vision.md), [27장](updates/27_perceptrons.md)

### AlphaEvolve

구글 딥마인드가 2025년에 발표한, 프로그램을 진화시키는 도구다. 언어 모델이 프로그램을 고치면 자동 채점기가 점수를 매기고, 점수가 좋은 것을 다시 고친다. 점수를 자동으로 매길 수 있는 문제에만 쓸 수 있다.

나오는 곳: [16장](updates/16_genetic_algorithms.md), [25장](updates/25_fast_multiplication.md)

### ReLU

음수는 0으로 바꾸고 양수는 그대로 내보내는 함수다. -3은 0, 5는 5가 된다. 계산이 간단하고 깊은 신경망도 잘 학습되어 시그모이드 대신 널리 쓰이게 되었다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

### ResNet

층의 입력을 그 층의 출력에 그대로 더해 주는 신경망이다. 층이 많아도 신호가 약해지지 않아 152층까지 학습할 수 있었다. 이렇게 건너뛰는 연결은 지금의 언어 모델에도 쓰인다.

나오는 곳: [36장](updates/36_neural_networks_that_learn.md)

## 기계와 하드웨어

### 개구수 (numerical aperture)

렌즈가 빛을 얼마나 넓은 각도로 모으는지 나타내는 값이다. 클수록 더 작은 무늬를 구분해 새긴다. 최신 EUV 장비는 0.33에서 0.55로 올렸다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### 게이트 (gate)

세 가지 뜻으로 쓴다. 트랜지스터의 게이트는 전류가 흐를지 말지 조절하는 부분이다. 논리 게이트는 NAND처럼 0과 1을 받아 0이나 1을 내는 부품이다. 양자 회로에서는 큐비트에 하는 기본 조작 하나를 게이트라고 한다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [56장](updates/56_vlsi_computers.md)

### 고양이 큐비트 (cat qubit)

0과 1이 뒤바뀌는 오류가 아주 적게 일어나도록 만든 큐비트다. 남은 한 종류의 오류만 집중해 고치면 되므로 필요한 큐비트 수를 줄일 수 있다. 이름은 슈뢰딩거의 고양이에서 왔다.

나오는 곳: [37장](updates/37_public_key_cryptography.md)

### 광자계수 검출기 (Photon-Counting Detector)

X선을 이루는 빛 알갱이(광자)를 하나씩 세는 검출기다. 기존 검출기는 들어온 에너지를 한꺼번에 합쳐서 잰다. 하나씩 세면 광자마다 에너지도 알 수 있어 물질을 가려내기 쉽고, 전기 잡음도 줄어든다.

나오는 곳: [29장](updates/29_cat_scanning.md)

### 그로버 알고리즘 (Grover's Algorithm)

정리되지 않은 $N$개 중에서 하나를 약 $\sqrt{N}$번 만에 찾는 양자 알고리즘이다. 보통의 컴퓨터로 평균 50만 번쯤 뒤져야 할 100만 개를 1,000번 안팎에 찾는다. 빨라지기는 해도 지수 시간이 다항 시간으로 줄지는 않는다.

나오는 곳: [34장](updates/34_satisfiability.md)

### 극자외선 노광 (EUV lithography)

파장이 13.5nm인 빛으로 칩의 무늬를 새기는 기술이다. 마스크라는 원판의 무늬를 빛으로 웨이퍼에 옮긴다. 파장이 짧을수록 가는 선을 그릴 수 있다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### 메인프레임 (mainframe)

은행이나 정부 같은 큰 조직이 함께 쓰는 대형 컴퓨터다. 많은 사람의 일을 한꺼번에 안정되게 처리한다. 개인이 쓰는 마이크로컴퓨터와 견주어 부르던 말이다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 시스톨릭 어레이와 TPU (systolic array)

시스톨릭 어레이는 계산 장치를 바둑판처럼 놓고 데이터를 옆 장치로 차례차례 흘려보내는 구조다. 심장이 피를 밀어내듯 박자에 맞춰 움직인다고 붙은 이름이다. TPU는 이 구조로 행렬을 곱하는 Google의 AI 칩이다.

나오는 곳: [62장](updates/62_parallel_computing.md)

### 아날로그 컴퓨터 (Analog Computer)

수를 0과 1 대신 전압이나 길이, 빛의 세기 같은 물리량으로 나타내 계산하는 기계다. 전선 두 개의 전류를 합치기만 해도 덧셈이 된다. 빠르고 전력을 적게 쓰지만 잡음 때문에 정밀도가 떨어진다.

나오는 곳: [33장](updates/33_analog_computation.md), [66장](updates/66_churchs_thesis.md)

### 양자 얽힘 (quantum entanglement)

떨어져 있는 입자들의 상태가 하나로 묶여, 따로따로는 설명할 수 없는 현상이다. 양쪽을 잰 결과가 보통의 물리로는 설명할 수 없을 만큼 서로 맞아떨어진다. 그래도 이것만으로 말을 전할 수는 없다.

나오는 곳: [59장](updates/59_halting_problem.md)

### 양자 오류 정정과 부호 거리 (quantum error correction, code distance)

오류가 잦은 큐비트 여러 개를 묶어 믿을 만한 큐비트 하나처럼 쓰는 방법이다. 이렇게 묶은 것을 논리 큐비트라 하고, 그 오류 비율을 논리 오류율이라고 한다. 부호 거리는 들키지 않고 내용을 바꾸려면 적어도 몇 군데가 틀려야 하는지 나타낸다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### 양자 컴퓨터 (Quantum Computer)

아주 작은 세계의 물리 법칙을 계산에 쓰는 컴퓨터다. 모든 답을 한꺼번에 시험해 정답을 골라 주는 기계는 아니다. 틀린 답의 가능성이 서로 지워지게 만들 수 있는 몇몇 문제에서만 크게 빨라진다. 소인수분해가 대표적이며, NP-완전 문제를 다항 시간에 푼다는 증거는 없다.

나오는 곳: [32장](updates/32_fast_fourier_transform.md), [34장](updates/34_satisfiability.md), [37장](updates/37_public_key_cryptography.md), [61장](updates/61_searching_strings.md), [66장](updates/66_churchs_thesis.md)

### 워드 (Word)

컴퓨터가 한 번에 다루는 비트 묶음이다. 요즘 컴퓨터는 대개 64비트이고, 부호 없는 정수라면 약 1,844경까지 한 워드에 들어간다. 알고리즘 이론에서는 워드끼리의 덧셈이나 비교를 한 번의 연산으로 친다.

나오는 곳: [22장](updates/22_minimum_spanning_trees.md), [35장](updates/35_sequential_sorting.md), [60장](updates/60_computer_viruses.md), [61장](updates/61_searching_strings.md)

### 웨이퍼 (wafer)

칩을 새기는 얇고 둥근 실리콘 판이다. 한 장에 같은 칩을 여러 개 새긴 뒤 잘라 쓴다. 지금은 지름 300mm짜리를 주로 쓴다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### 인코더와 디코더 (encoder, decoder)

인코더는 여러 입력선 중 어느 것이 켜졌는지를 짧은 이진수로 바꾸는 회로다. 디코더는 거꾸로 이진수를 받아 그 번호의 선을 켠다. 선 네 개는 두 비트로 나타낼 수 있어 4 X 2 인코더가 된다.

나오는 곳: [정오표](errata.md)

### 제너 다이오드 (Zener Diode)

정해진 전압을 넘으면 전류가 거꾸로 흐르도록 만든 전자 부품이다. 본디 전압을 일정하게 지키는 데 쓴다. 거꾸로 흐를 때 전류가 불규칙하게 떨리는데, 이 잡음을 읽어 난수를 만들기도 한다.

나오는 곳: [8장](updates/08_random_numbers.md)

### 캐시 (cache)

곧 다시 쓸 만한 값을 담아 두는 작고 빠른 메모리다. 찾는 값이 캐시에 있으면 바로 쓰고, 없으면 훨씬 느린 주기억장치까지 가야 한다. 가까이 있는 자료를 차례로 읽는 프로그램이 빠른 까닭이다.

나오는 곳: [17장](updates/17_random_access_machine.md)

### 커널 (Kernel)

운영체제의 중심이 되는 부분이다. 프로그램마다 메모리와 실행 시간을 나누어 주고 서로 침범하지 못하게 막는다. 여기에 버그가 있으면 컴퓨터 전체가 위험해진다.

나오는 곳: [10장](updates/10_program_correctness.md)

### 컴파일러 (Compiler)

사람이 쓴 프로그램을 기계가 실행하는 명령으로 옮기는 프로그램이다. 컴파일러가 틀리면 올바른 프로그램도 엉뚱하게 움직인다. 그래서 CompCert처럼 옮긴 결과가 원래 뜻과 같다고 증명한 컴파일러가 나왔다.

나오는 곳: [10장](updates/10_program_correctness.md)

### 코어 (core)

칩 안에서 명령을 따로 처리하는 계산 단위다. 코어가 8개면 일을 여덟 갈래로 나눠 할 수 있다. "코어 하나로 2,700년"은 계산의 양을 나타내는 말이다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [62장](updates/62_parallel_computing.md)

### 큐비트 (Qubit)

양자 컴퓨터가 정보를 담는 기본 단위다. 비트는 0이나 1이지만 큐비트는 재기 전까지 둘이 섞인 상태일 수 있고, 재면 0이나 1 하나만 나온다. 잡음에 약해서 믿을 만한 큐비트 하나를 만들려면 실제 큐비트 여러 개를 묶어 오류를 고쳐야 한다.

나오는 곳: [37장](updates/37_public_key_cryptography.md), [66장](updates/66_churchs_thesis.md)

### 트랜지스터 (transistor)

전기 신호로 켜고 끄는 아주 작은 스위치다. 몇 개를 모으면 "그리고"나 "아니다" 같은 논리 계산을 하는 부품이 된다. 요즘 큰 칩에는 수천억 개가 들어간다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### 펌웨어, BIOS, UEFI (firmware)

펌웨어는 기기 안의 메모리에 담겨 하드웨어를 움직이는 기본 프로그램이다. BIOS와 UEFI는 컴퓨터를 켤 때 가장 먼저 실행되어 운영체제를 불러온다. UEFI가 BIOS를 이어받은 새 방식이다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 폴리실리콘 (polysilicon)

작은 실리콘 결정이 많이 모여 이루어진 재료다. 불순물을 넣으면 전기가 잘 통해 오랫동안 트랜지스터의 게이트에 썼다. 첨단 칩에서는 금속이 그 자리를 이어받았다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### 플래시 메모리와 ROM (flash memory)

둘 다 전원을 꺼도 내용이 남는 메모리다. ROM은 읽기만 하고 고쳐 쓰지 못한다. 플래시 메모리는 고쳐 쓸 수 있어 시작 프로그램을 새것으로 바꾸기 쉽지만 악성 코드가 들어갈 틈도 생긴다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### CT 재구성과 역투영 (CT Reconstruction, Back Projection)

재구성은 여러 방향에서 찍은 X선 자료로 몸의 단면 그림을 계산해 내는 일이다. 역투영은 각 방향에서 잰 값을 X선이 지나온 길을 따라 고르게 뿌려 더하는 가장 단순한 방법이다. 그냥 더하면 그림이 뿌옇게 번지므로 미리 필터를 거쳐 윤곽을 살린다.

나오는 곳: [29장](updates/29_cat_scanning.md)

### FinFET과 GAA

전류가 새지 않게 트랜지스터를 입체로 만든 구조다. FinFET은 전류가 흐르는 길을 지느러미처럼 세워 게이트가 세 면을 감싼다. GAA는 네 면을 모두 감싼다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### FLOP/s와 엑사스케일 (exascale)

FLOP/s는 1초에 실수 계산을 몇 번 하는지 나타내는 단위다. GFLOP/s는 10억 번, EFLOP/s는 100경 번이다. 1 EFLOP/s 이상을 엑사스케일이라고 한다.

나오는 곳: [62장](updates/62_parallel_computing.md)

### GPU (Graphics Processing Unit)

같은 계산을 수천 개씩 한꺼번에 하는 데 알맞은 처리 장치다. 본디 화면을 그리려고 만들었다. 신경망의 행렬 곱도 같은 꼴의 계산이라서 AI에 널리 쓰인다. 앞의 결과를 기다려야 하는 계산에는 이점이 적다.

나오는 곳: [9장](updates/09_mathematical_research.md), [37장](updates/37_public_key_cryptography.md), [47장](updates/47_storing_images.md), [56장](updates/56_vlsi_computers.md), [62장](updates/62_parallel_computing.md), [66장](updates/66_churchs_thesis.md)

### nm 공정 (process node)

칩을 만드는 기술의 세대를 부르는 이름이다. 1nm는 10억분의 1미터다. 예전에는 실제 부품의 크기와 가까웠지만 지금의 "3nm"는 실제 치수가 아니라 상품 이름에 가깝다.

나오는 곳: [56장](updates/56_vlsi_computers.md)

### RAM

읽고 쓰는 메모리를 가리킨다. 이론에서는 몇 번째 칸이든 바로 읽고 쓰는 계산 모형도 RAM이라고 부른다. 테이프를 한 칸씩 움직이는 튜링 기계보다 실제 컴퓨터에 가깝다.

나오는 곳: [66장](updates/66_churchs_thesis.md)

### SIMD

명령 하나로 여러 값을 한꺼번에 계산하는 CPU의 기능이다. 글자 32개를 한 번에 견주는 식이다. 갈림길이 적은 단순한 되풀이에서 효과가 크다.

나오는 곳: [61장](updates/61_searching_strings.md)

## 그 밖의 말

### 동료 심사 (Peer Review)

같은 분야의 다른 연구자가 논문을 읽고 실을 만한지 따지는 절차다. 수학 논문은 몇 달에서 몇 년이 걸리기도 한다. 심사를 거쳤어도 틀릴 수 있지만 거치지 않은 것보다 믿을 만하다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [22장](updates/22_minimum_spanning_trees.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [57장](updates/57_linear_programming.md)

### 랜섬웨어 (ransomware)

파일을 암호로 잠그고 풀어 주는 대가로 돈을 요구하는 악성 프로그램이다. 서비스형 랜섬웨어는 만든 사람이 프로그램을 빌려주고 수익을 나누는 방식이다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 루트킷과 부트킷 (rootkit, bootkit)

루트킷은 시스템 깊은 곳에 숨어 들키지 않게 하는 악성 프로그램이다. 부트킷은 그중 컴퓨터가 켜지는 과정에 끼어드는 것이다. 운영체제보다 먼저 실행되므로 찾아내기 어렵다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 매크로 (macro)

문서 프로그램에서 여러 동작을 자동으로 하도록 적어 둔 작은 프로그램이다. 워드나 엑셀 문서 안에 넣을 수 있다. 그래서 문서만 열어도 악성 코드가 실행되는 일이 생겼다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 밀레니엄 문제 (Millennium Prize Problems)

클레이 수학연구소가 2000년에 상금 100만 달러씩을 건 수학 문제 일곱 개다. P 대 NP 문제와 리만 가설이 들어 있다. 푸앵카레 추측은 2000년대 초에 풀렸다.

나오는 곳: [41장](updates/41_np_completeness.md)

### 바이러스와 웜 (virus, worm)

둘 다 스스로 퍼지는 악성 프로그램이다. 바이러스는 다른 프로그램이나 문서에 붙어 함께 실행된다. 웜은 혼자 도는 프로그램으로 네트워크를 타고 옮겨 다닌다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 백도어 (backdoor)

정상적인 확인을 거치지 않고 들어갈 수 있게 몰래 만들어 둔 통로다. 솔라윈즈 사건에서는 정상 제품의 업데이트에 섞여 퍼졌다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 부트 섹터 (boot sector)

디스크에서 컴퓨터가 켜질 때 읽는 맨 앞의 작은 구역이다. 운영체제를 불러오는 코드가 들어 있다. 여기에 숨은 바이러스는 그 디스크로 컴퓨터를 켤 때마다 실행된다.

나오는 곳: [60장](updates/60_computer_viruses.md)

### 취약점 (vulnerability)

공격에 이용될 수 있는 프로그램의 허점이다. 대개 만든 사람의 실수로 생긴다. 만든 곳이 고친 판을 내놓아도 설치하지 않으면 허점이 그대로 남는다.

나오는 곳: [60장](updates/60_computer_viruses.md), [64장](updates/64_logic_programming.md)

### 프리프린트 (Preprint)

학술지 심사를 마치기 전에 저자가 먼저 공개한 논문이다. 새 결과를 빨리 알리려고 올린다. 전문가가 아직 확인하지 않았을 수 있어 나중에 오류가 드러나기도 한다. 이 문서에서는 "심사 전 논문"이나 "사전 공개본"이라고도 적는다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [22장](updates/22_minimum_spanning_trees.md), [26장](updates/26_nondeterminism.md), [30장](updates/30_partition_problem.md), [32장](updates/32_fast_fourier_transform.md)

### 학회 이름 (STOC, FOCS, SODA, NeurIPS, CVPR)

괄호 안의 영문 약자와 연도는 논문을 발표한 학회다. STOC과 FOCS는 이론 컴퓨터 과학, SODA는 알고리즘, NeurIPS는 기계학습, CVPR은 컴퓨터 비전 분야에서 손꼽히는 학회다. 컴퓨터 과학에서는 학회에 먼저 내고 몇 년 뒤 학술지에 다듬어 싣는 일이 흔해 연도가 둘씩 적히기도 한다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [19장](updates/19_computer_vision.md), [30장](updates/30_partition_problem.md), [36장](updates/36_neural_networks_that_learn.md), [41장](updates/41_np_completeness.md)

### arXiv

수학, 물리, 컴퓨터 과학 분야의 논문을 누구나 무료로 읽도록 모아 둔 사이트다. "아카이브"라고 읽는다. 올라온 글이 주제에 맞는지 정도만 살피고 내용은 심사하지 않는다. arXiv:2502.17779의 앞 네 자리는 2025년 2월에 올라왔다는 뜻이다.

나오는 곳: [19장](updates/19_computer_vision.md), [25장](updates/25_fast_multiplication.md), [27장](updates/27_perceptrons.md), [30장](updates/30_partition_problem.md), [36장](updates/36_neural_networks_that_learn.md)

### ECCC (Electronic Colloquium on Computational Complexity)

계산 복잡도 분야의 논문을 빨리 공개하는 사이트다. arXiv와 하는 일이 비슷하다. TR23-174는 2023년에 올라온 174번째 보고서라는 뜻이다.

나오는 곳: [7장](updates/07_chomsky_hierarchy.md), [34장](updates/34_satisfiability.md)

### FDA 510(k) 허가 (FDA 510(k) Clearance)

미국 식품의약국(FDA)이 의료기기를 팔아도 된다고 인정하는 절차 가운데 하나다. 이미 팔리는 기기만큼 안전하고 효과가 있는지를 따진다. 새 기기가 기존 것보다 낫다고 인정했다는 뜻은 아니다.

나오는 곳: [29장](updates/29_cat_scanning.md)

### Secure Boot

컴퓨터를 켤 때 믿을 만한 곳이 서명한 프로그램만 실행하게 하는 기능이다. 전자서명을 확인해 바뀐 프로그램을 막는다. 서명된 옛 프로그램에 취약점이 있으면 뚫릴 수 있다.

나오는 곳: [60장](updates/60_computer_viruses.md)
