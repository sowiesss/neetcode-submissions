class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = {}

        def dfs(i, j):
            if j == n and i == m:
                return True
            if j == n:
                return False
            if i == m:
                return p[j:] == '*' or (j < n - 1 and p[j + 1:] == '*')
            if (i, j) in dp:
                return dp[(i, j)]

            res = False
            if s[i] == p[j] or p[j] == '.':
                res = dfs(i + 1, j + 1)

            if p[j] == '*':
                res = dfs(i, j + 1)
                if s[i] == p[j - 1] or p[j - 1] == '.':
                    res = res or dfs(i + 1, j) or dfs(i + 1, j + 1)

            if j < n - 1 and p[j + 1] == '*':
                res = res or dfs(i, j + 2)

            dp[(i, j)] = res
            return res
        

        return dfs(0, 0)