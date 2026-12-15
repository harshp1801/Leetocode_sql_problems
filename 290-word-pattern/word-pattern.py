class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        hashmap = {}
        lst_s = s.split(" ")
        if len(pattern) != len(lst_s):
            return False
        for i in range(len(pattern)):
            if pattern[i] not in hashmap:
                if lst_s[i] not in hashmap.values():
                    hashmap[pattern[i]] = lst_s[i]
                else:
                    return False
            elif hashmap[pattern[i]] != lst_s[i]:
                return False
        return True
        