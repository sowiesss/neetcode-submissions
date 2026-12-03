class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1, -1] for _ in range(n)]

        def dfs(i, inSub):
            if dp[i][inSub] >= 0:
                return dp[i][inSub]
            if i == n - 1:
                dp[i][inSub] = max(0, nums[i]) if inSub else nums[i]
                return dp[i][inSub]
            if inSub:
                dp[i][inSub] = max(nums[i] + dfs(i + 1, True), 0)
                return dp[i][inSub]
            dp[i][inSub] = max(dfs(i + 1, False), nums[i] + dfs(i + 1, True))
            return dp[i][inSub]

        return dfs(0, False)


        