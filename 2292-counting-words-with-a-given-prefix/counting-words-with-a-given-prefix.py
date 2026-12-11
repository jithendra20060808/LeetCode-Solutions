class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        count=0
        x = len(pref)
        for i in words:
            if i[0:x] == pref:
                count+=1
        return count
        