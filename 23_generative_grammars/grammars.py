r"""23장 Generative Grammars: 홍조류의 린덴마이어 시스템과 회문 문법.

158쪽의 생성 규칙이다. 소문자는 세포, |와 /와 \는 세포벽, 괄호 안은 새 가지다.
원서 154쪽의 문법은 한 번에 한 곳만 바꾸지만, 그림 23.2의 성장은 모든 기호를 동시에
바꿔야 나온다.

158쪽은 그리는 사람이 빗금 벽의 방향을 번갈아 바꿔야 한다고 하지만, /와 \를 서로
바꾸는 규칙이 이미 있어 이웃한 빗금 벽은 저절로 엇갈린다.

>>> for word in grow(6):
...     print(word)
a
b|c
b|b|d
b|b|e\d
b|b|f/e\d
b|b|g\f/e\d
b|b|h(a)/g\f/e\d
"""

ALGA = {
    "a": "b|c",
    "b": "b",
    "c": "b|d",
    "d": "e\\d",
    "e": "f",
    "f": "g",
    "g": "h(a)",
    "h": "h",
    "(": "(",
    ")": ")",
    "|": "|",
    "/": "\\",
    "\\": "/",
}

# 154쪽의 P = {n -> 0n0, n -> 1n1, n -> 0, n -> 1, n -> λ}
PALINDROMES = [("n", "0n0"), ("n", "1n1"), ("n", "0"), ("n", "1"), ("n", "")]


def grow(steps: int) -> list[str]:
    """세포 a 하나에서 시작해 steps번 자라는 동안의 단어를 모두 돌려준다."""
    words = ["a"]
    for _ in range(steps):
        words.append("".join(ALGA[symbol] for symbol in words[-1]))
    return words


def language(rules: list[tuple[str, str]], start: str, max_length: int) -> set[str]:
    """문맥 자유 문법이 만드는 단어 가운데 길이가 max_length 이하인 것을 모두 구한다.

    규칙의 왼쪽에 나오는 기호를 비단말 기호로 본다. n -> nn처럼 단말 기호 없이
    비단말 기호만 늘리는 규칙이 있으면 끝나지 않는다.

    >>> sorted(language(PALINDROMES, "n", 3), key=lambda w: (len(w), w))
    ['', '0', '1', '00', '11', '000', '010', '101', '111']
    """
    nonterminals = {left for left, _ in rules}
    words = set()
    seen = {start}
    todo = [start]
    while todo:
        word = todo.pop()
        terminals = sum(symbol not in nonterminals for symbol in word)
        if terminals > max_length:
            continue
        if terminals == len(word):
            words.add(word)
        for left, right in rules:
            for i, symbol in enumerate(word):
                new = word[:i] + right + word[i + 1 :]
                if symbol == left and new not in seen:
                    seen.add(new)
                    todo.append(new)
    return words
