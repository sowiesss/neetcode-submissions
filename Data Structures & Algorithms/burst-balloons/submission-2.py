class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        nums = [1] + nums + [1]
        dp = [[0] * (n + 2) for _ in range(n + 2)]

        for l in range(n + 1, -1, -1):
            for r in range(l, n + 2):
                best = 0
                for i in range(l + 1, r):
                    coins = nums[l] * nums[i] * nums[r]
                    coins += dp[l][i] + dp[i][r]
                    best = max(best, coins)
                dp[l][r] = best
        
        return dp[0][n + 1]



