from collections.abc import Callable, Sequence
from typing import TypeVar


def lcs_brute_force(text1: str, text2: str) -> int:
    def solve(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if text1[i - 1] == text2[j - 1]:
            return 1 + solve(i - 1, j - 1)
        return max(solve(i - 1, j), solve(i, j - 1))

    return solve(len(text1), len(text2))


def lcs_top_down(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    memo = [[-1] * (n + 1) for _ in range(m + 1)]

    def solve(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if memo[i][j] != -1:
            return memo[i][j]
        if text1[i - 1] == text2[j - 1]:
            memo[i][j] = 1 + solve(i - 1, j - 1)
        else:
            memo[i][j] = max(solve(i - 1, j), solve(i, j - 1))
        return memo[i][j]

    return solve(m, n)


def lcs_bottom_up(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def lcs_space_optimized(text1: str, text2: str) -> int:
    if len(text1) < len(text2):
        text1, text2 = text2, text1
    n = len(text2)
    if n == 0:
        return 0
    previous = [0] * (n + 1)
    current = previous.copy()
    for a in text1:
        for j, b in enumerate(text2, 1):
            if a == b:
                current[j] = previous[j - 1] + 1
            else:
                current[j] = max(previous[j], current[j - 1])
        previous, current = current, previous
    return previous[n]


T = TypeVar("T")


def lcs_hirschberg(
    x: Sequence[T], y: Sequence[T], *, length_only: bool = False
) -> int | list[T]:
    if len(x) < len(y):
        x, y = y, x

    def scores(x_indices: range, y_indices: range) -> list[int]:
        previous = [0] * (len(y_indices) + 1)
        current = previous.copy()
        for i in x_indices:
            for column, j in enumerate(y_indices, 1):
                if x[i] == y[j]:
                    current[column] = previous[column - 1] + 1
                else:
                    current[column] = max(previous[column], current[column - 1])
            previous, current = current, previous
        return previous

    def split(lo: int, mid: int, hi: int, start: int, end: int) -> tuple[int, int]:
        left = scores(range(lo, mid), range(start, end))
        right = scores(range(hi - 1, mid - 1, -1), range(end - 1, start - 1, -1))
        width = end - start
        offset = max(range(width + 1), key=lambda k: left[k] + right[width - k])
        return start + offset, left[offset] + right[width - offset]

    if length_only:
        if len(y) == 0:
            return 0
        if len(x) == 1:
            return int(x[0] == y[0])
        _, length = split(0, len(x) // 2, len(x), 0, len(y))
        return length

    result = []

    def solve(lo: int, hi: int, start: int, end: int) -> None:
        if lo == hi or start == end:
            return
        if hi - lo == 1:
            for j in range(start, end):
                if x[lo] == y[j]:
                    result.append(x[lo])
                    break
            return

        mid = (lo + hi) // 2
        cut, _ = split(lo, mid, hi, start, end)
        solve(lo, mid, start, cut)
        solve(mid, hi, cut, end)

    solve(0, len(x), 0, len(y))
    return result


def lcs_sequence(
    x: str,
    y: str,
    algorithm: Callable[[str, str], int | list[str]] = lcs_space_optimized,
) -> str:
    remaining = algorithm(x, y)
    if isinstance(remaining, list):
        return "".join(remaining)
    i = j = 0
    result = []
    while remaining:
        if x[i] == y[j]:
            result.append(x[i])
            i += 1
            j += 1
            remaining -= 1
        elif algorithm(x[i + 1:], y[j:]) == remaining:
            i += 1
        else:
            j += 1
    return "".join(result)
