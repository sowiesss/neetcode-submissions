class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [nums[-1], nums[-1]]
        nex = [0, 0]

        for i in range(n - 2, -1, -1):
            nex[1] = max(nums[i], nums[i] + dp[1] )
            nex[0] = max(nex[1], dp[0])
            dp = nex.copy()
            
        return dp[0]