class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic = {}

        if len(s) != len(t):
            return False

        for c in s:
            if c in dic:
                dic[c] += 1
            else:
                dic[c] = 1
        
        for c in t:
            if c in dic:
                if dic[c] == 0:
                    return False
                dic[c] -= 1
            else:
                return False
        
        return True