class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        found = set()
        for tri in triplets:
            if tri > target:
                continue
            for i in range(3):
                if tri[i] == target[i]:
                    found.add(i)
        return len(found) == 3
        