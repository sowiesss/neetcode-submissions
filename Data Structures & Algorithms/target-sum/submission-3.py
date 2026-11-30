class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = defaultdict(int)
        dp[0] = 1
        
        for i in range(0, n):
            nextDP = defaultdict(int)
            for s, c in dp.items():
                nextDP[s + nums[i]] += c
                nextDP[s - nums[i]] += c
            dp = nextDP

        if target in dp:
            return dp[target]
        return 0