class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        hand.sort()
        cnt = Counter(hand)
        for n in hand:
            if cnt[n] > 0:
                for i in range(n, n + groupSize):
                    if i not in cnt or cnt[i] <= 0:
                        return False
                    cnt[i] -= 1

        return True