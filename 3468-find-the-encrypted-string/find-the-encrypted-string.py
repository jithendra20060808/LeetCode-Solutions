class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        d = []
        x = s+s

        for i in range(len(s)):
            d.insert(i, x[i + (k % len(s))])

        return "".join(d)