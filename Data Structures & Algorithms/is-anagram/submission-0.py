class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len (set(s)) != len (set(t)):
            return False
        else:
            cs = {}
            for i in s:
                if i in cs:
                    cs[i]+=1
                else:
                    cs[i] = 1
            ct = {}
            for i in t:
                if i in ct:
                    ct[i]+=1
                else:
                    ct[i] = 1
        return cs == ct