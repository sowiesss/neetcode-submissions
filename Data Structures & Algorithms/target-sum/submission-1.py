class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = {}

        def dfs(i, need):
            if i >= n:
                if not need:
                    return 1
                return 0
            if (i, need) in dp:
                return dp[(i, need)]
            
            dp[(i, need)] = dfs(i + 1, need - nums[i]) + dfs(i + 1, need + nums[i])
            return dp[(i, need)]
            

        return dfs(0, target)