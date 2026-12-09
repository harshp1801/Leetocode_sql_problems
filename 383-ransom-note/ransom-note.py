class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        p1 = 0
        p2 = 0
        dct = {}
        while p1<len(ransomNote):
            if ransomNote[p1] in magazine:
                dct[ransomNote[p1]] = magazine.count(ransomNote[p1])
            else:
                dct[ransomNote[p1]] = 0
            p1+=1
        for element in ransomNote:
            if ransomNote.count(element) > dct[element]:
                return False
        return True
