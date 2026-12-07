class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        cnt = Counter(hand)
        q = deque()
        prev, open_group = -1, 0
        
        for n in sorted(cnt):
            if (open_group > 0 and n > prev + 1) or open_group > cnt[n]:
                return False
            q.append(cnt[n] - open_group)
            prev = n
            open_group = cnt[n]
            if len(q) == groupSize:
                open_group -= q.popleft()

        return open_group == 0