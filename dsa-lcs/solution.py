def f(m,n,a,b,dp):
    if m==0 or n==0:
        return 0

    if dp[m][n] != -1:
        return dp[m][n]


    if a[m-1] == b[n-1]:
        dp[m][n] = 1 + f(m-1,n-1,a,b,dp)
        return dp[m][n]

    dp[m][n] = max(f(m,n-1,a,b,dp),f(m-1,n,a,b,dp))
    return dp[m][n]


def solve(a: str, b: str) -> int:
    """
    a, b: two strings (either may be empty; case matters)

    Returns:
        The length of the longest common subsequence of a and b.
        Aim for O(len(a) * len(b)) time.
    """
    # m = len(a)
    # n = len(b)

    # dp = [[-1 for _ in range(n + 1)] for _ in range(m + 1)]

    # return f(m,n,a,b,dp)

    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i][j - 1], dp[i - 1][j])

    return dp[m][n]
