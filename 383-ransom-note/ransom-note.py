class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote)>len(magazine):
            return False
        p1 = 0
        p2 = 0
        dct = {}
        while p2<len(magazine):
            if magazine[p2] in dct:
                dct[magazine[p2]]+=1
            else:
                dct[magazine[p2]] = 1
            p2+=1

        for element in ransomNote:
            if element not in dct:
                return False
            else:
                if dct[element]>0:
                    dct[element]-=1
                else:
                    return False
        return True