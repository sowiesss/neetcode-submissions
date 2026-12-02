class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = {}

        def dfs(i, j):
            if i == m:
                return j == n or p[j] == "*"
            if j == n:
                return False
            if (i, j) in dp:
                return dp[(i, j)]

            res = False
            if s[i] == p[j] or p[j] == '.':
                res = dfs(i + 1, j + 1)

            if p[j] == '*':
                res = dfs(i + 1, j) or dfs(i + 1, j + 1)

            dp[(i, j)] = res
            return res
        

        return dfs(0, 0)