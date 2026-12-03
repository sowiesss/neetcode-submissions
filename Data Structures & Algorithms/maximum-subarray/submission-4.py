class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [nums[-1], nums[-1]]

        for i in range(n - 2, -1, -1):
            dp[1] = max(nums[i], nums[i] + dp[1] )
            dp[0] = max(dp[1], dp[0])
            
        return dp[0]