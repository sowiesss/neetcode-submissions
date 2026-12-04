class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [-1] * n

        def dfs(i):
            if i == n - 1:
                return True
            if dp[i] >= 0:
                return dp[i]
            if not nums[i]:
                dp[i] = False
                return dp[i]
            for j in range(1, nums[i] + 1):
                if dfs(i + j):
                    dp[i] = True
                    return True
            dp[i] = False
            return False

        dfs(0)
        print(dp)
        return dp[0]