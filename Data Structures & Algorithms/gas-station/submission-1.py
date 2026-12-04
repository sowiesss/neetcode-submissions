class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        dp = {}

        def dfs(i, aog, des):
            if (i, des) in dp:
                return dp[(i, des)]
            aog += gas[i]
            nex = i + 1 if i != n - 1 else 0
            if aog < cost[i]:
                dp[(i, des)] = False
                return False
            if nex == des:
                dp[(i, des)] = True
                return True
            dp[(i, des)] = dfs(nex, aog - cost[i], des)
            return dp[(i, des)]

        for i in range(n):
            if dfs(i, 0, i):
                return i
        
        return -1

        