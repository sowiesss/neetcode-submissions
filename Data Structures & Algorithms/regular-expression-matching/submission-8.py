class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = {}

        def dfs(i, j):
            if j == n:
                return i == m
            if (i, j) in dp:
                return dp[(i, j)]

            res = False
            match = i < m and (s[i] == p[j] or p[j] == '.')
            if j < n - 1 and p[j + 1] == '*':
                res = dfs(i, j + 2) or (match and dfs(i + 1, j))
            else:
                res = match and dfs(i + 1, j + 1)
            dp[(i, j)] = res
            return res
        

        return dfs(0, 0)