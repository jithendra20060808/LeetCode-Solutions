class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        res = []
        stack = []

        for i in s:
            if i == '(' and len(stack)!=0 :
                stack.append(i)
                res.append(i)
            elif i == "(" and len(stack) == 0:
                stack.append(i)
            elif i == ")" and len(stack)>1:
                stack.pop()
                res.append(i)
            else:
                stack.pop()
        return "".join(res)
