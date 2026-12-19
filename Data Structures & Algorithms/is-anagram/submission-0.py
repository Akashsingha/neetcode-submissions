class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        p = {}

        if len(s) != len(t):
            return False

        for i in s:
            if i not in d:
                d[i] = 0
            
            d[i] += 1

        for j in t:
            if j not in p:
                p[j] = 0

            p[j] += 1
        
        if d == p:           
            return True
        else:
            return False
