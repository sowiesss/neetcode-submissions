class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        res = prefix = nums[0]
        for i in range(1, n):
            prefix = max(prefix + nums[i], nums[i])
            res = max(res, prefix)

        return res

        