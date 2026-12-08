def lcs_brute_force(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter['comparisons'] = 0
    def solve(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if counter is not None:
            counter["comparisons"] += 1
        if text1[i - 1] == text2[j - 1]:
            return 1 + solve(i - 1, j - 1)
        return max(solve(i - 1, j), solve(i, j - 1))
    return solve(len(text1), len(text2))


def lcs_top_down(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter['comparisons'] = 0
    m, n = len(text1), len(text2)
    memo = [[-1] * (n + 1) for _ in range(m + 1)]

    def solve(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if memo[i][j] != -1:
            return memo[i][j]
        if counter is not None:
            counter["comparisons"] += 1
        if text1[i - 1] == text2[j - 1]:
            memo[i][j] = 1 + solve(i - 1, j - 1)
        else:
            memo[i][j] = max(solve(i - 1, j), solve(i, j - 1))
        return memo[i][j]

    return solve(m, n)


def lcs_bottom_up(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter['comparisons'] = 0
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if counter is not None:
                counter['comparisons']+=1
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def lcs_space_optimized(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter['comparisons'] = 0
    if len(text1) < len(text2):
        text1, text2 = text2, text1
    m, n = len(text1), len(text2)
    prev = [0] * (n + 1)
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        curr[0] = 0
        for j in range(1, n + 1):
            if counter is not None:
                counter["comparisons"] += 1
            if text1[i - 1] == text2[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])

        prev, curr = curr, prev
    return prev[n]

