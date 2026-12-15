class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_s = {}
        char_t = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if s[i] not in char_s:
                char_s[s[i]] = 1
            else:
                char_s[s[i]]+=1
            if t[i] not in char_t:
                char_t[t[i]] = 1
            else:
                char_t[t[i]]+=1            

        for i in char_t.keys():
            if char_s.get(i) is None or char_t[i] != char_s[i]:
                return False
        return True


        