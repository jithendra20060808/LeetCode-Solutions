class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for i in s: 
            if i not in stack:
                stack.append(i)
            elif i in stack and i == stack[-1]:
                stack.pop()
            elif i in stack and i != stack[-1]:
             stack.append(i)
        return "".join(stack)
