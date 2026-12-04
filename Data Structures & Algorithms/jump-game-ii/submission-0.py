class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n

        for i in range(n - 2, -1, -1):
            ma = i + nums[i] + 1
            if ma >= n:
                dp[i] = 1
            else:
                res = n
                for j in range(i + 1, min(ma, n)):
                    if dp[j] > 0:
                        res = min(res, dp[j])

                dp[i] = 1 + res

        return dp[0]



        