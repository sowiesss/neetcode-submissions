class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[-1, -1]for _ in range(n)]

        def dfs(curr, canBuy):
            if curr >= n:
                return 0
                
            if dp[curr][canBuy] >= 0:
                return dp[curr][canBuy]

            res = 0
            if not canBuy: # sell or skip
                res = max(prices[curr] + dfs(curr + 2, 1), dfs(curr + 1, 0))
            else:# buy or skip
                res = max(-prices[curr] + dfs(curr + 1, 0), dfs(curr + 1, 1))

            dp[curr][canBuy] = res
            return res

        return dfs(0, 1)