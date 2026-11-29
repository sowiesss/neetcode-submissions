class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[-1, -1] for _ in range(n)]

        def dfs(curr, prev):
            if curr >= n:
                if prev >= 0:
                    return - prices[prev]
                else:
                    return 0
                
            ind = 1 if prev >= 0 else 0
            if dp[curr][ind] >= 0:
                return dp[curr][ind]

            res = 0
            if prev >= 0: # sell or skip
                res = max(prices[curr] - prices[prev] + dfs(curr + 2, -1), dfs(curr + 1, prev))
            else:# buy or skip
                res = max(dfs(curr + 1, curr), dfs(curr + 1, -1))

            dp[curr][ind] = res
            return res

        return dfs(0, -1)