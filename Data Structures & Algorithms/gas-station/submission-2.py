class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        need = [math.inf] * n
        for i in range(n):
            need[i] = cost[i] - gas[i] # min gas in tank needed to go to i + 1

        def dfs(i, tank, des, step):
            if i == des and step == n:
                return True
            if tank < need[i]:
                return False
            nex = i + 1 if i < n - 1 else 0
            return dfs(nex, tank - need[i], des, step + 1)

        for i in range(n):
            if dfs(i, 0, i, 0):
                return i
        
        return -1

        