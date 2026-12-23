# Omnibus

컴퓨터 사이언스와 관련된 지식들을 코드로 직접 구현하고 확인하는 저장소.
A. K. Dewdney의 "The (New) Turing Omnibus"를 따라간다.

장마다 폴더가 하나씩 있고, 코드와 테스트(`test_*.py`), 노트북이 같이 들어 있다.

| 폴더 | 내용 | 파일 |
| --- | --- | --- |
| [02_finite_automata](02_finite_automata) | 유한 오토마타 | [finite_automata.py](02_finite_automata/finite_automata.py) |
| [03_systems_of_logic](03_systems_of_logic) | 불 함수의 완전한 기저 | [boolean_bases.py](03_systems_of_logic/boolean_bases.py) |
| [05_godels_theorem](05_godels_theorem) | 괴델 수 | [goedel.py](05_godels_theorem/goedel.py) |
| [08_random_numbers](08_random_numbers) | 선형 합동 생성기, 로지스틱 맵 | [random_numbers.py](08_random_numbers/random_numbers.py) |
| [09_mathematical_research](09_mathematical_research) | 만델브로트 집합 | [mandelbrot.py](09_mathematical_research/mandelbrot.py), [mandelbrot.ipynb](09_mathematical_research/mandelbrot.ipynb) |
| [12_error_correcting_codes](12_error_correcting_codes) | 아다마르 행렬 | [hadamard.py](12_error_correcting_codes/hadamard.py), [hadamard.ipynb](12_error_correcting_codes/hadamard.ipynb) |
| [16_genetic_algorithms](16_genetic_algorithms) | 유전 알고리즘, 외판원 경로의 부호 | [genetic.py](16_genetic_algorithms/genetic.py) |
| [17_random_access_machine](17_random_access_machine) | 랜덤 액세스 머신 | [ram.py](17_random_access_machine/ram.py) |
| [18_spline_curves](18_spline_curves) | 3차 스플라인 곡선 | [splines.py](18_spline_curves/splines.py), [splines.ipynb](18_spline_curves/splines.ipynb) |
| [23_generative_grammars](23_generative_grammars) | 홍조류의 성장, 회문 문법 | [grammars.py](23_generative_grammars/grammars.py) |
| [28_encoders_and_multiplexers](28_encoders_and_multiplexers) | 인코더, 디코더, 멀티플렉서, 메모리 | [memory_circuits.py](28_encoders_and_multiplexers/memory_circuits.py) |
| [31_turing_machines](31_turing_machines) | 튜링 기계 실행기, 1진수 곱셈 | [turing.py](31_turing_machines/turing.py), [unary_multiplication.py](31_turing_machines/unary_multiplication.py) |
| [36_neural_networks_that_learn](36_neural_networks_that_learn) | 좌표 변환을 배우는 신경망 | [neural_network.py](36_neural_networks_that_learn/neural_network.py), [neural_network.ipynb](36_neural_networks_that_learn/neural_network.ipynb) |
| [39_noncomputable_functions](39_noncomputable_functions) | 바쁜 비버 | [busy_beaver.py](39_noncomputable_functions/busy_beaver.py) |
| [50_detecting_primes](50_detecting_primes) | 라빈의 소수 판별 | [primes.py](50_detecting_primes/primes.py) |
| [51_universal_turing_machines](51_universal_turing_machines) | 범용 튜링 기계 | [universal_turing.py](51_universal_turing_machines/universal_turing.py) |
| [57_linear_programming](57_linear_programming) | 심플렉스 방법 | [simplex.py](57_linear_programming/simplex.py) |
| [58_predicate_calculus](58_predicate_calculus) | 단일화와 도출, 강 건너기 문제 | [resolution.py](58_predicate_calculus/resolution.py) |

괴델 수의 기호 번호는 어니스트 네이글과 제임스 뉴먼의 "괴델의 증명"을 따른다.

## 실행

[uv](https://docs.astral.sh/uv/)만 있으면 된다. Python 3.12 이상이 필요하고, 없으면 uv가 받는다.

```bash
uv sync
uv run python
```

```python
>>> from goedel import decode, encode
>>> encode("0=0")
243000000
>>> decode(243000000)
'0=0'
>>> from primes import is_prime
>>> is_prime(2**31 - 1)
True
```

노트북은 VS Code에서 열거나 `uv run --with jupyterlab jupyter lab`으로 실행한다.

## 검사

```bash
uv run ruff check     # 린트
uv run ruff format    # 포맷
uv run ty check       # 타입 검사
uv run pytest         # 테스트, docstring 예제, 노트북 실행
uv run pytest 31_turing_machines    # 한 장만
```

장을 추가할 때는 폴더를 만들고 `pyproject.toml`의 `dev-mode-dirs`에 이름을 적은 다음 `uv sync`를 실행한다.

## 원서와 다른 점

직접 실행해 보니 원서에 잘못 인쇄된 것으로 보이는 곳이 있다. 코드와 테스트는 바로잡은 값을 쓴다.

| 쪽 | 원서 | 바로잡은 내용 |
| --- | --- | --- |
| 15 | 안전벨트 경고 진리표의 열 제목 `S` | `A` |
| 18 | 그림 3.1의 최소 완전 기저 15개 | 17개. `x'+y`와 `x'·y+x·y'`, `x'·y`와 `x·y+x'·y'`를 잇는 선이 빠졌다 |
| 19 | `S0=0`, `S1=1`이면 출력이 1번 선에 달렸다 | 2번 선 |
| 50 | 난수 수열에서 6 다음이 47 | 65 |
| 51 | `m=101`인 수열의 주기가 18 | 25. 26번째 값도 76이 아니라 25다 |
| 106 | `ABCDEF`의 부호가 123456 | 본문의 방법으로는 111111 |
| 106 | 부호 512111의 경로가 `FACBDE` | `EACBDF` |
| 155 | 규칙 `XyZ → XYZ`의 문맥이 `X . . . Y` | `X . . . Z` |
| 157 | `M_L`이 `L`의 단어만 받아들인다 | `L`의 단어를 뒤집은 것을 받아들인다 |
| 189, 190 | 2 X 4 인코더, 4 X 2 디코더 | 인코더가 4 X 2, 디코더가 2 X 4 |
| 209 | 곱셈 프로그램의 `q3,X,q4,X,L` | `q4`가 아니라 `q9` |
| 209, 210 | `q9`에서 `*`를 지우고 멈춤(`S`) | 오른쪽으로 이동(`R`) |
| 243 | 쌍곡탄젠트의 분모가 `e^x - e^-x` | `e^x + e^-x` |
| 247 | 역전파의 `1 - (medin(i))^2` | `1 - (medout(i))^2` |
| 247 | 역전파의 `synone(1, j)` | `synone(i, j)` |
| 247 | 첫 시냅스 층의 반복이 2까지 | 3까지 |
| 336 | 소수 판별 조건 1이 `=` | `≠` |
| 336 | 소수 판별 조건 2가 `w^n - 1` | `w^m - 1` |
| 341, 342 | 범용 튜링 기계의 상태도 | 그대로는 동작하지 않는다. 고친 곳은 [universal_turing.py](51_universal_turing_machines/universal_turing.py)에 적었다 |
| 380 | 두 번째 피벗의 가장 큰 비가 14/18이고 `s1`이 나간다 | 7/6이고 `s2`가 나간다. 그대로 하면 `s2 = -1`이 된다 |
| 388 | 강 건너기 문제의 절 6 | 염소의 자리가 `x`가 아니라 `z`다. 그대로는 답에 닿지 못한다 |
| 388 | `f(0) = 1`, `f(1) = 0`이 절에 없다 | 이 값도 써야 모순이 나온다 |

8장의 두 곳은 London Computation Club의 [8장 노트](https://github.com/computationclub/computationclub.github.io/wiki/The-New-Turing-Omnibus-Chapter-8-Random-Numbers)에, 243쪽과 247쪽의 앞 두 곳은 이 모임의 [정오표](https://github.com/computationclub/computationclub.github.io/wiki/The-New-Turing-Omnibus-Errata)에도 있다. 나머지는 직접 실행하고 계산해서 판단한 것이다.

원서가 나온 뒤에 밝혀진 것도 있다. 266쪽은 5상태 바쁜 비버가 1을 4098개 이상 남긴다고 하는데, 2024년에 4098이 최댓값으로 [증명되었다](https://arxiv.org/abs/2509.12337).

246쪽의 "중간층을 15개씩 2층으로 만들면 25,000번 만에 오차가 1.5%"라는 결과는 재현하지 못했다. 원서에 학습률과 초깃값이 없어 틀렸다고 단정할 수는 없다.

107쪽 연습문제 2의 `8x² + 8x - 1`은 첫 항의 음수 부호가 빠진 것으로 보이지만 추측이라 표에 넣지 않았다.
