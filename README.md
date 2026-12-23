# Omnibus

컴퓨터 사이언스 지식을 코드로 직접 구현하고 확인하는 저장소다.
A. K. Dewdney의 "The (New) Turing Omnibus"를 따라간다.

장마다 폴더가 하나씩 있고 그 안에 코드와 테스트(`test_*.py`), 노트북이 같이 들어 있다.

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

[uv](https://docs.astral.sh/uv/)만 있으면 된다. Python은 3.12 이상이어야 하는데, 없으면 uv가 내려받는다.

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

## 문서

[웹사이트](https://initnirvana.github.io/Omnibus/)에서 책처럼 읽을 수 있다. 휴대폰 화면에도 맞춰져 있다.

- [원서와 다른 점](docs/errata.md): 직접 실행하고 계산해서 찾은 원서의 오류
- [원서가 나온 뒤에 밝혀진 것](docs/since_the_book.md): 그 뒤에 풀린 문제와 아직 풀리지 않은 문제
- [코드 따라 읽기](docs/code/index.md): 코드가 움직이는 과정을 장마다 작은 예로 설명
- [용어집](docs/glossary.md): 문서에 나오는 전문 용어

문서를 고쳤다면 `uvx --python 3.13 zensical@0.1.7 serve`로 미리 볼 수 있다. 문서를 추가할 때는 `zensical.toml`의 `nav`에도 적는다. `master`에 push하면 사이트가 갱신된다.
