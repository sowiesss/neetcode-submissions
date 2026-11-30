class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = [-1] * n

        def dfs(i, need):
            print(i, need)
            if i >= n:
                if not need:
                    return 1
                return 0
            if dp[i] >= 0:
                return dp[i]
            
            dp[i] = dfs(i + 1, need - nums[i]) + dfs(i + 1, need + nums[i])
            return dp[i]
            

        return dfs(0, target)