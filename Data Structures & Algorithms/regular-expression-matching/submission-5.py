class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = {}

        def dfs(i, j):
            if j == n:
                return i == m
            if i == m:
                return p[j:] == '*' or (j < n - 1 and p[j + 1:] == '*')
            if (i, j) in dp:
                return dp[(i, j)]

            res = False
            match = False
            if s[i] == p[j] or p[j] == '.':
                res = dfs(i + 1, j + 1)
                match = True

            if j < n - 1 and p[j + 1] == '*':
                res = res or dfs(i, j + 2) or (match and dfs(i + 1, j))
                
            dp[(i, j)] = res
            return res
        

        return dfs(0, 0)