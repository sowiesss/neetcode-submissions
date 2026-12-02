class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = [False] * (n + 1)
        dp[n] = True
        nex =  [False] * (n + 1)

        for i in range(m, -1, -1):
            nex[n] = i == m
            for j in range(n - 1, -1, -1):
                match = i < m and (s[i] == p[j] or p[j] == '.')
                if j + 1 < n and p[j + 1] == '*':
                    nex[j] = nex[j + 2] or (match and dp[j])
                else:
                    nex[j] = match and dp[j + 1]
            dp = nex.copy()

        return dp[0]
                