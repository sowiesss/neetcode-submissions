class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[-1] * (n + 1) for _ in range(n)]

        def dfs(curr, prev):
            if curr >= n:
                return 0
                
            if dp[curr][prev] >= 0:
                return dp[curr][prev]

            res = 0
            if prev < n: # sell or skip
                res = max(prices[curr] - prices[prev] + dfs(curr + 2, n), dfs(curr + 1, prev))
            else:# buy or skip
                res = max(dfs(curr + 1, curr), dfs(curr + 1, n))

            dp[curr][prev] = res
            return res

        return dfs(0, n)