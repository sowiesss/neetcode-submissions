class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n, l = len(s1), len(s2), len(s3)

        def dfs(i1, i2, i3, c1, c2, cur):
            if abs(c1 - c2) > 1:
                return False
            if i1 >= m and i2 >= n and i3 >= l:
                return True
            
            res = False
            not1 = cur != 1 
            not2 = cur != 2
            if i1 < m and i3 < l and s1[i1] == s3[i3]:
                res = dfs(i1 + 1, i2, i3 + 1, c1 + not1, c2, 1)
            if i2 < n and i3 < l and s2[i2] == s3[i3]:
                res = res or dfs(i1, i2 + 1, i3 + 1, c1, c2 + not2, 2)
            return res

        return dfs(0, 0, 0, 0, 0, 0)

            