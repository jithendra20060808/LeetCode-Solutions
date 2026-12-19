class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        b = []
        d = ""
        for i in words:
            d+=i
            b.append(d)
        for i in b:
            if i == s:
                return True
        return False
        

        