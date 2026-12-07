from collections.abc import Callable


def ed_brute_force(text1: str, text2: str) -> int:
    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if text1[i - 1] == text2[j - 1]:
            return solve(i - 1, j - 1)
        return 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))

    return solve(len(text1), len(text2))


def ed_top_down(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    memo = [[-1] * (n + 1) for _ in range(m + 1)]

    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if memo[i][j] != -1:
            return memo[i][j]
        if text1[i - 1] == text2[j - 1]:
            memo[i][j] = solve(i - 1, j - 1)
        else:
            memo[i][j] = 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))
        return memo[i][j]

    return solve(m, n)


def ed_bottom_up(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


def ed_space_optimized(text1: str, text2: str) -> int:
    if len(text1) < len(text2):
        text1, text2 = text2, text1
    n = len(text2)
    if n == 0:
        return len(text1)
    previous = list(range(n + 1))
    current = [0] * (n + 1)
    for i, a in enumerate(text1, 1):
        current[0] = i
        for j, b in enumerate(text2, 1):
            if a == b:
                current[j] = previous[j - 1]
            else:
                current[j] = 1 + min(previous[j], current[j - 1], previous[j - 1])
        previous, current = current, previous
    return previous[n]


def ed_edit_script(
    text1: str,
    text2: str,
    algorithm: Callable[[str, str], int] = ed_bottom_up,
) -> list[tuple[str, str, str]]:
    remaining = algorithm(text1, text2)
    i = j = 0
    steps = []
    while i < len(text1) and j < len(text2):
        source, target = text1[i], text2[j]
        if source == target:
            steps.append(("keep", source, target))
            i += 1
            j += 1
            continue

        remaining -= 1
        if algorithm(text1[i + 1:], text2[j + 1:]) == remaining:
            steps.append(("replace", source, target))
            i += 1
            j += 1
        elif algorithm(text1[i + 1:], text2[j:]) == remaining:
            steps.append(("delete", source, ""))
            i += 1
        else:
            steps.append(("insert", "", target))
            j += 1

    steps.extend(("delete", char, "") for char in text1[i:])
    steps.extend(("insert", "", char) for char in text2[j:])
    return steps
