class Solution:
    def isValid(self, s: str) -> bool:
        dct = {
            "(":0,"{":0,"[":0}
        stck = []
        for i in range(len(s)):
            if s[i] in "({[":
                stck.append(s[i])
            elif s[i] == ')':
                if stck and stck[-1] == '(': 
                    stck.pop()
                else:
                    return False
            elif s[i] == ']':
                if stck and stck[-1] == '[':
                    stck.pop() 
                else:
                    return False
            elif s[i] == '}':
                if stck and stck[-1] == '{':
                    stck.pop()
                else:
                    return False
        if stck:
            return False
        return True   

        