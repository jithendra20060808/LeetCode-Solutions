class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(goal) == len(s):
            s = s+s
            if goal in s:
                return True
            return False
        else:
            return False

        