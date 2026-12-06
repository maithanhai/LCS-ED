def ed_brute_force(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter["comparisons"] = 0
    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if counter is not None:
            counter["comparisons"] += 1
        if text1[i - 1] == text2[j - 1]:
            return solve(i - 1, j - 1)
        return 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))

    return solve(len(text1), len(text2))


def ed_top_down(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter["comparisons"] = 0
    m, n = len(text1), len(text2)
    memo = [[-1] * (n + 1) for _ in range(m + 1)]

    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if memo[i][j] != -1:
            return memo[i][j]
        if counter is not None:
            counter["comparisons"] += 1
        if text1[i - 1] == text2[j - 1]:
            memo[i][j] = solve(i - 1, j - 1)
        else:
            memo[i][j] = 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))
        return memo[i][j]

    return solve(m, n)


def ed_bottom_up(text1: str, text2: str, counter=None) -> int:
    if counter is not None:
        counter["comparisons"] = 0
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if counter is not None:
                counter["comparisons"] += 1
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],        #Delete
                                   dp[i][j - 1],        #Insert
                                   dp[i - 1][j - 1])    #Replace
    return dp[m][n]


def ed_space_optimized(text1: str, text2: str, counter = None) -> int:
    if counter is not None:
        counter["comparisons"] = 0
    if len(text1)<len(text2):
        text1, text2 = text2, text1
    m,n = len(text1), len(text2)
    prev = list(range(n+1))
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if counter is not None:
                counter["comparisons"] += 1
            if text1[i - 1] == text2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j],      #Delete
                                  curr[j - 1],  #Insert
                                  prev[j - 1]   #Replace
                                  )
        prev, curr = curr, prev
    return prev[n]
