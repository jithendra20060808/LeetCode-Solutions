class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        size=len(s)
        res=[""]*size
        for i in range(len(s)):
            index=indices[i]
            res[index]=s[i]
        return "".join(res)