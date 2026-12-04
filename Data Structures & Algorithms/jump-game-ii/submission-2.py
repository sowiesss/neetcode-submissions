class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        res = l = r = 0

        while r < n - 1 and l <= r:
            end = r
            for i in range(l, r + 1):
                end = max(end, nums[i] + i)
            l = r + 1
            r = end
            res += 1
        
        return res



        