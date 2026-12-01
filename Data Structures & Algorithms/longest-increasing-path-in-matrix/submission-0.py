class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        R, C = len(matrix), len(matrix[0])
        direcs = [(0, -1), (0, 1), (1, 0), (-1, 0)]
        dp = [[0] * C for _ in range(R)]

        def dfs(r, c):       
            if dp[r][c] > 0:
                return dp[r][c]   

            res = 1
            for dr, dc in direcs:
                nr, nc = dr + r, dc + c
                if 0 <= nr < R and 0 <= nc < C and matrix[nr][nc] > matrix[r][c]:
                    res = max(res, dfs(nr, nc) + 1)
            dp[r][c] = res
            return res


        for r in range(R):
            for c in range(C):
                dfs(r, c)

        print(dp)
        ma = 0
        for row in dp:
            ma = max(ma, max(row))
        return ma




