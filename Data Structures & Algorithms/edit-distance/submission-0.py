class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        INF = 101
        dp = {}

        def dfs(i, j):
            if j == n and i == m:
                return 0
            if i >= m:
                return n - j
            if j >= n:
                return m - i
            if (i, j) in dp:
                return dp[(i, j)]
            
            res = INF
            if word1[i] == word2[j]:
                res = dfs(i + 1, j + 1)
            else:
                res = 1 + min(
                    dfs(i + 1, j), # delete
                    dfs(i, j + 1), # insert
                    dfs(i + 1, j + 1) # replace
                )
            
            dp[(i, j)] = res
            return res

        
        return dfs(0, 0)

            

        