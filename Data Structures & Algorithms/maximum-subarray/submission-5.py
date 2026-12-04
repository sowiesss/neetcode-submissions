class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        curr = 0
        res = nums[0]
        for i in range(0, n):
            if curr < 0:
                curr = 0
            curr += nums[i]
            res = max(res, curr)

        return res

        