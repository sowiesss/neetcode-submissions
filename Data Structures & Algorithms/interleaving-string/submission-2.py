class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n, l = len(s1), len(s2), len(s3)
        if m + n != l:
            return False
        if not m and not n and not l:
            return True

        dp = [[-1] * (n + 1) for _ in range(m + 1)]

        def dfs(i1, i2, i3):
            if i3 == l:
                return True
            if dp[i1][i2] >= 0:
                return dp[i1][i2] == 1
            
            res = False
            if i1 < m and i3 < l and s1[i1] == s3[i3]:
                res = dfs(i1 + 1, i2, i3 + 1)
            if not res and i2 < n and i3 < l and s2[i2] == s3[i3]:
                res = res or dfs(i1, i2 + 1, i3 + 1)
            dp[i1][i2] = res
            return res

        return dfs(0, 0, 0)

            