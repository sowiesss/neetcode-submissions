class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        cnt = Counter(hand)
        
        for n in hand:
            start = n
            while cnt[start - 1]:
                start -= 1
            while start <= n:
                while cnt[start]:
                    for i in range(start, start + groupSize):
                        if not cnt[i]:
                            return False
                        cnt[i] -= 1
                start += 1
        return True
        