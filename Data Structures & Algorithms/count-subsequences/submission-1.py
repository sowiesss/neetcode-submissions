class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        curr = [0] * (n + 1)
        nex = [0] * (n + 1)
        curr[n] = nex[n] = 1
        
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                nex[j] = curr[j]
                if s[i] == t[j]:
                    nex[j] += curr[j + 1]
            curr = nex[:]

        return curr[0]