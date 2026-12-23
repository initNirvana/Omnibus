# Omnibus

컴퓨터 사이언스와 관련된 지식들을 코드로 직접 구현하고 확인하는 저장소.
A. K. Dewdney의 "The (New) Turing Omnibus"를 따라간다.

| 장 | 내용 | 코드 |
| --- | --- | --- |
| 5 | 괴델 수 | [goedel.py](src/omnibus/goedel.py) |
| 8 | 선형 합동 생성기, 로지스틱 맵 | [random_numbers.py](src/omnibus/random_numbers.py) |
| 9 | 만델브로트 집합 | [mandelbrot.py](src/omnibus/mandelbrot.py), [노트북](notebooks/mandelbrot.ipynb) |
| 12 | 아다마르 행렬 | [hadamard.py](src/omnibus/hadamard.py), [노트북](notebooks/hadamard.ipynb) |
| 50 | 라빈의 소수 판별 | [primes.py](src/omnibus/primes.py) |

괴델 수의 기호 번호는 어니스트 네이글과 제임스 뉴먼의 "괴델의 증명"을 따른다.

## 실행

[uv](https://docs.astral.sh/uv/)만 있으면 된다. Python 3.12 이상이 필요하고, 없으면 uv가 받는다.

```bash
uv sync
uv run python
```

```python
>>> from omnibus.goedel import decode, encode
>>> encode("0=0")
243000000
>>> decode(243000000)
'0=0'
>>> from omnibus.primes import is_prime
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
```

## 원서와 다른 점

직접 확인해 보니 원서에 잘못 인쇄된 것으로 보이는 곳이 있다. 코드와 테스트는 바로잡은 값을 쓴다.

- 50쪽: `k=19, c=51, m=100, x0=25`에서 6 다음은 47이 아니라 65다.
- 51쪽: `m=101`로 바꾼 수열의 주기는 18이 아니라 25다. 26번째 값도 76이 아니라 25다.
- 336쪽: 소수 판별의 조건 1은 `=`가 아니라 `≠`이고, 조건 2의 `w^n - 1`은 `w^m - 1`이다. 인쇄된 대로면 소수에서도 증거가 나온다.

8장의 두 곳은 London Computation Club의 [8장 노트](https://github.com/computationclub/computationclub.github.io/wiki/The-New-Turing-Omnibus-Chapter-8-Random-Numbers)에도 같은 내용이 있다. 336쪽은 직접 계산해서 판단한 것이다.
이 모임이 만든 [정오표](https://github.com/computationclub/computationclub.github.io/wiki/The-New-Turing-Omnibus-Errata)에는 36장의 오류가 정리되어 있다.
