# 코드 따라 읽기

원서의 18개 장을 Python으로 구현한 코드가 어떻게 움직이는지 장마다 한 쪽씩 풀어 썼다. 옆에 코드를 펴 놓지 않아도 읽을 수 있게 작은 입력 하나를 골라 처음부터 끝까지 따라간다.

## 어디서 시작할까

처음이라면 [2장 유한 오토마타](02_finite_automata.md), [31장 튜링 기계](31_turing_machines.md), [51장 범용 튜링 기계](51_universal_turing_machines.md) 순서가 좋다. 뒤의 장이 앞의 장을 조금씩 키운 것이다.

| 궁금한 것 | 장 |
| --- | --- |
| 기계는 글자를 어떻게 읽고 판단하나 | [2장](02_finite_automata.md), [31장](31_turing_machines.md), [51장](51_universal_turing_machines.md) |
| 컴퓨터가 절대 못 하는 일이 있나 | [39장](39_noncomputable_functions.md), [5장](05_godels_theorem.md) |
| 회로와 명령어는 어떻게 움직이나 | [3장](03_systems_of_logic.md), [17장](17_random_access_machine.md), [28장](28_encoders_and_multiplexers.md) |
| 답을 조금씩 고쳐 가며 찾을 수 있나 | [16장](16_genetic_algorithms.md), [36장](36_neural_networks_that_learn.md), [57장](57_linear_programming.md) |
| 큰 수가 소수인지, 난수가 정말 무작위인지 | [50장](50_detecting_primes.md), [8장](08_random_numbers.md) |
| 규칙 몇 개로 그림과 모양을 만들 수 있나 | [9장](09_mathematical_research.md), [18장](18_spline_curves.md), [23장](23_generative_grammars.md) |
| 틀린 신호를 고치고, 논리로 문제를 풀 수 있나 | [12장](12_error_correcting_codes.md), [58장](58_predicate_calculus.md) |

## 코드의 생김새

장마다 폴더가 하나씩 있다. 예를 들어 `02_finite_automata` 폴더에는 파일이 두 개 있다.

- `finite_automata.py`: 원서의 내용을 구현한 코드
- `test_finite_automata.py`: 원서에 나온 예와 결과가 같은지 확인하는 테스트

그림이 필요한 장에는 노트북(`.ipynb`)도 있다. 장끼리는 서로 거의 기대지 않으니 아무 장이나 먼저 읽어도 된다.

## 직접 돌려 보기

각 쪽에 있는 `>>>` 예제는 그대로 실행된다. [uv](https://docs.astral.sh/uv/)를 설치하고 저장소를 내려받은 다음 아래처럼 하면 된다.

```bash
git clone https://github.com/initNirvana/Omnibus
cd Omnibus
uv sync
uv run python
```

예제의 결과가 코드와 어긋나지 않는지는 테스트가 계속 확인한다.
