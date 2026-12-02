class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        dp = {}

        def dfs(l, r):
            if r - l <= 1:
                return 0
            
            ma = 0
            for k in range(l + 1, r):
                prd = nums[l] * nums[k] * nums[r]
                res = prd + dfs(l, k) + dfs(k, r)
                ma = max(res, ma)
            dp[(l, r)] = ma
            return ma

        return dfs(0, len(nums) - 1)

