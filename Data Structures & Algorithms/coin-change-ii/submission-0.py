class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        dp = [[-1] * (amount + 1) for _ in range(n)]
        
        def dfs(i, target):
            if not target:
                return 1
            if i >= n:
                return 0
            if dp[i][target] >= 0:
                return dp[i][target]
            
            res = 0
            if coins[i] <= target:
                res = dfs(i, target - coins[i])
            res = res + dfs(i + 1, target)
            dp[i][target] = res
            return res
            
        return dfs(0, amount)
