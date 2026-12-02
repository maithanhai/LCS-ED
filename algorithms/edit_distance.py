# Vét cạn (2^(m+n))
def ed_brute_force(text1:str, text2:str) -> int:
    m = len(text1)
    n = len(text2)
    def solve(i: int, j: int):
        if i==0: return j
        if j==0: return i
        if text1[i - 1] == text2[j - 1]:
            return solve(i - 1, j - 1)
        delete = solve(i-1, j )
        insert = solve(i, j-1)
        replace = solve(i-1, j-1)
        return 1+min(delete, insert, replace)
    return solve(m, n)
# Đệ quy có ghi nhớ (top-down)
def ed_top_down(text1:str, text2:str) -> int:
    m = len(text1)
    n = len(text2)
    memo = [[-1] * (n+1) for _ in range(m+1)]

    def solve(i: int, j: int):
        if i == 0: return j
        if j == 0: return i

        if memo[i][j] != -1:
            return memo[i][j]

        if text1[i - 1] == text2[j - 1]:
            memo[i][j] = solve(i - 1, j - 1)
        else:
            memo[i][j] =1+min(solve(i - 1, j - 1), solve(i - 1, j),solve(i, j - 1))
        return memo[i][j]

    return solve(m, n)
# Quy hoạch động (bottom-up)
def ed_bottom_up(text1:str, text2:str) -> int:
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
                dp[i][j] = 1+min(dp[i - 1][j], dp[i][j - 1],dp[i - 1][j - 1])
    return int(dp[m][n])
# Quy hoạch động tiết kiệm bộ nhớ (O(min(m,n)))
def ed_space_optimized(text1:str, text2:str) -> int:
    pass