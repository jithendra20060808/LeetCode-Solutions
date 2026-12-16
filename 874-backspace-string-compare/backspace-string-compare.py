class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        sstack = []
        tstack = []
        for i in s:
            if i == "#"and len(sstack)!= 0:
                sstack.pop()
            elif i.isalpha():
                sstack.append(i)
        for i in t:
            if i == "#"and len(tstack)!=0:
                tstack.pop()
            elif i.isalpha():
                tstack.append(i)
        if len(sstack) != len(tstack):
            return False
        for i in range(0,max(len(sstack),len(tstack))):
            if sstack[i]!=tstack[i]:
                return False
        return True
        
        