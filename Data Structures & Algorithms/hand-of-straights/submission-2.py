class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        cnt = Counter(hand)
        heap = [_ for _ in cnt.keys()]
        heapq.heapify(heap)
        while heap:
            start = heap[0]
            for i in range(start, start + groupSize):
                if i not in cnt or cnt[i] <= 0:
                    return False
                cnt[i] -= 1
                if cnt[i] == 0:
                    if i != heap[0]:
                        return False
                    heapq.heappop(heap)

        return True