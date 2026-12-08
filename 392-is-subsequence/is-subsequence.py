class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s1 = 0
        t1 = 0
        t2 = len(t) - 1
        if len(t)==0:
            if len(s)==0:
                return True
            else:
                return False
        if len(s) == 0:
            return True                
        while t1<=t2:
            if s[s1] == t[t1]:
                s1+=1
            if s1 == len(s):
                return True
            t1+=1
        return False
                        