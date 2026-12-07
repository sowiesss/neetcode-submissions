class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        hand.sort()
        available = [True] * n

        for _ in range(n // groupSize):
            start = 0
            while not available[start]:
                start += 1
            available[start] = False
            curr = prev = start
            for _ in range(groupSize - 1):
                while curr < n and (hand[curr] == hand[prev] or not available[curr]):
                    curr += 1
                if curr >= n or hand[curr] != hand[prev] + 1:
                    return False
                available[curr] = False
                prev = curr
                curr += 1

        return True

