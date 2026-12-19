class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}

        if len(s) != len(t):
            return False

        for i in s:
            if i not in d:
                d[i] = 0
            
            d[i] += 1

        for j in t:
            if j not in d:
                return False
            if d[j] == 0:
                return False
            d[j] -= 1

        return True
