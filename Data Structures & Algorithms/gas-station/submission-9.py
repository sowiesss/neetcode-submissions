class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        tank = start = total = 0
        for i in range(n):
            need = gas[i] - cost[i]
            total += need
            tank += need
            if tank < 0:
                tank = 0
                start = i + 1
            
        return start if total >= 0 else -1
