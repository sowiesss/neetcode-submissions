class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = {}

        def dfs(i, j):
            if i == m:
                return n - j
            if j == n:
                return m - i
            if (i, j) in dp:
                return dp[(i, j)]
            
            if word1[i] == word2[j]:
                dp[(i, j)] = dfs(i + 1, j + 1)
            else:
                dp[(i, j)] = 1 + min(
                    dfs(i + 1, j), # delete
                    dfs(i, j + 1), # insert
                    dfs(i + 1, j + 1) # replace
                )
 
            return dp[(i, j)]

        
        return dfs(0, 0)

            

        