class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        l = ["a","e","i","o","u"]
        count=0
        for i in range(k):
            if s[i] in l:
                count+=1
        max_count = count
        for i in range(k,len(s)):
            if s[i] in l:
                count+=1
            if s[i-k] in l:
                count-=1
            max_count = max(max_count,count)
        return max_count
            

            
            
            