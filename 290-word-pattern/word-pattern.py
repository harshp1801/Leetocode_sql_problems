class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        hashmap_p = {}
        hashmap_s = {}
        lst_s = s.split(" ")
        if len(pattern) != len(lst_s):
            return False
        for i in range(len(pattern)):
            if pattern[i] in hashmap_p and hashmap_p[pattern[i]] != lst_s[i]:
                return False
            if lst_s[i] in hashmap_s and hashmap_s[lst_s[i]] != pattern[i]:
                return False
            hashmap_p[pattern[i]] = lst_s[i]
            hashmap_s[lst_s[i]] = pattern[i]
        return True