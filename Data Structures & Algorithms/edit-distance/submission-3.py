class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        if m < n:
            m, n = n, m
            word1, word2 = word2, word1
        curr = [101] * (n + 1) 
        nex = [101] * (n + 1) 
        
        for j in range(n + 1):
            curr[j] = n - j

        for i in range(m - 1, -1, -1):
            nex[n] = m - i
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    nex[j] = curr[j + 1]
                else:
                    nex[j] = 1 + min(
                        curr[j],
                        nex[j + 1],
                        curr[j + 1]
                    )
            curr = nex[:]

        return curr[0]

            

        